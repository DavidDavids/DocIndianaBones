"""
DocIndianaBones Curator Module
==============================

Document writer with metadata and provenance tracking.

The Curator module receives classified blocks and writes them to output
files with proper metadata headers, tag blocks, and source provenance.

Features:
    - Proprietary headers with source provenance
    - Tag blocks with weighted classifications
    - Incremental writes (no memory accumulation)
    - Tag merging for consecutive same-tag blocks
    - Content integrity auditing

Usage:
    from src.curator import Curator
    from src.models import Block
    
    curator = Curator(output_dir=Path("curator_output"))
    
    for block in classified_blocks:
        curator.write_block(block)
    
    curator.finalize()

Copyright © 2025 HaiberDyn. All rights reserved.
"""

import logging
import hashlib
from pathlib import Path
from datetime import datetime
from typing import Dict, Optional, List
from dataclasses import dataclass, field

try:
    # Try relative imports (when src is part of a package)
    from .config import ThrottleConfig
    from .models import Block, Checkpoint
except ImportError:
    # Fall back to absolute imports (when src is added to sys.path)
    from config import ThrottleConfig
    from models import Block, Checkpoint

logger = logging.getLogger(__name__)


# Proprietary header template
PROPRIETARY_HEADER = """<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © {year} HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: {source_path}
PROCESSED: {timestamp}
NOTE: Original source file may no longer exist at this location.
-->

"""


@dataclass
class OutputFile:
    """Tracks state of an output file being written."""
    
    path: Path
    source_file: str
    last_tags: Optional[str] = None
    block_count: int = 0
    total_bytes: int = 0
    content_hashes: List[str] = field(default_factory=list)


class Curator:
    """
    Document writer with metadata and provenance.
    
    Writes classified blocks to output files, one file per source document,
    with proper metadata headers and tag blocks.
    
    Attributes:
        output_dir: Directory for output files
        throttle: ThrottleConfig for I/O stability
    """
    
    def __init__(
        self,
        output_dir: Path,
        throttle: Optional[ThrottleConfig] = None
    ):
        """
        Initialize Curator.
        
        Args:
            output_dir: Directory for output files
            throttle: Throttle configuration
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        self.throttle = throttle or ThrottleConfig()
        
        # Track open files
        self._files: Dict[str, OutputFile] = {}
        
        # Stats
        self._blocks_written = 0
        self._files_created = 0
        self._audit_failures: List[str] = []
    
    def _get_output_path(self, source_file: str, file_id: int) -> Path:
        """
        Generate output path for a source file.
        
        Creates subdirectories to mirror source structure.
        """
        source = Path(source_file)
        
        # Use source filename with .curated.md extension and unique ID prefix
        # This prevents collisions when multiple source files have the same name
        output_name = f"{file_id:04d}_{source.stem}.curated.md"
        
        return self.output_dir / output_name
    
    def _hash_content(self, content: str) -> str:
        """Generate hash of content for integrity checking."""
        return hashlib.sha256(content.encode('utf-8')).hexdigest()
    
    def _format_tags_line(self, block: Block) -> str:
        """Format tags line for a block."""
        if not block.tags:
            tag = f"{block.subsystem}/{block.category}"
            return f"> **TAGS**: {tag} (1.00)"
        
        tags_parts = []
        for tag in block.tags:
            subsystem = tag.get("subsystem", "uncategorized")
            category = tag.get("category", "uncategorized")
            weight = tag.get("weight", 0.0)
            tags_parts.append(f"{subsystem}/{category} ({weight:.2f})")
        
        return f"> **TAGS**: {', '.join(tags_parts)}"
    
    def _write_header(self, output_file: OutputFile) -> None:
        """Write proprietary header to new file."""
        header = PROPRIETARY_HEADER.format(
            year=datetime.now().year,
            source_path=output_file.source_file,
            timestamp=datetime.now().isoformat()
        )
        
        with open(output_file.path, 'w', encoding='utf-8') as f:
            f.write(header)
        
        output_file.total_bytes = len(header.encode('utf-8'))
    
    def _get_or_create_file(self, block: Block) -> OutputFile:
        """Get or create output file for a block's source."""
        source = block.source_file
        
        if source not in self._files:
            # Generate next ID (1-based)
            next_id = self._files_created + 1
            output_path = self._get_output_path(source, next_id)
            
            output_file = OutputFile(
                path=output_path,
                source_file=source
            )
            
            # Write header
            self._write_header(output_file)
            self._files[source] = output_file
            self._files_created += 1
            
            logger.debug(f"Created output file: {output_path}")
        
        return self._files[source]
    
    def write_block(self, block: Block) -> None:
        """
        Write a single block to its output file.
        
        Handles tag merging for consecutive same-tag blocks.
        
        Args:
            block: Classified block to write
        """
        output_file = self._get_or_create_file(block)
        
        # Format current tags
        tags_line = self._format_tags_line(block)
        
        # Build block content
        content_parts = []
        
        # Add separator if not first block
        if output_file.block_count > 0:
            content_parts.append("\n\n<!-- BLOCK_SEPARATOR -->\n\n")
        
        # Add header if present
        if block.header:
            content_parts.append(f"# {block.header}\n\n")
        
        # Add tags line (check for merge with previous)
        if tags_line != output_file.last_tags:
            content_parts.append(f"{tags_line}\n\n")
            output_file.last_tags = tags_line
        
        # Add doc type marker
        if block.doc_type:
            content_parts.append(f"> **TYPE**: {block.doc_type}\n\n")
        
        # Add content
        content_parts.append(block.content)
        content_parts.append("\n")
        
        # Join and write
        block_text = ''.join(content_parts)
        
        with open(output_file.path, 'a', encoding='utf-8') as f:
            f.write(block_text)
        
        # Track for audit
        output_file.block_count += 1
        output_file.total_bytes += len(block_text.encode('utf-8'))
        output_file.content_hashes.append(self._hash_content(block.content))
        
        self._blocks_written += 1
    
    def write_all(self, blocks: List[Block], resume: bool = True) -> None:
        """
        Write all blocks to output files.
        
        Args:
            blocks: Classified blocks to write
            resume: Whether to resume from checkpoint
        """
        checkpoint_path = self.output_dir / "curator_checkpoint.json"
        start_index = 0
        
        if resume:
            checkpoint = Checkpoint.load(checkpoint_path)
            if checkpoint:
                start_index = checkpoint.position
                logger.info(f"Resuming from block {start_index}")
        
        for i, block in enumerate(blocks):
            if i < start_index:
                continue
            
            self.write_block(block)
            
            # Checkpoint periodically
            if (i + 1) % self.throttle.checkpoint_frequency == 0:
                checkpoint = Checkpoint(
                    module="curator",
                    last_processed=block.block_id,
                    position=i + 1
                )
                checkpoint.save(checkpoint_path)
                logger.info(f"Progress: {i + 1}/{len(blocks)} blocks written")
        
        # Clean up checkpoint
        if checkpoint_path.exists():
            checkpoint_path.unlink()
        
        logger.info(f"Writing complete: {self._blocks_written} blocks to {self._files_created} files")
    
    def audit_file(self, output_file: OutputFile) -> bool:
        """
        Audit an output file for integrity.
        
        Verifies content was written correctly.
        
        Args:
            output_file: File to audit
            
        Returns:
            True if audit passes
        """
        if not output_file.path.exists():
            logger.error(f"Audit failed: file missing: {output_file.path}")
            return False
        
        actual_size = output_file.path.stat().st_size
        
        # Allow some variance for encoding differences
        size_diff = abs(actual_size - output_file.total_bytes)
        tolerance = output_file.total_bytes * 0.01  # 1% tolerance
        
        if size_diff > tolerance:
            logger.error(
                f"Audit failed: size mismatch for {output_file.path}: "
                f"expected ~{output_file.total_bytes}, got {actual_size}"
            )
            return False
        
        logger.debug(f"Audit passed: {output_file.path}")
        return True
    
    def finalize(self) -> Dict[str, any]:
        """
        Finalize all output files and run audits.
        
        Returns:
            Summary statistics
        """
        audit_passed = 0
        audit_failed = 0
        
        for source, output_file in self._files.items():
            if self.audit_file(output_file):
                audit_passed += 1
            else:
                audit_failed += 1
                self._audit_failures.append(output_file.path)
        
        summary = {
            "blocks_written": self._blocks_written,
            "files_created": self._files_created,
            "audit_passed": audit_passed,
            "audit_failed": audit_failed,
            "failures": [str(p) for p in self._audit_failures]
        }
        
        if audit_failed > 0:
            logger.warning(f"Audit: {audit_passed} passed, {audit_failed} FAILED")
        else:
            logger.info(f"Audit: all {audit_passed} files passed")
        
        return summary
    
    def get_output_files(self) -> List[Path]:
        """Get list of all output file paths."""
        return [f.path for f in self._files.values()]


def main():
    """CLI entry point for Curator module."""
    import argparse
    import json
    
    parser = argparse.ArgumentParser(
        description="DocIndianaBones Curator - Document Writer"
    )
    parser.add_argument(
        "blocks_file",
        type=Path,
        nargs="?",
        default=Path("3_archeologist/classified_blocks.jsonl"),
        help="Path to classified_blocks.jsonl from Archeologist (default: 3_archeologist/classified_blocks.jsonl)"
    )
    parser.add_argument(
        "-o", "--output-dir",
        type=Path,
        default=Path("4_curator"),
        help="Output directory for curated files (default: 4_curator)"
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
    
    # Load blocks
    blocks = []
    with open(args.blocks_file, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                blocks.append(Block.from_dict(json.loads(line)))
    logger.info(f"Loaded {len(blocks)} classified blocks")
    
    # Write with curator
    curator = Curator(output_dir=args.output_dir)
    curator.write_all(blocks)
    
    # Finalize and audit
    summary = curator.finalize()
    
    print(f"\nCuration complete:")
    print(f"  Blocks written: {summary['blocks_written']}")
    print(f"  Files created: {summary['files_created']}")
    print(f"  Audit: {summary['audit_passed']} passed, {summary['audit_failed']} failed")


if __name__ == "__main__":
    main()
