"""
DocIndianaBones Excavator Module
================================

Logical block extraction from documents.

The Excavator module breaks documents into semantically coherent blocks
at logical boundaries (headers, section markers, code fences, etc.).

Features:
    - Logical boundary detection (not arbitrary character splits)
    - Configurable block size targets with backoff
    - Stream processing (no memory accumulation)
    - Checkpoint/resume capability
    - Preserves headers and structure

Usage:
    from src.excavator import Excavator
    from src.models import Manifest
    
    manifest = Manifest.from_json(Path("manifest.json"))
    excavator = Excavator()
    
    for block in excavator.extract_all(manifest):
        process(block)

Copyright © 2025 HaiberDyn. All rights reserved.
"""

import re
import logging
import time
import uuid
from pathlib import Path
from typing import List, Generator, Optional, Tuple
from dataclasses import dataclass

try:
    # Try relative imports (when src is part of a package)
    from .config import ExcavatorConfig, ThrottleConfig
    from .models import FileInfo, Manifest, Block, Checkpoint
except ImportError:
    # Fall back to absolute imports (when src is added to sys.path)
    from config import ExcavatorConfig, ThrottleConfig
    from models import FileInfo, Manifest, Block, Checkpoint

logger = logging.getLogger(__name__)


@dataclass
class BoundaryMatch:
    """A detected logical boundary in a document."""
    line_number: int
    boundary_type: str  # header, section_marker, code_fence, list_transition, blank
    level: int = 0  # For headers: 1-6
    text: str = ""


class Excavator:
    """
    Logical block extraction from documents.
    
    Breaks documents into semantically coherent blocks at logical
    boundaries, respecting size constraints.
    
    Attributes:
        config: ExcavatorConfig with size parameters
        throttle: ThrottleConfig for I/O rate limiting
    """
    
    # Regex patterns for boundary detection
    HEADER_PATTERN = re.compile(r'^(#{1,6})\s+(.+)$')
    SECTION_MARKER = re.compile(r'^(-{3,}|={3,}|\*{3,})$')
    CODE_FENCE = re.compile(r'^```')
    LIST_ITEM = re.compile(r'^(\s*)[-*+]\s+|^\s*\d+\.\s+')
    
    def __init__(
        self,
        config: Optional[ExcavatorConfig] = None,
        throttle: Optional[ThrottleConfig] = None
    ):
        """
        Initialize Excavator.
        
        Args:
            config: Excavator configuration (uses defaults if not provided)
            throttle: Throttle configuration for I/O stability
        """
        self.config = config or ExcavatorConfig()
        self.throttle = throttle or ThrottleConfig()
        
        self._blocks_extracted = 0
        self._current_backoff_level = 0
    
    def _get_target_size(self) -> int:
        """Get current target block size based on backoff level."""
        sizes = self.config.backoff_sizes
        index = min(self._current_backoff_level, len(sizes) - 1)
        return sizes[index]
    
    def _detect_boundaries(self, lines: List[str]) -> List[BoundaryMatch]:
        """
        Detect all logical boundaries in a document.
        
        Args:
            lines: Document lines
            
        Returns:
            List of BoundaryMatch objects
        """
        boundaries = []
        in_code_block = False
        prev_was_list = False
        
        for i, line in enumerate(lines):
            line_stripped = line.rstrip()
            
            # Code fence toggle
            if self.CODE_FENCE.match(line_stripped):
                in_code_block = not in_code_block
                boundaries.append(BoundaryMatch(
                    line_number=i,
                    boundary_type="code_fence",
                    text=line_stripped
                ))
                continue
            
            # Skip boundary detection inside code blocks
            if in_code_block:
                continue
            
            # Header detection
            header_match = self.HEADER_PATTERN.match(line_stripped)
            if header_match:
                level = len(header_match.group(1))
                text = header_match.group(2).strip()
                boundaries.append(BoundaryMatch(
                    line_number=i,
                    boundary_type="header",
                    level=level,
                    text=text
                ))
                prev_was_list = False
                continue
            
            # Section marker (---, ===, ***)
            if self.SECTION_MARKER.match(line_stripped):
                boundaries.append(BoundaryMatch(
                    line_number=i,
                    boundary_type="section_marker"
                ))
                prev_was_list = False
                continue
            
            # List transition detection
            is_list = bool(self.LIST_ITEM.match(line))
            if prev_was_list and not is_list and line_stripped:
                boundaries.append(BoundaryMatch(
                    line_number=i,
                    boundary_type="list_transition"
                ))
            prev_was_list = is_list
            
            # Large blank space (3+ consecutive blanks)
            if not line_stripped:
                # Look ahead for blank run
                blank_count = 1
                for j in range(i + 1, min(i + 5, len(lines))):
                    if not lines[j].strip():
                        blank_count += 1
                    else:
                        break
                
                if blank_count >= 3:
                    boundaries.append(BoundaryMatch(
                        line_number=i,
                        boundary_type="blank_section"
                    ))
        
        return boundaries
    
    def _find_split_points(
        self,
        lines: List[str],
        boundaries: List[BoundaryMatch],
        target_size: int
    ) -> List[int]:
        """
        Find optimal split points respecting size and boundaries.
        
        Args:
            lines: Document lines
            boundaries: Detected boundaries
            target_size: Target block size in bytes
            
        Returns:
            List of line numbers where splits should occur
        """
        if not boundaries:
            # No boundaries - split by size only
            return self._split_by_size(lines, target_size)
        
        splits = [0]  # Always start at beginning
        boundary_lines = {b.line_number for b in boundaries}
        
        current_size = 0
        last_split = 0
        
        for i, line in enumerate(lines):
            current_size += len(line.encode('utf-8'))
            
            # Check if we hit a boundary
            if i in boundary_lines and i > last_split:
                # Check if adding more content would exceed target
                if current_size >= target_size * 0.7:  # 70% of target
                    splits.append(i)
                    last_split = i
                    current_size = 0
            
            # Force split if we exceed target
            if current_size >= target_size:
                # Find nearest boundary
                nearest = self._find_nearest_boundary(i, boundary_lines, last_split)
                if nearest > last_split:
                    splits.append(nearest)
                    last_split = nearest
                    # Recalculate size from split point
                    current_size = sum(len(lines[j].encode('utf-8')) 
                                      for j in range(nearest, i + 1))
        
        return splits
    
    def _split_by_size(self, lines: List[str], target_size: int) -> List[int]:
        """Split document purely by size (fallback for no boundaries)."""
        splits = [0]
        current_size = 0
        
        for i, line in enumerate(lines):
            current_size += len(line.encode('utf-8'))
            if current_size >= target_size:
                splits.append(i)
                current_size = 0
        
        return splits
    
    def _find_nearest_boundary(
        self,
        current_line: int,
        boundary_lines: set,
        min_line: int
    ) -> int:
        """Find nearest boundary line to current position."""
        # Look backward first (prefer earlier split)
        for offset in range(0, current_line - min_line + 1):
            candidate = current_line - offset
            if candidate in boundary_lines and candidate > min_line:
                return candidate
        
        # Fall back to current line
        return current_line
    
    def _extract_header_for_block(
        self,
        lines: List[str],
        start_line: int,
        boundaries: List[BoundaryMatch]
    ) -> Optional[str]:
        """
        Find the header that applies to a block.
        
        Looks for the most recent header at or before the start line.
        """
        for boundary in reversed(boundaries):
            if boundary.line_number <= start_line and boundary.boundary_type == "header":
                return boundary.text
        return None
    
    def extract_file(
        self,
        file_info: FileInfo,
        target_size: Optional[int] = None
    ) -> Generator[Block, None, None]:
        """
        Extract blocks from a single file.
        
        Args:
            file_info: FileInfo for the file to process
            target_size: Override target block size
            
        Yields:
            Block objects
        """
        file_path = Path(file_info.path)
        
        if not file_path.exists():
            logger.warning(f"File not found: {file_path}")
            return
        
        # Throttle for WSL stability
        time.sleep(self.throttle.file_read_delay)
        
        try:
            content = file_path.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            try:
                content = file_path.read_text(encoding='latin-1')
            except Exception as e:
                logger.error(f"Cannot read {file_path}: {e}")
                return
        except Exception as e:
            logger.error(f"Error reading {file_path}: {e}")
            return
        
        lines = content.split('\n')
        
        if not lines:
            return
        
        # Detect boundaries
        boundaries = self._detect_boundaries(lines)
        
        # Find split points
        target = target_size or self._get_target_size()
        splits = self._find_split_points(lines, boundaries, target)
        
        # Ensure we have an end point
        if splits[-1] != len(lines):
            splits.append(len(lines))
        
        # Extract blocks
        for i in range(len(splits) - 1):
            start = splits[i]
            end = splits[i + 1]
            
            # Get content
            block_lines = lines[start:end]
            block_content = '\n'.join(block_lines)
            
            # Skip empty blocks
            if not block_content.strip():
                continue
            
            # Find header for this block
            header = self._extract_header_for_block(lines, start, boundaries)
            
            # Generate unique ID
            block_id = f"{file_path.stem}_{i}_{uuid.uuid4().hex[:8]}"
            
            block = Block(
                block_id=block_id,
                source_file=str(file_path.absolute()),
                start_line=start + 1,  # 1-indexed
                end_line=end,
                header=header,
                content=block_content,
                size=len(block_content.encode('utf-8')),
                file_modified=file_info.modified_time
            )
            
            self._blocks_extracted += 1
            yield block
    
    def extract_all(
        self,
        manifest: Manifest,
        resume: bool = True
    ) -> Generator[Block, None, None]:
        """
        Extract blocks from all approved files in manifest.
        
        Args:
            manifest: Manifest with files to process
            resume: If True, resume from checkpoint
            
        Yields:
            Block objects
        """
        approved_files = manifest.get_approved_files()
        
        if not approved_files:
            logger.warning("No approved files in manifest")
            return
        
        logger.info(f"Extracting blocks from {len(approved_files)} files")
        
        # Check for checkpoint
        start_index = 0
        if resume:
            checkpoint = Checkpoint.load(self.config.checkpoint_path)
            if checkpoint:
                start_index = checkpoint.position
                logger.info(f"Resuming from file {start_index}")
        
        for i, file_info in enumerate(approved_files):
            # Skip already processed files
            if i < start_index:
                continue
            
            logger.debug(f"Processing: {file_info.filename}")
            
            for block in self.extract_file(file_info):
                yield block
            
            # Checkpoint periodically
            if (i + 1) % self.throttle.checkpoint_frequency == 0:
                checkpoint = Checkpoint(
                    module="excavator",
                    last_processed=file_info.path,
                    position=i + 1
                )
                checkpoint.save(self.config.checkpoint_path)
                logger.info(f"Progress: {i + 1}/{len(approved_files)} files, {self._blocks_extracted} blocks")
        
        # Clean up checkpoint
        if self.config.checkpoint_path.exists():
            self.config.checkpoint_path.unlink()
        
        logger.info(f"Extraction complete: {self._blocks_extracted} blocks")
    
    def trigger_backoff(self) -> None:
        """
        Trigger size backoff (called on LLM timeout).
        
        Reduces target block size for subsequent extractions.
        """
        if self._current_backoff_level < len(self.config.backoff_sizes) - 1:
            self._current_backoff_level += 1
            logger.warning(f"Backoff triggered: target size now {self._get_target_size()} bytes")
    
    def reset_backoff(self) -> None:
        """Reset backoff to original target size."""
        self._current_backoff_level = 0


def main():
    """CLI entry point for Excavator module."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="DocIndianaBones Excavator - Block Extraction"
    )
    parser.add_argument(
        "manifest",
        type=Path,
        nargs="?",
        default=Path("1_compass/manifest_locked.json"),
        help="Path to manifest.json from Compass (default: 1_compass/manifest_locked.json)"
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=Path("2_excavator/all_blocks.jsonl"),
        help="Output blocks file (default: 2_excavator/all_blocks.jsonl)"
    )
    parser.add_argument(
        "-s", "--block-size",
        type=int,
        default=20480,
        help="Target block size in bytes (default: 20480)"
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
    
    # Load manifest
    manifest = Manifest.from_json(args.manifest)
    logger.info(f"Loaded manifest: {manifest.approved_files} approved files")
    
    # Configure excavator
    config = ExcavatorConfig(
        target_block_size=args.block_size,
        backoff_sizes=[args.block_size, args.block_size // 2, args.block_size // 4]
    )
    
    excavator = Excavator(config)
    
    # Extract blocks and write to JSONL
    import json
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        for block in excavator.extract_all(manifest):
            f.write(json.dumps(block.to_dict()) + '\n')
    
    logger.info(f"Blocks saved to: {args.output}")


if __name__ == "__main__":
    main()
