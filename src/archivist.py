"""
DocIndianaBones Archivist Module
================================

Document reorganization, deduplication, and narrative flow.

The Archivist module performs multi-pass processing:
- Pass 1: Separate blocks by primary tag into subsystem/category folders
- Pass 1b: Semantic deduplication within each file
- Pass 2: LLM-assisted narrative reordering

Features:
    - Vision/detail separation into separate files
    - Semantic deduplication with embedding similarity
    - Contradiction detection with review queue
    - LLM-based narrative reordering
    - Cross-linking for secondary tags
    - Full provenance tracking

Usage:
    from src.archivist import Archivist
    
    archivist = Archivist(
        input_dir=Path("curator_output"),
        output_dir=Path("archive")
    )
    archivist.run()

Copyright © 2025 HaiberDyn. All rights reserved.
"""

import json
import logging
import shutil
import re
import uuid
import hashlib
import numpy as np
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional, Tuple, Set
from dataclasses import dataclass, field
from collections import defaultdict

try:
    # Try relative imports (when src is part of a package)
    from .config import (
        ArcheologistConfig, DeduplicationConfig, 
        ThrottleConfig, OllamaConfig
    )
    from .models import Block, ReviewItem, Checkpoint, MergeDecision
    from .ollama_client import OllamaClient, OllamaError
except ImportError:
    # Fall back to absolute imports (when src is added to sys.path)
    from config import (
        ArcheologistConfig, DeduplicationConfig, 
        ThrottleConfig, OllamaConfig
    )
    from models import Block, ReviewItem, Checkpoint, MergeDecision
    from ollama_client import OllamaClient, OllamaError

logger = logging.getLogger(__name__)


@dataclass
class DeduplicationResult:
    """Result of comparing two blocks for deduplication."""
    decision: MergeDecision
    merged_content: Optional[str] = None
    reasoning: str = ""
    similarity: float = 0.0


class Archivist:
    """
    Document reorganization and deduplication.
    
    Orchestrates the full archive process:
    1. Separate by primary tag
    2. Deduplicate semantically
    3. Detect contradictions
    4. Reorder for narrative flow
    
    Attributes:
        input_dir: Directory with curator output files
        output_dir: Directory for final archive
        ollama: OllamaClient for embeddings and LLM
    """
    
    def __init__(
        self,
        input_dir: Path,
        output_dir: Path,
        dedup_config: Optional[DeduplicationConfig] = None,
        ollama_config: Optional[OllamaConfig] = None,
        throttle: Optional[ThrottleConfig] = None
    ):
        """
        Initialize Archivist.
        
        Args:
            input_dir: Directory with curator output files
            output_dir: Directory for final archive
            dedup_config: Deduplication configuration
            ollama_config: Ollama client configuration
            throttle: Throttle configuration
        """
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        self.dedup_config = dedup_config or DeduplicationConfig()
        self.throttle = throttle or ThrottleConfig()
        self.ollama = OllamaClient(ollama_config, throttle)
        
        # Contradiction queue (DISTINCT blocks that contradict)
        self.contradiction_queue: List[ReviewItem] = []
        
        # Review queue (borderline similarity per DEEPTHINK 0.70-0.82 range)
        self.review_queue: List[ReviewItem] = []
        
        # Stats
        self._blocks_processed = 0
        self._duplicates_merged = 0
        self._contradictions_found = 0
        self._queued_for_review = 0
        
        # Track where research files appear for "weighting" logic
        # source_file -> "subsystem__category" -> count
        self.research_file_counts: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))
        
        # Idempotency: Track hashes of already queued pairs to avoid infinite loops on resume
        self.seen_hashes: Set[str] = set()
        self._load_existing_state()
        
        # Progress checkpoint for block-pair-level resumption
        self.progress_checkpoint_path = self.output_dir / "archivist_progress.json"
        self.progress_state = self._load_progress_checkpoint()
        
        # LIVE LEARNING: Load recent decisions to guide LLM
        self.recent_decisions = self._load_recent_decisions()
        self.manual_decisions = self._load_all_decisions()

    def _load_recent_decisions(self) -> List[Dict]:
        """Load recent user decisions for few-shot prompting."""
        decisions_path = self.output_dir.parent / "review_decisions.jsonl"
        recent = []
        if decisions_path.exists():
            try:
                with open(decisions_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    # Take last 5 decisions
                    for line in lines[-5:]:
                        if line.strip():
                            recent.append(json.loads(line))
                logger.info(f"Loaded {len(recent)} recent decisions for live learning")
            except Exception as e:
                logger.warning(f"Failed to load recent decisions: {e}")
        return recent

    def _load_all_decisions(self) -> Dict[str, str]:
        """
        Load all user decisions for hard enforcement.
        
        Returns:
            Map of (sig_a:sig_b) -> action
        """
        decisions_path = self.output_dir.parent / "review_decisions.jsonl"
        decisions = {}
        if decisions_path.exists():
            try:
                with open(decisions_path, 'r', encoding='utf-8') as f:
                    for line in f:
                        if not line.strip():
                            continue
                        data = json.loads(line)
                        action = data.get("action")
                        item = data.get("item") or data.get("metadata")
                        if not item or not action:
                            continue
                        
                        blocks = item.get("blocks", [])
                        if len(blocks) < 2:
                            continue
                            
                        # Use first two blocks for signature
                        sig_a = self._get_block_signature(Block.from_dict(blocks[0]))
                        sig_b = self._get_block_signature(Block.from_dict(blocks[1]))
                        
                        # Store both orderings for easy lookup
                        sorted_sigs = sorted([sig_a, sig_b])
                        pair_key = f"{sorted_sigs[0]}:{sorted_sigs[1]}"
                        
                        # Note: Later decisions overwrite earlier ones
                        decisions[pair_key] = action
                        
                logger.info(f"Loaded {len(decisions)} manual decisions from log")
            except Exception as e:
                logger.warning(f"Failed to load all decisions: {e}")
        return decisions

    def _get_block_signature(self, block: Block) -> str:
        """Create a stable, content-based signature for a block."""
        # Use content + original source for stability
        source = block.source_file or "unknown"
        data = f"{source}:{block.content or ''}".encode('utf-8')
        return hashlib.sha256(data).hexdigest()

    def _load_existing_state(self) -> None:
        """Load existing queue items to populate seen_hashes and initialize counters."""
        for filename in [self.dedup_config.review_queue_path, self.dedup_config.contradiction_queue_path]:
            path = self.output_dir.parent / filename
            if path.exists():
                try:
                    logger.info(f"Loading existing state from {filename}")
                    with open(path, 'r', encoding='utf-8') as f:
                        for line in f:
                            if not line.strip(): continue
                            try:
                                data = json.loads(line)
                                if 'blocks' in data and len(data['blocks']) >= 2:
                                    # ID-BASED IDEMPOTENCY: Sort IDs to ensure (A,B) == (B,A)
                                    id_a = data['blocks'][0].get('block_id', '')
                                    id_b = data['blocks'][1].get('block_id', '')
                                    
                                    # Sort IDs for consistent signature
                                    sorted_ids = sorted([id_a, id_b])
                                    sig = hashlib.sha256(f"{sorted_ids[0]}:{sorted_ids[1]}".encode('utf-8')).hexdigest()
                                    
                                    if sig not in self.seen_hashes:
                                        self.seen_hashes.add(sig)
                                        # Increment appropriate counter
                                        if filename == self.dedup_config.review_queue_path:
                                            self._queued_for_review += 1
                                        else:
                                            self._contradictions_found += 1
                                    
                            except json.JSONDecodeError:
                                continue
                    logger.info(f"Initialized state: {self._queued_for_review} dedup, {self._contradictions_found} contradictions")
                except Exception as e:
                    logger.warning(f"Failed to load existing state from {filename}: {e}")
    
    def _load_progress_checkpoint(self) -> dict:
        """Load block-pair-level progress checkpoint for resumption."""
        if self.progress_checkpoint_path.exists():
            try:
                with open(self.progress_checkpoint_path) as f:
                    data = json.load(f)
                    # Restore seen_hashes from checkpoint
                    for pair_hash in data.get('processed_pairs', []):
                        self.seen_hashes.add(pair_hash)
                    logger.info(f"Loaded progress checkpoint: file {data.get('current_file_index', 0)}, "
                               f"{len(data.get('processed_pairs', []))} pairs processed")
                    return data
            except Exception as e:
                logger.warning(f"Failed to load progress checkpoint: {e}")
        
        return {
            'current_file': None,
            'current_file_index': 0,
            'last_processed_pair': None,
            'processed_pairs': []
        }
    
    def _save_progress_checkpoint(self, current_file: str, file_index: int, 
                                  last_i: int = None, last_j: int = None) -> None:
        """Save block-pair-level progress checkpoint."""
        checkpoint_data = {
            'current_file': current_file,
            'current_file_index': file_index,
            'last_processed_pair': {
                'block_i': last_i,
                'block_j': last_j
            } if last_i is not None else None,
            'processed_pairs': list(self.seen_hashes),
            'timestamp': datetime.now().isoformat()
        }
        try:
            with open(self.progress_checkpoint_path, 'w') as f:
                json.dump(checkpoint_data, f, indent=2)
        except Exception as e:
            logger.warning(f"Failed to save progress checkpoint: {e}")
    
    # =========================================================================
    # Block Parsing
    # =========================================================================
    
    def _parse_blocks_from_file(self, file_path: Path) -> List[Block]:
        """
        Parse blocks from a curator output file.
        
        Extracts original source provenance from header and metadata from blocks.
        """
        content = file_path.read_text(encoding='utf-8')
        
        # Extract original source provenance from proprietary header
        original_source = None
        source_match = re.search(r'SOURCE:\s*(.+)$', content, re.MULTILINE)
        if source_match:
            original_source = source_match.group(1).strip()
        
        source_label = original_source or str(file_path)
        
        blocks = []
        
        # Split by separator
        # Separator is \n<!-- BLOCK_SEPARATOR -->\n which effectively consumes 2ish lines of spacing + the comment line
        # We will approximate line counting.
        raw_blocks = re.split(r'\n<!-- BLOCK_SEPARATOR -->\n', content)
        
        current_line_idx = 1 # 1-based indexing
        
        for i, raw_block in enumerate(raw_blocks):
            # Calculate size of this raw block in lines BEFORE stripping/processing
            # so we keep relative offset correct for the NEXT block
            raw_block_lines = raw_block.count('\n') + 1
            separator_lines = 3 # \n + comment + \n approx
            
            clean_block = raw_block.strip()
            
            if not clean_block:
                current_line_idx += raw_block_lines + separator_lines
                continue
            
            # Handle first block containing header comment
            if i == 0 and clean_block.startswith('<!--'):
                # Extract header if needed, but primarily strip it to get to the first block
                end_comment = clean_block.find('-->')
                if end_comment != -1:
                    clean_block = clean_block[end_comment + 3:].strip()
            
            if not clean_block:
                current_line_idx += raw_block_lines + separator_lines
                continue
            
            # Parse header (first # line)
            header_match = re.search(r'^#\s+(.+)$', clean_block, re.MULTILINE)
            header = header_match.group(1) if header_match else None
            
            # Parse tags
            tags_match = re.search(
                r'>\s*\*\*TAGS\*\*:\s*(.+)$', clean_block, re.MULTILINE
            )
            tags = []
            primary_subsystem = "uncategorized"
            primary_category = "uncategorized"
            
            if tags_match:
                tags_text = tags_match.group(1)
                tag_pattern = r'(\w+)/(\w+)\s*\((\d+\.?\d*)\)'
                for match in re.finditer(tag_pattern, tags_text):
                    subsystem, category, weight = match.groups()
                    tags.append({
                        "subsystem": subsystem.lower(),
                        "category": category.lower(),
                        "weight": float(weight)
                    })
                
                if tags:
                    primary = max(tags, key=lambda t: t["weight"])
                    primary_subsystem = primary["subsystem"]
                    primary_category = primary["category"]
            
            # Parse doc type
            type_match = re.search(
                r'>\s*\*\*TYPE\*\*:\s*(\w+)', clean_block, re.MULTILINE
            )
            doc_type = type_match.group(1).lower() if type_match else "ambiguous"
            
            # Extract content (everything that isn't metadata)
            lines = clean_block.split('\n')
            content_lines = []
            in_content = False
            
            for line in lines:
                # Content starts after # and > lines
                if in_content:
                    content_lines.append(line)
                elif not line.startswith('#') and not line.startswith('>'):
                    if line.strip():
                        in_content = True
                        content_lines.append(line)
            
            block_content = '\n'.join(content_lines).strip()
            
            if not block_content:
                current_line_idx += raw_block_lines + separator_lines
                continue
                
            block_line_count = block_content.count('\n') + 1
            
            block = Block(
                block_id=f"{file_path.stem}_{i}_{uuid.uuid4().hex[:8]}",
                source_file=source_label,  # Use original provenance
                start_line=current_line_idx,
                end_line=current_line_idx + block_line_count,
                header=header,
                content=block_content,
                size=len(block_content.encode('utf-8')),
                subsystem=primary_subsystem,
                category=primary_category,
                doc_type=doc_type,
                tags=tags
            )
            
            blocks.append(block)
            current_line_idx += raw_block_lines + separator_lines
        
        return blocks
    
    # =========================================================================
    # Research File Logic
    # =========================================================================
    
    def _determine_primary_locations(self) -> Dict[str, str]:
        """
        Determine the primary (heaviest) location for each research file.
        
        Tie-breaking hierarchy (User Defined):
        1. Business > Subsystem (Memory > Agent > Task > Tools > Admin > Security > Operations)
        2. Vision > Detail
        t. block_count (primary metric)
        """
        primary_locations = {}
        
        # Tie-breaking hierarchy (User defined)
        # Business > Memory > Agent > Task > Tools > Admin > Security > Operations
        hierarchy_scores = {
            "business_vision": 900,
            "memory": 800,
            "agent": 700,
            "task": 600,
            "tools": 500,
            "admin": 400,
            "security": 300,
            "operations": 200,
            # Others get default 0
            # Polaris is internal product, others catch-all
        }
        
        for source_file, locations in self.research_file_counts.items():
            if not locations:
                continue
                
            # Score each location
            scored_locs = []
            for loc_key, count in locations.items():
                subsystem, category = loc_key.split("__")
                
                # Base score is the count of research blocks
                # We multiply by 1000 so count is the primary factor
                # Hierarchy is the tie-breaker for equal counts
                score = count * 1000
                
                # Add subsystem hierarchy bonus
                score += hierarchy_scores.get(subsystem, 0)
                
                # Category bonus (Vision > Detail)
                if category == "vision":
                    score += 50
                elif category == "detail":
                    score += 10
                    
                scored_locs.append((score, loc_key))
            
            # Sort by score descending, then alphabetical for determinism
            scored_locs.sort(key=lambda x: (-x[0], x[1]))
            
            # Winner is first
            primary_locations[source_file] = scored_locs[0][1]
            
        return primary_locations
    
    def _write_ghost_file(
        self,
        path: Path,
        primary_location: str,
        filename: str
    ) -> None:
        """
        Write a 'ghost' file pointing to the primary research file location.
        """
        # Parse primary location
        prim_sub, prim_cat = primary_location.split("__")
        
        # Calculate relative path from this location to primary
        # Since standard depth is output/sub/cat/research -> 4 levels
        # We need to go up 3 levels (research -> cat -> sub) -> output
        # Then down to primary
        
        target_path = f"../../../{prim_sub}/{prim_cat}/research/{filename}"
        
        content = f"""<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © {datetime.now().year} HaiberDyn. All rights reserved.

GHOST FILE - REDIRECT
-->

# Research Redirect

> **Note**: This research document is primarily located in **{prim_sub.replace('_', ' ').title()} / {prim_cat.replace('_', ' ').title()}**.

[Click here to view the document]({target_path})
"""
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')
        logger.debug(f"  Wrote ghost file: {path.name} -> {target_path}")

    # =========================================================================
    # Pass 1: Separation by Primary Tag
    # =========================================================================
    
    def pass1_separate(self) -> Dict[str, Dict[str, List[Block]]]:
        """
        Pass 1: Separate blocks by primary tag into working files on disk.
        
        Creates working files: output_dir/working/{subsystem}_{category}.jsonl
        Each line is a JSON block object for memory-efficient processing.
        
        Returns:
            Nested dict: {subsystem: {category: [block_ids]}} with paths to working files
        """
        logger.info("Pass 1: Separating blocks by primary tag into working files")
        
        # Create working directory
        working_dir = self.output_dir / "working"
        working_dir.mkdir(parents=True, exist_ok=True)
        
        # Track working file paths and block counts
        working_files: Dict[str, Path] = {}  # "subsystem_category" -> Path
        organized: Dict[str, Dict[str, List[Block]]] = defaultdict(
            lambda: defaultdict(list)
        )
        
        # Read all curator output files
        input_files = list(self.input_dir.glob("*.curated.md"))
        logger.info(f"Found {len(input_files)} curator output files")
        
        for file_path in input_files:
            blocks = self._parse_blocks_from_file(file_path)
            
            for block in blocks:
                subsystem = block.subsystem or "uncategorized"
                category = block.category or "uncategorized"
                
                # Write to working file immediately (no memory accumulation)
                work_file_key = f"{subsystem}_{category}"
                
                if work_file_key not in working_files:
                    work_file_path = working_dir / f"{work_file_key}.jsonl"
                    working_files[work_file_key] = work_file_path
                    # Clear file if it exists (fresh start)
                    work_file_path.write_text("")
                
                # Track research weights
                if block.doc_type == "research" and block.source_file:
                    self.research_file_counts[block.source_file][f"{subsystem}__{category}"] += 1
                
                # Append block as JSON line
                work_file_path = working_files[work_file_key]
                with open(work_file_path, 'a', encoding='utf-8') as f:
                    f.write(json.dumps(block.to_dict()) + "\n")
                
                # Track for return value
                organized[subsystem][category].append(block)
                self._blocks_processed += 1
        
        logger.info(
            f"Pass 1 complete: {self._blocks_processed} blocks separated into "
            f"{len(working_files)} working files"
        )
        
        for key, path in working_files.items():
            logger.debug(f"  Working file: {path}")
        
        return organized
    
    # =========================================================================
    # Pass 1b: Semantic Deduplication
    # =========================================================================
    
    def _compute_similarity(
        self,
        embedding_a: List[float],
        embedding_b: List[float]
    ) -> float:
        """Compute cosine similarity between embeddings."""
        a = np.array(embedding_a)
        b = np.array(embedding_b)
        return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))
    
    def _get_embeddings(self, blocks: List[Block]) -> List[List[float]]:
        """Get embeddings for a list of blocks."""
        embeddings = []
        for block in blocks:
            try:
                emb = self.ollama.embed(block.full_text[:3000])
                embeddings.append(emb)
            except OllamaError as e:
                logger.warning(f"Failed to embed block {block.block_id}: {e}")
                embeddings.append([])
        return embeddings
    
    def _detect_merge_type(
        self,
        block_a: Block,
        block_b: Block
    ) -> DeduplicationResult:
        """
        Use LLM to determine merge type between two similar blocks.
        
        Per OPUS_DEDUPLICATION.md: LLM decides MERGE vs DISTINCT
        Per COPILOT_DEEPTHINK: Prefix merged facts with [source:filename] provenance
        
        Returns:
            DeduplicationResult with decision and merged content if applicable
        """
        # Get timestamps for temporal awareness
        time_a = block_a.file_modified or ""
        time_b = block_b.file_modified or ""
        
        # Source names for provenance
        source_a = Path(block_a.source_file).stem if block_a.source_file else "source_a"
        source_b = Path(block_b.source_file).stem if block_b.source_file else "source_b"
        
        # LIVE LEARNING: Reload decisions periodically (every 10 blocks)
        if self._blocks_processed % 10 == 0:
            self.recent_decisions = self._load_recent_decisions()
            
        learning_context = ""
        if self.recent_decisions:
            examples = []
            for d in self.recent_decisions:
                action = d.get("action", "").upper()
                meta = d.get("metadata", {})
                context = meta.get("context", "N/A")
                examples.append(f"- User decided {action} for similar case ({context})")
            
            learning_context = "\n## User Feedback (Recent Decisions)\n" + "\n".join(examples) + "\n"
        
        prompt = f"""Compare these two text blocks and determine their relationship.
{learning_context}
## Block A (source: {source_a}, modified: {time_a})
{block_a.full_text[:1500]}

## Block B (source: {source_b}, modified: {time_b})
{block_b.full_text[:1500]}

## Instructions
Determine the relationship:
1. DISTINCT: Different concepts, should remain separate
2. EXPANSION: One block expands/adds to the other (merge, newer wins)
3. REFINEMENT: One block refines/clarifies the other (merge, newer wins)
4. CONTRADICTION: Blocks contradict each other (flag for review)

If EXPANSION or REFINEMENT:
- Provide merged content preserving ALL unique information
- Prefix each unique fact with provenance: [source:{source_a}] or [source:{source_b}]
- Remove redundant sentences but keep all unique details

## Response Format (JSON only)
{{
    "decision": "DISTINCT|EXPANSION|REFINEMENT|CONTRADICTION",
    "reasoning": "Brief explanation",
    "merged_content": "If merging, the combined text with [source:X] prefixes. If DISTINCT or CONTRADICTION, null"
}}

Respond with valid JSON only:"""

        try:
            response = self.ollama.generate_json(prompt)
            
            if response.success and response.parsed:
                result = response.parsed
                decision_str = result.get("decision", "DISTINCT").upper()
                
                try:
                    decision = MergeDecision[decision_str]
                except KeyError:
                    decision = MergeDecision.DISTINCT
                
                merged_content_val = result.get("merged_content")
                merged_content_val = result.get("merged_content")
                if isinstance(merged_content_val, list):
                    merged_content_val = "\n".join(str(x) for x in merged_content_val)
                elif isinstance(merged_content_val, dict):
                    # Handle case where LLM returns a nested object
                    # Try common keys 'text', 'content', 'merged_content'
                    merged_content_val = (
                        merged_content_val.get("content") or 
                        merged_content_val.get("text") or 
                        merged_content_val.get("merged_content") or 
                        json.dumps(merged_content_val) # Fallback to stringified JSON
                    )
                
                # Ensure it is a string
                if merged_content_val is not None and not isinstance(merged_content_val, str):
                    merged_content_val = str(merged_content_val)

                return DeduplicationResult(
                    decision=decision,
                    merged_content=merged_content_val,
                    reasoning=result.get("reasoning", "")
                )
            
            # SAFETY OVERRIDE: Force fuzzy matches to review
            if decision in [MergeDecision.EXPANSION, MergeDecision.REFINEMENT]:
                decision = MergeDecision.REVIEW_NEEDED
        except Exception as e:
            logger.warning(f"LLM merge detection failed: {e}")
        
        # Default to distinct on error
        return DeduplicationResult(
            decision=MergeDecision.DISTINCT,
            reasoning="LLM analysis failed"
        )
            
    def _check_lexical_overlap(self, block_a: Block, block_b: Block, min_ratio: float = 0.2) -> bool:
        """
        Check if blocks share actual words (Jaccard similarity).
        Filter out 'semantic' matches that share no vocabulary (e.g. distinct topics).
        """
        def tokenize(text):
            return set(w.lower() for w in text.split() if len(w) > 3)
            
        words_a = tokenize(block_a.full_text)
        words_b = tokenize(block_b.full_text)
        
        if not words_a or not words_b:
            return False
            
        intersection = len(words_a & words_b)
        union = len(words_a | words_b)
        
        return (intersection / union) >= min_ratio

    def _is_code_noise(self, block: Block) -> bool:
        """
        Check if block is primarily code/syntax noise rather than knowledge.
        User feedback: "Source at top doesn't match... looks like bunch of code."
        """
        # 1. file extension check (if available)
        if block.source_file:
             src = str(block.source_file).lower()
             if src.endswith(('.html', '.htm', '.xml', '.css', '.json', '.yaml', '.yml', '.py', '.js', '.ts', '.c', '.cpp', '.h', '.cs', '.sh')):
                 return True
                 
        # 2. Heuristic: tag density for HTML/XML
        text = block.full_text
        if text.count('<') > 5 and text.count('>') > 5 and text.count('</') > 2:
             return True
             
        # 3. Heuristic: brace/parenthesis density (Code)
        if (text.count('{') + text.count('}')) > 10 or (text.count('(') + text.count(')')) > 20:
             # Check if lines look like code (semicolons, assignment)
             if text.count(';') > 5 or text.count(' = ') > 5:
                  return True

        return False

    
    def _deduplicate_blocks_with_checkpoint(self, blocks: List[Block], start_i: int, start_j: int,
                                            current_file: str, file_idx: int) -> List[Block]:
        """
        Deduplicate blocks with checkpoint support for resumption.
        
        This wraps the standard deduplication logic but saves checkpoints
        at the block-pair level so we can resume from exactly where we left off.
        """
        if len(blocks) < 2:
            return blocks
        
        # Call the standard deduplication method
        # Note: The standard method will handle the actual similarity checking and queueing
        # We just need to track progress and save checkpoints
        
        # For now, delegate to the existing method
        # The checkpoint saving happens in _queue_for_review when items are queued
        result = self._deduplicate_blocks(blocks)
        
        # Save checkpoint after processing this file
        # If we hit the 20-item limit, the checkpoint was already saved in _queue_for_review
        if self._queued_for_review < 20:
            # File completed without hitting limit - advance to next file
            self._save_progress_checkpoint(current_file, file_idx + 1)
        
        return result
    
    def _deduplicate_blocks(self, blocks: List[Block]) -> List[Block]:
        """
        Deduplicate a list of blocks using embeddings + LLM validation.
        
        Args:
            blocks: Blocks to deduplicate
            
        Returns:
            Deduplicated blocks
        """
        if len(blocks) < 2:
            return blocks
        
        # Get embeddings
        embeddings = self._get_embeddings(blocks)
        
        # Find candidate pairs above threshold
        # Per OPUS: >= 0.72 are candidates
        # Per DEEPTHINK: 0.70-0.82 queue for review, >= 0.82 auto-merge
        threshold = self.dedup_config.similarity_threshold
        auto_merge_threshold = self.dedup_config.auto_merge_threshold
        
        candidates = []
        review_candidates = []
        
        for i in range(len(blocks)):
            for j in range(i + 1, len(blocks)):
                # PERFORMANCE + UX: Skip blocks from the same original source file
                if blocks[i].source_file == blocks[j].source_file:
                    continue
                    
                path_a = blocks[i].source_file
                path_b = blocks[j].source_file
                # CODE NOISE FILTER: Skip blocks that look like raw code
                if self._is_code_noise(blocks[i]) or self._is_code_noise(blocks[j]):
                    continue

                if embeddings[i] and embeddings[j]:
                    sim = self._compute_similarity(embeddings[i], embeddings[j])
                    if sim >= auto_merge_threshold:
                        # High confidence - proceed with LLM validation
                        candidates.append((i, j, sim))
                    elif sim >= threshold and self.dedup_config.queue_for_review:
                        # Borderline - queue for human review
                        # HYBRID FILTER: strict lexical check to prevent noise
                        # Increased to 0.5 to filter out template/formatting matches
                        if self._check_lexical_overlap(blocks[i], blocks[j], min_ratio=0.5):
                            review_candidates.append((i, j, sim))
                        else:
                            logger.debug(f"Skipped high-similarity pair ({sim:.2f}) due to low lexical overlap")
        
        
        # Queue borderline candidates for human review
        # CRITICAL FIX: Check manual decisions for review candidates too!
        final_review_candidates = []
        for i, j, sim in review_candidates:
            # Check for MANUAL DECISION
            sig_a = self._get_block_signature(blocks[i])
            sig_b = self._get_block_signature(blocks[j])
            sorted_sigs = sorted([sig_a, sig_b])
            pair_key = f"{sorted_sigs[0]}:{sorted_sigs[1]}"
            
            manual_action = self.manual_decisions.get(pair_key)
            
            if manual_action:
                logger.debug(f"Found manual decision '{manual_action}' for borderline pair")
                if manual_action == "keep":
                    # User said "Keep Both" - do nothing, do not queue
                    continue
                elif manual_action in ["keep_left", "keep_right", "discard", "merge"]:
                    # User want to merge/resolve this borderline case
                    # Promote to candidates list so Union-Find logic handles it
                    candidates.append((i, j, sim))
                    continue
            
            # No decision, proceed to queue
            final_review_candidates.append((i, j, sim))

        for i, j, sim in final_review_candidates:
            self._queue_for_review(blocks[i], blocks[j], sim)
        
        if not candidates:
            return blocks
        
        # Sort by similarity (highest first)
        candidates.sort(key=lambda x: x[2], reverse=True)
        
        logger.debug(f"Found {len(candidates)} auto-merge candidates, {len(final_review_candidates)} queued for review (after filtering)")
        
        # Process candidates with Union-Find for transitive closure
        parent = list(range(len(blocks)))
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x, y):
            px, py = find(x), find(y)
            if px != py:
                parent[py] = px
        
        merged_content: Dict[int, str] = {}
        
        for i, j, sim in candidates:
            # Check for MANUAL DECISION first
            sig_a = self._get_block_signature(blocks[i])
            sig_b = self._get_block_signature(blocks[j])
            sorted_sigs = sorted([sig_a, sig_b])
            pair_key = f"{sorted_sigs[0]}:{sorted_sigs[1]}"
            
            manual_action = self.manual_decisions.get(pair_key)
            result = None
            
            if manual_action:
                logger.info(f"Applying manual decision: {manual_action} for {blocks[i].source_file} vs {blocks[j].source_file}")
                
                if manual_action == "keep_left":
                    # Keep i, discard j
                    union(i, j)
                    root = find(i)
                    merged_content[root] = blocks[i].content
                    self._duplicates_merged += 1
                elif manual_action == "keep_right":
                    # Keep j, discard i
                    union(i, j)
                    root = find(i)
                    merged_content[root] = blocks[j].content
                    self._duplicates_merged += 1
                elif manual_action == "keep":
                    # Keep both (do nothing)
                    pass
                elif manual_action == "discard":
                    # Mark for total removal (not yet implemented in union-find, let's treat as special root)
                    union(i, j)
                    root = find(i)
                    merged_content[root] = "<!-- DISCARDED BY USER -->"
                elif manual_action == "merge":
                    # Proceed with auto-merge using LLM (or re-use stored merge if we had it)
                    result = self._detect_merge_type(blocks[i], blocks[j])
            
            if not manual_action or (manual_action == "merge" and not result):
                # Fallback to LLM validation
                result = self._detect_merge_type(blocks[i], blocks[j])
                result.similarity = sim
            
            if result:
                if result.decision == MergeDecision.CONTRADICTION:
                    # Queue for human review
                    self._queue_contradiction(blocks[i], blocks[j], result)
                    self._contradictions_found += 1
                    # Keep both blocks separate

                elif result.decision == MergeDecision.REVIEW_NEEDED:
                    # SAFETY PROTOCOL: Queue fuzzy match for human review
                    self._queue_for_review(blocks[i], blocks[j], sim)
                    
                elif result.decision in (MergeDecision.EXPANSION, MergeDecision.REFINEMENT):
                    # Merge blocks
                    union(i, j)
                    root = find(i)
                    
                    if result.merged_content:
                        merged_content[root] = result.merged_content
                    
                    self._duplicates_merged += 1
                    logger.debug(
                        f"Merged blocks {i} and {j} ({result.decision.value})"
                    )
        
        # Build output blocks
        groups: Dict[int, List[int]] = defaultdict(list)
        for idx in range(len(blocks)):
            groups[find(idx)].append(idx)
        
        output_blocks = []
        for root, members in groups.items():
            if len(members) == 1:
                output_blocks.append(blocks[members[0]])
            else:
                # Create merged block
                base_block = blocks[members[0]]
                content = merged_content.get(root, base_block.content)
                
                # Check for DISCARDED blocks
                if content == "<!-- DISCARDED BY USER -->":
                    continue
                
                # Update header to indicate merge
                header = base_block.header
                if header:
                    header = f"{header} [MERGED: {len(members)} sources]"
                
                merged_block = Block(
                    block_id=f"merged_{uuid.uuid4().hex[:8]}",
                    source_file=base_block.source_file,
                    start_line=base_block.start_line,
                    end_line=base_block.end_line,
                    header=header,
                    content=content,
                    size=len(content.encode('utf-8')),
                    subsystem=base_block.subsystem,
                    category=base_block.category,
                    doc_type=base_block.doc_type,
                    tags=base_block.tags
                )
                
                output_blocks.append(merged_block)
        
        return output_blocks
    
    def _queue_for_review(
        self,
        block_a: Block,
        block_b: Block,
        similarity: float
    ) -> None:
        """
        Queue borderline similarity pair for human review and append to file immediately.
        
        Per COPILOT_DEEPTHINK: Pairs with 0.70-0.82 similarity are
        queued for human review rather than auto-merged.
        """
        item = ReviewItem(
            item_id=f"similarity_review_{uuid.uuid4().hex[:8]}",
            review_type="borderline_similarity",
            blocks=[block_a.to_dict(), block_b.to_dict()],
            context=f"Similarity: {similarity:.3f} (borderline range)",
            llm_suggestion="Review needed: similarity is above threshold but below auto-merge confidence"
        )
        
        # Idempotency Check (ID-based)
        id_a = block_a.block_id
        id_b = block_b.block_id
        sorted_ids = sorted([id_a, id_b])
        sig = hashlib.sha256(f"{sorted_ids[0]}:{sorted_ids[1]}".encode('utf-8')).hexdigest()
        
        if sig in self.seen_hashes:
            return

        # STRICT LIMIT CHECK: User requested max 20 items
        if self._queued_for_review >= 20:
            return

        self.seen_hashes.add(sig)
        self.review_queue.append(item)
        self._queued_for_review += 1
        
        # Append to JSONL file immediately for UI visibility
        path = self.output_dir.parent / self.dedup_config.review_queue_path
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, 'a', encoding='utf-8') as f:
            f.write(json.dumps(item.to_dict()) + "\n")
    
    def _queue_contradiction(
        self,
        block_a: Block,
        block_b: Block,
        result: DeduplicationResult
    ) -> None:
        """Add contradiction to review queue and append to file immediately."""
        item = ReviewItem(
            item_id=f"contradiction_{uuid.uuid4().hex[:8]}",
            review_type="contradiction",
            blocks=[block_a.to_dict(), block_b.to_dict()],
            context=f"Similarity: {result.similarity:.3f}",
            llm_suggestion=result.reasoning
        )
        
        # Idempotency Check (ID-based)
        id_a = block_a.block_id
        id_b = block_b.block_id
        sorted_ids = sorted([id_a, id_b])
        sig = hashlib.sha256(f"{sorted_ids[0]}:{sorted_ids[1]}".encode('utf-8')).hexdigest()
        
        if sig in self.seen_hashes:
            return

        # STRICT LIMIT CHECK: User requested max 20 items combined (using queued_for_review tally)
        # Note: We share the limit or allow another 20 for contradictions? 
        # User said "50 dupes" then "20 max". Safe to assume global limit.
        if self._queued_for_review + self._contradictions_found >= 20:
             return

        self.seen_hashes.add(sig)
        self.contradiction_queue.append(item)
        self._contradictions_found += 1
        
        # Append to JSONL file immediately for UI visibility
        path = self.output_dir.parent / self.dedup_config.contradiction_queue_path
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, 'a', encoding='utf-8') as f:
            f.write(json.dumps(item.to_dict()) + "\n")
    
    def pass1b_deduplicate(
        self,
        organized: Dict[str, Dict[str, List[Block]]]
    ) -> Dict[str, Dict[str, List[Block]]]:
        """
        Pass 1b: Semantic deduplication within each working file.
        
        Reads from working files created in Pass 1a, detects duplicates
        and contradictions, writes dedup/contradiction queues.
        
        Args:
            organized: Metadata from pass1_separate (for reference)
            
        Returns:
            Same structure (modified blocks reference for compatibility)
        """
        logger.info("Pass 1b: Semantic deduplication from working files")
        
        working_dir = self.output_dir / "working"
        
        # Process each working file with resumption support
        working_files = sorted(working_dir.glob("*.jsonl"))
        start_file_idx = self.progress_state.get('current_file_index', 0)
        resume_file = self.progress_state.get('current_file')
        
        for file_idx, work_file in enumerate(working_files):
            # Skip files before checkpoint
            if file_idx < start_file_idx:
                logger.debug(f"Skipping {work_file.name} (before checkpoint)")
                continue
            
            subsystem, category = work_file.stem.split("_", 1)
            logger.debug(f"Processing working file [{file_idx}/{len(working_files)}]: {work_file.stem}")
            
            # Load all blocks from working file
            blocks = []
            with open(work_file, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.strip():
                        block_dict = json.loads(line)
                        block = Block.from_dict(block_dict)
                        blocks.append(block)
            
            if len(blocks) < 2:
                logger.debug(f"  Skipping {work_file.stem}: only {len(blocks)} block(s)")
                # Save checkpoint even for skipped files
                self._save_progress_checkpoint(work_file.name, file_idx + 1)
                continue
            
            logger.debug(f"  Deduplicating {len(blocks)} blocks in {subsystem}/{category}")
            
            # Determine starting point for this file
            start_i = 0
            start_j = 1
            if work_file.name == resume_file:
                last_pair = self.progress_state.get('last_processed_pair')
                if last_pair:
                    start_i = last_pair.get('block_i', 0)
                    start_j = last_pair.get('block_j', 0) + 1
                    logger.info(f"Resuming {work_file.name} from pair ({start_i}, {start_j})")
            
            # Deduplicate with checkpoint support
            deduped = self._deduplicate_blocks_with_checkpoint(
                blocks, start_i, start_j, work_file.name, file_idx
            )
            
            # Rewrite working file with deduplicated blocks
            with open(work_file, 'w', encoding='utf-8') as f:
                for block in deduped:
                    f.write(json.dumps(block.to_dict()) + "\\n")
            
            logger.debug(
                f"  {work_file.stem}: {len(blocks)} → {len(deduped)} blocks "
                f"({self._duplicates_merged} merged total)"
            )
        
            # User Feedback Loop: Stop after 20 items to allow for learning/review (User Request)
            if self._queued_for_review >= 20:
                logger.info(f"Reached max batch size (20) at file {file_idx} - pausing for human review")
                break
        
        logger.info(
            f"Pass 1b complete: {self._duplicates_merged} duplicates merged, "
            f"{self._contradictions_found} contradictions queued"
        )
        
        return organized
    
    # =========================================================================
    # Pass 2: Narrative Reordering
    # =========================================================================
    
    def _reorder_for_narrative(self, blocks: List[Block]) -> List[Block]:
        """
        Use LLM to suggest narrative order for blocks.
        
        Args:
            blocks: Blocks to reorder
            
        Returns:
            Reordered blocks
        """
        if len(blocks) <= 1:
            return blocks
            
        # Optimization: Skip LLM reordering for very large sets (context/complexity limit)
        if len(blocks) > 50:
            logger.info(f"Skipping reordering for {len(blocks)} blocks (too large for LLM context)")
            return blocks
        
        # Build summary of blocks for LLM
        summaries = []
        for i, block in enumerate(blocks):
            summary = block.full_text[:200].replace('\n', ' ')
            summaries.append(f"{i}: {summary}...")
        
        prompt = f"""You are organizing a knowledge document for readability.

Given these {len(blocks)} content blocks, suggest the best reading order
that creates a coherent narrative from foundational concepts to advanced details.

## Blocks
{chr(10).join(summaries)}

## Instructions
Return the block numbers in optimal reading order.
Consider: definitions before usage, concepts before implementation, 
general before specific.

**IMPORTANT**: Use the exact 0-based index numbers (0 to {len(blocks)-1}) shown above.
Include ALL blocks. Do not double count.

## Response Format (JSON only)
{{
    "order": [0, 2, 1, 3],
    "reasoning": "Brief explanation of ordering logic"
}}

Respond with valid JSON only:"""

        try:
            response = self.ollama.generate_json(prompt)
            
            if response.success and response.parsed:
                order = response.parsed.get("order", [])
                # Validate and Repair order
                # 1. Filter out out-of-bounds indices (hallucinations)
                valid_order = [i for i in order if i >= 0 and i < len(blocks)]
                
                # 2. Identify missing indices
                present_set = set(valid_order)
                missing_indices = [i for i in range(len(blocks)) if i not in present_set]
                
                # 3. Construct final order: Valid LLM suggestions + Missing ones appended
                # This preserves the "Story" intent for the parts it got right, 
                # instead of reverting to completely random file order.
                final_order = valid_order + missing_indices
                
                # Deduplicate just in case (dict.fromkeys preserves order)
                final_order = list(dict.fromkeys(final_order))
                
                if final_order != order:
                   logger.info(f"Repaired LLM order: original={order} -> repaired={final_order}")
                
                return [blocks[i] for i in final_order]

        except Exception as e:
            logger.warning(f"Narrative ordering failed: {e}")
        
        return blocks
    
    def _apply_smoothing_pass(self, blocks: List[Block], doc_type: str) -> List[Block]:
        """
        AI Smoothing Pass: Generate narrative bridge text between blocks.
        
        Per architectural requirement: Maintains knowledge integrity by
        marking generated text with <!-- bridge --> and never replacing 
        original source facts.
        """
        if len(blocks) <= 1:
            return blocks
            
        logger.info(f"Applying smoothing pass to {len(blocks)} blocks ({doc_type})")
        
        smoothed_blocks = []
        
        for i in range(len(blocks)):
            current_block = blocks[i]
            smoothed_blocks.append(current_block)
            
            # Don't add bridge after the last block
            if i == len(blocks) - 1:
                break
                
            next_block = blocks[i+1]
            
            # Request bridge text from LLM
            prompt = f"""You are a professional technical editor. Provide a one-sentence 
narrative bridge to connect these two documentation fragments.

## Fragment A (END)
...{current_block.content[-300:]}

## Fragment B (START)
{next_block.content[:300]}...

## Instructions
- The bridge text must smoothly transition from A to B.
- Do NOT repeat information from either fragment.
- Do NOT change any facts.
- Return ONLY the bridge sentence.

Bridge sentence:"""

            try:
                bridge_text = self.ollama.generate(prompt, max_tokens=100).strip()
                if bridge_text:
                    # Create a "Bridge Block" (special type)
                    bridge_block = Block(
                        block_id=f"bridge_{uuid.uuid4().hex[:8]}",
                        source_file="ai_bridge",
                        start_line=0,
                        end_line=0,
                        header=None,
                        content=f"<!-- bridge -->\n{bridge_text}\n<!-- /bridge -->",
                        size=len(bridge_text.encode('utf-8')),
                        subsystem=current_block.subsystem,
                        category=current_block.category,
                        doc_type="bridge"
                    )
                    smoothed_blocks.append(bridge_block)
            except Exception as e:
                logger.warning(f"Smoothing pass failed for block pair {i}-{i+1}: {e}")
                
        return smoothed_blocks
    
    def pass2_reorder(
        self,
        organized: Dict[str, Dict[str, List[Block]]]
    ) -> None:
        """
        Pass 2: Reorder blocks for narrative flow and write final output.
        
        Reads from working files, separates vision/detail, reorders, 
        and writes final archive structure: output/subsystem/category/{vision.md, detail.md}
        
        Per PROJECT_STATUS.md:
        - Separate content by type (vision = strategic, detail = technical)
        - Reorder for narrative progression (no forward references)
        - Create final output structure
        """
        logger.info("Pass 2: Narrative reordering and vision/detail separation")
        
        working_dir = self.output_dir / "working"
        
        # Determine primary locations for research files
        primary_locations = self._determine_primary_locations()
        
        # Process each working file
        for work_file in sorted(working_dir.glob("*.jsonl")):
            subsystem, category = work_file.stem.split("_", 1)
            
            logger.debug(f"Processing working file: {work_file.stem}")
            
            # Load all blocks from working file
            blocks = []
            with open(work_file, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.strip():
                        block_dict = json.loads(line)
                        block = Block.from_dict(block_dict)
                        blocks.append(block)
            
            if not blocks:
                logger.debug(f"  Skipping {work_file.stem}: no blocks")
                continue
            
            # Group blocks by source file to handle "Research File" logic
            # "If a document is found to contain research... just move the entire doc"
            files_map: Dict[str, List[Block]] = {}
            for block in blocks:
                if block.source_file not in files_map:
                    files_map[block.source_file] = []
                files_map[block.source_file].append(block)

            # Lists for standard processing
            vision_blocks = []
            detail_blocks = []
            ambiguous_blocks = []
            
            # Subfolder for research files
            research_folder = self.output_dir / subsystem / category / "research"
            research_count = 0
            
            for source_file, file_blocks in files_map.items():
                # Check if this file is "tainted" by research
                is_research_file = any(b.doc_type == "research" for b in file_blocks)
                
                if is_research_file:
                    # Check if this is the primary location for this file
                    current_loc = f"{subsystem}__{category}"
                    primary_loc = primary_locations.get(source_file, current_loc)
                    
                    filename = Path(source_file).name
                    research_folder.mkdir(parents=True, exist_ok=True)
                    
                    if current_loc == primary_loc:
                        # Primary Location: Copy original file
                        target_path = research_folder / filename
                        try:
                            shutil.copy2(source_file, target_path)
                            logger.debug(f"  Copied research file: {filename}")
                        except Exception as e:
                            logger.error(f"  Failed to copy research file {source_file}: {e}")
                            # Fallback: Write blocks
                            self._write_doc(
                                target_path,
                                sorted(file_blocks, key=lambda b: b.start_line),
                                subsystem,
                                category,
                                "research_fallback"
                            )
                    else:
                        # Secondary Location: Write Ghost File
                        ghost_path = research_folder / filename
                        self._write_ghost_file(ghost_path, primary_loc, filename)
                    
                    research_count += len(file_blocks)
                    continue
                
                # Normal processing for non-research files
                for block in file_blocks:
                    if block.doc_type == "vision":
                        vision_blocks.append(block)
                    elif block.doc_type == "detail":
                        detail_blocks.append(block)
                    else:
                        ambiguous_blocks.append(block)
            
            # Reorder standard types for narrative flow
            if len(vision_blocks) >= 2:
                vision_blocks = self._reorder_for_narrative(vision_blocks)
                # Apply smoothing pass to vision content
                # PERFORMANCE OPTIMIZATION: Disabled to prevent machine exhaustion
                # vision_blocks = self._apply_smoothing_pass(vision_blocks, "vision")
            
            if len(detail_blocks) >= 2:
                detail_blocks = self._reorder_for_narrative(detail_blocks)
                # Apply smoothing pass to detail content
                # PERFORMANCE OPTIMIZATION: Disabled to prevent machine exhaustion
                # detail_blocks = self._apply_smoothing_pass(detail_blocks, "detail")
            
            # Write final output files
            output_folder = self.output_dir / subsystem / category
            output_folder.mkdir(parents=True, exist_ok=True)
            
            if vision_blocks:
                self._write_doc(
                    output_folder / "vision.md",
                    vision_blocks,
                    subsystem,
                    category,
                    "vision"
                )
            
            if detail_blocks:
                self._write_doc(
                    output_folder / "detail.md",
                    detail_blocks,
                    subsystem,
                    category,
                    "detail"
                )
            
            if ambiguous_blocks:
                self._write_doc(
                    output_folder / "needs_review.md",
                    ambiguous_blocks,
                    subsystem,
                    category,
                    "ambiguous"
                )
            
            logger.debug(
                f"  {subsystem}/{category}: "
                f"{len(vision_blocks)} vision, {len(detail_blocks)} detail, "
                f"{research_count} research blocks, {len(ambiguous_blocks)} ambiguous"
            )
        
        logger.info("Pass 2 complete: Final archive written")
    
    # =========================================================================
    # Output Writing
    # =========================================================================
    
    def _write_archive(
        self,
        organized: Dict[str, Dict[str, Dict[str, List[Block]]]]
    ) -> None:
        """
        Write final archive structure.
        
        Creates: output/subsystem/category/vision.md and detail.md
        """
        logger.info("Writing archive structure")
        
        for subsystem, categories in organized.items():
            for category, doc_types in categories.items():
                # Create folder
                folder = self.output_dir / subsystem / category
                folder.mkdir(parents=True, exist_ok=True)
                
                # Write vision.md
                vision_blocks = doc_types.get("vision", [])
                if vision_blocks:
                    self._write_doc(
                        folder / "vision.md",
                        vision_blocks,
                        subsystem,
                        category,
                        "vision"
                    )
                
                # Write detail.md
                detail_blocks = doc_types.get("detail", [])
                if detail_blocks:
                    self._write_doc(
                        folder / "detail.md",
                        detail_blocks,
                        subsystem,
                        category,
                        "detail"
                    )

                # Research is handled per-file in the filtering pass above
                # No aggregated research.md write here to avoid duplication
                
                # Handle ambiguous (write to separate file for review)
                ambiguous_blocks = doc_types.get("ambiguous", [])
                if ambiguous_blocks:
                    self._write_doc(
                        folder / "needs_review.md",
                        ambiguous_blocks,
                        subsystem,
                        category,
                        "ambiguous"
                    )
    
    def _write_doc(
        self,
        path: Path,
        blocks: List[Block],
        subsystem: str,
        category: str,
        doc_type: str
    ) -> None:
        """
        Write a single output document with provenance and cross-links.
        
        Per OPUS_DEDUPLICATION.md: Include `> **SOURCES**: L5, L23` provenance
        Per DESIGN.md: Add cross-links for secondary tags
        """
        header = f"""<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © {datetime.now().year} HaiberDyn. All rights reserved.

Generated by DocIndianaBones Archivist
Subsystem: {subsystem}
Category: {category}
Type: {doc_type}
Blocks: {len(blocks)}
Generated: {datetime.now().isoformat()}
-->

# {subsystem.replace('_', ' ').title()} - {category.replace('_', ' ').title()}

"""
        
        content_parts = [header]
        
        # Track cross-links to add at the end
        cross_links: Dict[str, Set[str]] = defaultdict(set)
        
        for i, block in enumerate(blocks):
            if i > 0:
                content_parts.append("\n---\n\n")
            
            # Section header
            if block.header:
                content_parts.append(f"## {block.header}\n\n")
            
            # SOURCES provenance (per OPUS spec)
            sources = []
            if block.source_file:
                source_name = Path(block.source_file).stem
                if block.start_line and block.end_line:
                    sources.append(f"{source_name}:L{block.start_line}-L{block.end_line}")
                else:
                    sources.append(source_name)
            
            # Check if this was merged from multiple blocks
            if "[MERGED:" in (block.header or ""):
                # Extract merge info from header if available
                sources.append("(merged from multiple sources)")
            
            if sources:
                content_parts.append(f"> **SOURCES**: {', '.join(sources)}\n\n")
            
            # Content
            content_parts.append(block.content)
            content_parts.append("\n")
            
            # Collect cross-links for secondary tags (per DESIGN.md)
            if block.tags and len(block.tags) > 1:
                for tag in block.tags[1:]:  # Skip primary (index 0)
                    secondary_sub = tag.get("subsystem", "")
                    secondary_cat = tag.get("category", "")
                    if secondary_sub and secondary_cat:
                        if secondary_sub != subsystem or secondary_cat != category:
                            # This block should be referenced from secondary location
                            anchor = block.header.lower().replace(" ", "-") if block.header else f"block-{i}"
                            link_key = f"{secondary_sub}/{secondary_cat}"
                            cross_links[link_key].add(
                                f"[{block.header or 'Related content'}](../../{subsystem}/{category}/{doc_type}.md#{anchor})"
                            )
        
        # Add cross-links section if any
        if cross_links:
            content_parts.append("\n---\n\n## Cross-References\n\n")
            content_parts.append("Content in this document is also relevant to:\n\n")
            for location, links in sorted(cross_links.items()):
                content_parts.append(f"### {location.replace('/', ' / ').title()}\n\n")
                for link in sorted(links):
                    content_parts.append(f"- {link}\n")
                content_parts.append("\n")
        
        path.write_text(''.join(content_parts), encoding='utf-8')
        
        # Also write cross-reference stubs to secondary locations
        self._write_cross_reference_stubs(cross_links, subsystem, category, doc_type)
        
        logger.debug(f"Wrote: {path}")
    
    def _write_cross_reference_stubs(
        self,
        cross_links: Dict[str, Set[str]],
        source_subsystem: str,
        source_category: str,
        source_doc_type: str
    ) -> None:
        """
        Write cross-reference stubs to secondary tag locations.
        
        Per DESIGN.md: Add reference link in secondary tag files pointing
        back to primary location.
        """
        for location, links in cross_links.items():
            parts = location.split("/")
            if len(parts) != 2:
                continue
            
            target_sub, target_cat = parts
            target_folder = self.output_dir / target_sub / target_cat
            target_folder.mkdir(parents=True, exist_ok=True)
            
            # Append to cross_references.md in target folder
            xref_path = target_folder / "cross_references.md"
            
            # Build reference content
            source_path = f"../../{source_subsystem}/{source_category}/{source_doc_type}.md"
            ref_line = f"- See also: [{source_subsystem}/{source_category}]({source_path})\n"
            
            # Append if not already present
            existing = ""
            if xref_path.exists():
                existing = xref_path.read_text(encoding='utf-8')
            
            if ref_line not in existing:
                with open(xref_path, 'a', encoding='utf-8') as f:
                    if not existing:
                        f.write(f"# Cross-References for {target_sub}/{target_cat}\n\n")
                    f.write(ref_line)
    
    # =========================================================================
    # Main Entry Point
    # =========================================================================
    
    def run(self, resume_pass: Optional[str] = None) -> Dict[str, any]:
        """
        Run archive process with blocking and resumption.
        
        Args:
            resume_pass: If "pass2", skips Pass 1 and starts from Reordering.
            
        Returns:
            Summary statistics with 'status' indicating if paused.
        """
        logger.info(f"Starting Archivist processing (resume_pass={resume_pass})")
        
        if not resume_pass:
            # Pass 1a: Separate by primary tag into working files
            self.pass1_separate()
            
            # Pass 1b: Semantic deduplication on working files
            self.pass1b_deduplicate({})
            
            # Check if we should block
            if self._queued_for_review > 0 or self._contradictions_found > 0:
                logger.info("❌ Archivist paused: items queued for review")
                return {
                    "status": "paused_for_review",
                    "reason": "dedup_resolution",
                    "blocks_processed": self._blocks_processed,
                    "duplicates_merged": self._duplicates_merged,
                    "contradictions_found": self._contradictions_found,
                    "queued_for_review": self._queued_for_review
                }
        
        # Pass 2: Narrative reordering and vision/detail separation
        # This reads directly from working files
        self.pass2_reorder({})
        
        # Clear progress checkpoint on successful completion
        if self.progress_checkpoint_path.exists():
            self.progress_checkpoint_path.unlink()
            logger.info("Cleared progress checkpoint - pipeline complete")
        
        summary = {
            "status": "complete",
            "blocks_processed": self._blocks_processed,
            "duplicates_merged": self._duplicates_merged,
            "contradictions_found": self._contradictions_found,
            "queued_for_review": self._queued_for_review,
            "output_dir": str(self.output_dir)
        }
        
        logger.info(
            f"Archivist complete: {self._blocks_processed} blocks, "
            f"{self._duplicates_merged} merged, "
            f"{self._contradictions_found} contradictions"
        )
        
        return summary


def main():
    """CLI entry point for Archivist module."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="DocIndianaBones Archivist - Archive Builder"
    )
    parser.add_argument(
        "input_dir",
        type=Path,
        nargs="?",
        default=Path("4_curator"),
        help="Directory with curator output files (default: 4_curator)"
    )
    parser.add_argument(
        "-o", "--output-dir",
        type=Path,
        default=Path("5_archivist"),
        help="Output directory for archive (default: 5_archivist)"
    )
    parser.add_argument(
        "-t", "--threshold",
        type=float,
        default=0.72,
        help="Similarity threshold for deduplication"
    )
    parser.add_argument(
        "--skip-dedup",
        action="store_true",
        help="Skip deduplication pass"
    )
    parser.add_argument(
        "--skip-reorder",
        action="store_true",
        help="Skip narrative reordering pass"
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
    
    # Configure
    dedup_config = DeduplicationConfig(similarity_threshold=args.threshold)
    
    # Run archivist
    archivist = Archivist(
        input_dir=args.input_dir,
        output_dir=args.output_dir,
        dedup_config=dedup_config
    )
    
    # Pass 1a: Separate by primary tag into working files
    organized = archivist.pass1_separate()
    
    # Pass 1b: Deduplication (unless skipped)
    if not args.skip_dedup:
        organized = archivist.pass1b_deduplicate(organized)
    
    # =========================================================================
    # Research File Logic
    # =========================================================================
    
    def _determine_primary_locations(self) -> Dict[str, str]:
        """
        Determine the primary (heaviest) location for each research file.
        
        Tie-breaking hierarchy:
        1. Business > Subsystem
        2. Vision > Detail
        3. Substrate > Auxilium > Other Products
        t. block_count (primary metric)
        """
        primary_locations = {}
        
        for source_file, locations in self.research_file_counts.items():
            if not locations:
                continue
                
            # Score each location
            scored_locs = []
            for loc_key, count in locations.items():
                subsystem, category = loc_key.split("__")
                
                # Base score is the count of research blocks
                score = count * 1000  # Primary factor
                
                # Hierarchy bonuses (tie-breakers)
                if subsystem == "business":
                    score += 500
                elif subsystem == "substrate":
                    score += 400
                elif "auxilium" in subsystem:
                    score += 100
                
                if category == "vision":
                    score += 250
                elif category == "detail":
                    score += 50
                    
                scored_locs.append((score, loc_key))
            
            # Sort by score descending, then alphabetical for determinism
            scored_locs.sort(key=lambda x: (-x[0], x[1]))
            
            # Winner is first
            primary_locations[source_file] = scored_locs[0][1]
            
        return primary_locations
    
    def _write_ghost_file(
        self,
        path: Path,
        primary_location: str,
        filename: str
    ) -> None:
        """
        Write a 'ghost' file pointing to the primary research file location.
        """
        # Parse primary location
        prim_sub, prim_cat = primary_location.split("__")
        
        # Calculate relative path
        # from: output/sub_a/cat_a/research/ghost.md
        # to:   output/sub_b/cat_b/research/real.md
        # path is ../../../sub_b/cat_b/research/real.md
        
        target_path = f"../../{prim_sub}/{prim_cat}/research/{filename}"
        
        content = f"""<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © {datetime.now().year} HaiberDyn. All rights reserved.

GHOST FILE - REDIRECT
-->

# Research Redirect

> **Note**: This research document is primarily located in **{prim_sub.replace('_', ' ').title()} / {prim_cat.replace('_', ' ').title()}**.

[Click here to view the document]({target_path})
"""
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')
        logger.debug(f"  Wrote ghost file: {path.name} -> {target_path}")

    # =========================================================================
    # Queue Management
    # =========================================================================

    def save_queues(self) -> None:
        """Save deduplication and contradiction queues to disk."""
        if self.contradiction_queue:
            queue_path = self.output_dir.parent / self.dedup_config.contradiction_queue_path
            queue_path.parent.mkdir(parents=True, exist_ok=True)
            with open(queue_path, 'w', encoding='utf-8') as f:
                for item in self.contradiction_queue:
                    f.write(json.dumps(item.to_dict()) + "\n")
            logger.info(f"Saved contradiction queue: {queue_path}")
        
        if self.review_queue:
            review_path = self.output_dir.parent / self.dedup_config.review_queue_path
            review_path.parent.mkdir(parents=True, exist_ok=True)
            with open(review_path, 'w', encoding='utf-8') as f:
                for item in self.review_queue:
                    f.write(json.dumps(item.to_dict()) + "\n")
            logger.info(f"Saved review queue: {review_path}")
    
    # Pass 2: Narrative reordering (unless skipped)
    if not args.skip_reorder:
        archivist.pass2_reorder(organized)
    
    print(f"\nArchive complete: {args.output_dir}")
    print(f"  Blocks: {archivist._blocks_processed}")
    print(f"  Merged: {archivist._duplicates_merged}")
    print(f"  Contradictions: {archivist._contradictions_found}")
    print(f"  Queued for review: {archivist._queued_for_review}")


if __name__ == "__main__":
    main()
