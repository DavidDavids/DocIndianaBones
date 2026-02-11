"""
DocIndianaBones Compass Module
==============================

Document discovery and smart manifest building.

The Compass module scans a directory tree, finds relevant documents using
keyword matching, scores them by relevance, and produces a manifest for
downstream processing.

Features:
    - Recursive directory scanning with exclusion patterns
    - Keyword-based relevance scoring
    - Content hash deduplication
    - Timestamp extraction (created/modified)
    - Checkpoint/resume capability
    - Low-confidence file review queue
    - WSL-stable throttled I/O

Usage:
    from src.compass import Compass
    from src.config import CompassConfig
    
    config = CompassConfig(root_dir=Path("/my/docs"))
    compass = Compass(config)
    manifest = compass.discover()
    manifest.to_json(Path("manifest.json"))

Copyright © 2025 HaiberDyn. All rights reserved.
"""

import os
import re
import hashlib
import logging
import time
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Set, Optional, Generator, Tuple
from dataclasses import dataclass, field

try:
    # Try relative imports (when src is part of a package)
    from .config import CompassConfig, ThrottleConfig
    from .models import FileInfo, Manifest, Checkpoint
except ImportError:
    # Fall back to absolute imports (when src is added to sys.path)
    from config import CompassConfig, ThrottleConfig
    from models import FileInfo, Manifest, Checkpoint

logger = logging.getLogger(__name__)


class Compass:
    """
    Document discovery and manifest building.
    
    Scans directory trees to find relevant documents, scores them by
    keyword relevance, and produces a manifest for the pipeline.
    
    Attributes:
        config: CompassConfig with search parameters
        throttle: ThrottleConfig for I/O rate limiting
        manifest: Built manifest (available after discover())
    """
    
    def __init__(
        self,
        config: Optional[CompassConfig] = None,
        throttle: Optional[ThrottleConfig] = None
    ):
        """
        Initialize Compass.
        
        Args:
            config: Compass configuration (uses defaults if not provided)
            throttle: Throttle configuration for WSL stability
        """
        self.config = config or CompassConfig()
        self.throttle = throttle or ThrottleConfig()
        self.manifest: Optional[Manifest] = None
        
        # Compile keyword patterns for efficient matching
        self._keyword_patterns = self._compile_keywords()
        
        # Track seen content hashes and file paths by hash (keep first, remove rest)
        self._hash_to_filepath: Dict[str, str] = {}  # hash -> first filepath seen
        self._duplicates_found = 0
        
        # Stats
        self._files_scanned = 0
        self._files_skipped = 0
        
    def _compile_keywords(self) -> Dict[str, re.Pattern]:
        """Compile keyword regex patterns for case-insensitive whole-word matching."""
        patterns = {}
        for keyword in self.config.keywords:
            # Word boundary matching, case insensitive
            pattern = re.compile(
                rf'\b{re.escape(keyword)}\b',
                re.IGNORECASE
            )
            patterns[keyword.lower()] = pattern
        return patterns

    def _count_keywords(self, text: str) -> Dict[str, int]:
        """Count keyword occurrences in text."""
        frequencies = {}
        for keyword, pattern in self._keyword_patterns.items():
            count = len(pattern.findall(text))
            if count > 0:
                frequencies[keyword] = count
        return frequencies

    def _calculate_confidence(self, frequencies: Dict[str, int]) -> float:
        """
        Calculate confidence score based on keyword matches.
        
        Score = (unique_keywords_found / total_keywords) * 0.5 +
                min((total_matches / 10), 1.0) * 0.5
        """
        if not frequencies:
            return 0.0
            
        unique_matches = len(frequencies)
        total_matches = sum(frequencies.values())
        total_keywords = len(self.config.keywords)
        
        # Coverage score (0-0.5)
        coverage = (unique_matches / total_keywords) if total_keywords > 0 else 0
        
        # Density score (0-0.5) - capped at 10 matches
        density = min(total_matches / 10.0, 1.0)
        
        return (coverage * 0.5) + (density * 0.5)

    def _get_timestamps(self, file_path: Path) -> Tuple[str, str]:
        """Get created and modified timestamps in ISO format."""
        try:
            stats = file_path.stat()
            # Windows creation time is st_ctime, Unix is st_birthtime or fallback
            created_ts = getattr(stats, 'st_birthtime', stats.st_ctime)
            modified_ts = stats.st_mtime
            
            created = datetime.fromtimestamp(created_ts).isoformat()
            modified = datetime.fromtimestamp(modified_ts).isoformat()
            return created, modified
        except Exception:
            now = datetime.now().isoformat()
            return now, now
    
    # Patterns for junk files (consolidation artifacts)
    IS_JUNK_REGEX = re.compile(r'(^consolidation_.*\.md$)|(.*_shard_\d+\.md$)', re.IGNORECASE)

    def _is_junk(self, filename: str) -> bool:
        """Check if file is a consolidation artifact or junk."""
        return bool(self.IS_JUNK_REGEX.match(filename))

    def _scan_file(self, file_path: Path) -> Optional[FileInfo]:
        """
        Scan a single file and extract metadata.
        
        Args:
            file_path: Path to file
            
        Returns:
            FileInfo for all files (including duplicates)
        """
        try:
            # Check for junk first
            if self._is_junk(file_path.name):
                return FileInfo(
                    path=str(file_path.absolute()),
                    filename=file_path.name,
                    size=0,
                    created_time="",
                    modified_time="",
                    keyword_frequencies={},
                    confidence_score=0.0,
                    status="excluded",  # Auto-exclude junk
                    content_hash="junk"
                )

            # Throttle for WSL stability
            time.sleep(self.throttle.file_read_delay)
            
            # Deep Scan: Read entire file in chunks
            hasher = hashlib.sha256()
            full_text_chunks = []
            
            # Limit total read size to prevent memory explosion on massive files (e.g. 100MB logs)
            MAX_SCAN_SIZE = 10 * 1024 * 1024  # 10MB limit
            bytes_read = 0
            
            with open(file_path, 'rb') as f:
                while True:
                    chunk = f.read(4096 * 16)  # 64KB chunks
                    if not chunk:
                        break
                    
                    hasher.update(chunk)
                    
                    # Store text for keyword counting (if under limit)
                    if bytes_read < MAX_SCAN_SIZE:
                        try:
                            decoded = chunk.decode('utf-8')
                        except UnicodeDecodeError:
                            decoded = chunk.decode('latin-1', errors='replace')
                        full_text_chunks.append(decoded)
                    
                    bytes_read += len(chunk)
            
            content_hash = hasher.hexdigest()
            
            # Check if this is a duplicate (same content hash)
            is_duplicate = content_hash in self._hash_to_filepath
            if is_duplicate:
                self._duplicates_found += 1
            else:
                # Track first occurrence
                self._hash_to_filepath[content_hash] = str(file_path.absolute())
            
            # Reconstruct text for analysis
            text = "".join(full_text_chunks)
            if bytes_read > MAX_SCAN_SIZE:
                logger.warning(f"File truncated for keyword scan (>10MB): {file_path.name}")
            
            # Also scan filename and path for keywords
            path_text = str(file_path).replace('/', ' ').replace('_', ' ').replace('-', ' ')
            full_text = f"{path_text} {text}"
            
            # Count keywords
            frequencies = self._count_keywords(full_text)
            
            # Calculate confidence (based on keyword density)
            confidence = self._calculate_confidence(frequencies)
            
            # Get timestamps
            created, modified = self._get_timestamps(file_path)
            
            return FileInfo(
                path=str(file_path.absolute()),
                filename=file_path.name,
                size=file_path.stat().st_size,
                created_time=created,
                modified_time=modified,
                keyword_frequencies=frequencies,
                confidence_score=confidence,
                status="pending_review",
                content_hash=content_hash
            )
            
        except PermissionError:
            logger.warning(f"Permission denied: {file_path}")
            return None
        except Exception as e:
            logger.error(f"Error scanning {file_path}: {e}")
            return None
    
    def _walk_directory(self, root: Path) -> Generator[Path, None, None]:
        """
        Walk directory tree, yielding valid files.
        Implements priority logic: Inclusions > Exclusions > Extensions.
        
        Args:
            root: Root directory to scan
            
        Yields:
            Path to each valid file
        """
        import pathspec
        
        # 1. Parse Inclusions (Extensions & Patterns)
        valid_extensions = set()
        inclusion_patterns = []
        
        for pat in self.config.extensions:
            pat = pat.strip().replace('\\', '/')
            if not pat: continue
            if pat.startswith('.'):
                valid_extensions.add(pat.lower())
            else:
                inclusion_patterns.append(pat)
                
        inclusion_spec = pathspec.PathSpec.from_lines('gitwildmatch', inclusion_patterns)
        
        # 2. Parse Exclusions - Normalize to forward slashes for Linux compatibility
        normalized_excludes = [p.replace('\\', '/') for p in self.config.exclude_dirs]
        exclude_spec = pathspec.PathSpec.from_lines('gitwildmatch', normalized_excludes)
        
        # Helper to check if a directory is a parent of any forced inclusion
        def is_parent_of_inclusion(dir_rel_path_str: str) -> bool:
            # Normalize to forward slashes
            d = dir_rel_path_str.replace('\\', '/')
            if not d.endswith('/'):
                d += '/'
            
            for p in inclusion_patterns:
                # Simple prefix check - works for manual paths (docs/keep.txt)
                # and simple wildcards starting with path (docs/*.txt)
                p_norm = p.replace('\\', '/')
                if p_norm.startswith(d):
                    return True
            return False
        
        # Manual walk with optimization
        for dirpath, dirnames, filenames in os.walk(root):
            # Calculate relative path from root
            rel_dir = Path(dirpath).relative_to(root)
            
            # 1. Prune directories (Optimization)
            # Iterate backwards to remove in-place
            for i in range(len(dirnames) - 1, -1, -1):
                dirname = dirnames[i]
                d_path = rel_dir / dirname
                
                # Format for pathspec (trailing slash for dir)
                d_str = str(d_path).replace('\\', '/')
                if not d_str.endswith('/'):
                    d_str += "/"
                    
                if d_str.startswith("./"): d_str = d_str[2:]
                
                # Check if excluded
                if exclude_spec.match_file(d_str):
                    # SAFETY CHECK: Only prune if NOT a parent of an included file
                    if is_parent_of_inclusion(d_str):
                        logger.debug(f"Scanning excluded directory due to inclusion: {d_str}")
                    else:
                        logger.debug(f"Ignoring directory: {d_str}")
                        del dirnames[i]
            
            # 2. Filter files
            for filename in filenames:
                file_path = Path(dirpath) / filename
                rel_file = file_path.relative_to(root)
                rel_str = str(rel_file).replace('\\', '/')
                if rel_str.startswith("./"): rel_str = rel_str[2:]
                
                is_included = False
                
                # A. Check Forced Inclusions (Highest Priority)
                if inclusion_patterns and inclusion_spec.match_file(rel_str):
                    is_included = True
                    logger.debug(f"Force including: {rel_str}")
                
                # B. Check Entensions (if not already included)
                elif file_path.suffix.lower() in valid_extensions:
                    # Only include if NOT excluded
                    if not exclude_spec.match_file(rel_str):
                        is_included = True
                    else:
                        logger.debug(f"Ignoring file (excluded): {rel_str}")
                
                if is_included:
                    yield file_path
    
    def _load_checkpoint(self) -> Optional[Checkpoint]:
        """Load checkpoint for resume capability."""
        checkpoint_path = self.config.checkpoint_path
        if checkpoint_path.exists():
            return Checkpoint.load(checkpoint_path)
        return None
    
    def _save_checkpoint(self, last_file: str, position: int, files: List[FileInfo]) -> None:
        """Save checkpoint for resume capability."""
        checkpoint = Checkpoint(
            module="compass",
            last_processed=last_file,
            position=position,
            state={
                "files_count": len(files),
                "hash_to_filepath": self._hash_to_filepath
            }
        )
        checkpoint.save(self.config.checkpoint_path)
    
    def discover(
        self,
        resume: bool = True,
        callback: Optional[callable] = None
    ) -> Manifest:
        """
        Discover documents in root directory.
        
        Scans the configured root directory, scores files by keyword
        relevance, and builds a manifest.
        
        Args:
            resume: If True, resume from checkpoint if available
            callback: Optional callback(file_info) called for each file
            
        Returns:
            Manifest with discovered files
        """
        root = Path(self.config.root_dir)
        if not root.exists():
            raise ValueError(f"Root directory does not exist: {root}")
        
        logger.info(f"Starting discovery in: {root}")
        logger.info(f"Keywords: {', '.join(self.config.keywords[:5])}... ({len(self.config.keywords)} total)")
        
        # Check for checkpoint
        files: List[FileInfo] = []
        start_position = 0
        
        if resume:
            checkpoint = self._load_checkpoint()
            if checkpoint:
                logger.info(f"Resuming from checkpoint: {checkpoint.position} files processed")
                start_position = checkpoint.position
                # Restore hash tracking from checkpoint
                self._hash_to_filepath = checkpoint.state.get("hash_to_filepath", {})
        
        # Collect all file paths first (for progress tracking)
        all_paths = list(self._walk_directory(root))
        total_files = len(all_paths)
        logger.info(f"Found {total_files} files to scan")
        
        # Process files
        for i, file_path in enumerate(all_paths):
            # Skip already processed files (resume)
            if i < start_position:
                continue
            
            self._files_scanned += 1
            
            # Scan file
            file_info = self._scan_file(file_path)
            
            if file_info:
                files.append(file_info)
                if callback:
                    callback(file_info)
            else:
                self._files_skipped += 1
            
            # Checkpoint periodically
            if (i + 1) % self.throttle.checkpoint_frequency == 0:
                self._save_checkpoint(str(file_path), i + 1, files)
                logger.info(f"Progress: {i + 1}/{total_files} files ({len(files)} added)")
        
        # Build manifest - AFTER scanning, remove duplicates and sort by weight
        # Keep only FIRST occurrence of each hash, remove duplicates from manifest
        files_deduped = {}
        for file_info in files:
            # Skip junk files entirely from final manifest
            if file_info.status == "excluded" and file_info.content_hash == "junk":
                continue

            if file_info.content_hash not in files_deduped:
                # First occurrence - keep it
                files_deduped[file_info.content_hash] = file_info
            # Duplicates are simply not added to deduped dict
        
        # Convert back to list, sorted by confidence (keyword density) - lowest first (uncertain first)
        files_final = sorted(
            files_deduped.values(),
            key=lambda f: f.confidence_score
        )
        
        approved = [f for f in files_final if f.status == "approved"]
        pending = [f for f in files_final if f.status == "pending_review"]
        excluded = [f for f in files_final if f.status == "excluded"]
        
        self.manifest = Manifest(
            source_root=str(root.absolute()),
            keywords_used=self.config.keywords,
            total_files=len(files_final),
            approved_files=len(approved),
            pending_review=len(pending),
            excluded_files=len(excluded),
            files=files_final
        )
        
        # Clean up checkpoint
        if self.config.checkpoint_path.exists():
            self.config.checkpoint_path.unlink()
        
        junk_count = self._files_scanned - len(files) # Approximate, since junk returns a dummy FileInfo
        # Better: calculate junk from what we returned
        # Logic: _scan_file returns "excluded" status for junk.
        
        duplicate_excluded = self._duplicates_found
        
        logger.info(f"Discovery complete:")
        logger.info(f"  Total files scanned: {self._files_scanned}")
        logger.info(f"  Duplicates found: {duplicate_excluded}")
        # logger.info(f"  Junk files excluded: {junk_count} (no keywords + empty)")
        logger.info(f"  Unique files in manifest: {len(files_final)}")
        logger.info(f"  Approved: {len(approved)}")
        logger.info(f"  Pending review: {len(pending)}")
        logger.info(f"  Excluded (junk + duplicates): {len(excluded)}")
        
        return self.manifest
    
    def get_pending_review(self) -> List[FileInfo]:
        """Get files pending human review."""
        if not self.manifest:
            return []
        return [f for f in self.manifest.files if f.status == "pending_review"]
    
    def approve_file(self, file_path: str) -> None:
        """Approve a file for processing."""
        if not self.manifest:
            return
        for f in self.manifest.files:
            if f.path == file_path:
                f.status = "approved"
                self.manifest.approved_files += 1
                self.manifest.pending_review -= 1
                break
    
    def exclude_file(self, file_path: str) -> None:
        """Exclude a file from processing."""
        if not self.manifest:
            return
        for f in self.manifest.files:
            if f.path == file_path:
                f.status = "excluded"
                self.manifest.excluded_files += 1
                self.manifest.pending_review -= 1
                break
    
    def approve_all_pending(self) -> int:
        """Approve all pending files. Returns count approved."""
        if not self.manifest:
            return 0
        count = 0
        for f in self.manifest.files:
            if f.status == "pending_review":
                f.status = "approved"
                count += 1
        self.manifest.approved_files += count
        self.manifest.pending_review = 0
        return count


def main():
    """CLI entry point for Compass module."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="DocIndianaBones Compass - Document Discovery"
    )
    parser.add_argument(
        "root_dir",
        type=Path,
        help="Root directory to scan"
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=Path("1_compass/manifest.json"),
        help="Output manifest path (default: 1_compass/manifest.json)"
    )
    parser.add_argument(
        "-k", "--keywords",
        type=str,
        nargs="+",
        help="Additional keywords to search for"
    )
    parser.add_argument(
        "-t", "--threshold",
        type=float,
        default=0.5,
        help="Auto-approve threshold (default: 0.5)"
    )
    parser.add_argument(
        "--approve-all",
        action="store_true",
        help="Auto-approve all pending files"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    
    # Configure logging
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    # Build config
    config = CompassConfig(
        root_dir=args.root_dir,
        manifest_path=args.output,
        auto_approve_threshold=args.threshold
    )
    
    if args.keywords:
        config.keywords.extend(args.keywords)
    
    # Run discovery
    compass = Compass(config)
    manifest = compass.discover()
    
    # Handle pending files
    if args.approve_all:
        count = compass.approve_all_pending()
        logger.info(f"Auto-approved {count} pending files")
    
    # Save manifest
    args.output.parent.mkdir(parents=True, exist_ok=True)
    manifest.to_json(args.output)
    logger.info(f"Manifest saved to: {args.output}")
    
    # Report pending reviews
    pending = compass.get_pending_review()
    if pending:
        print(f"\n{len(pending)} files require review:")
        for f in pending[:10]:
            print(f"  {f.confidence_score:.2f}: {f.path}")
        if len(pending) > 10:
            print(f"  ... and {len(pending) - 10} more")


if __name__ == "__main__":
    main()
