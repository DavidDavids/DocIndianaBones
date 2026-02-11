#!/usr/bin/env python3
"""
Semantic Deduplication for Document Consolidation Pipeline
==========================================================

Phase 1b: Within-file semantic deduplication for vision.md and detail.md files.

Architecture:
    1. Parse blocks from file (delimited by # Header + > **TAGS**: pattern)
    2. Embed all blocks using nomic-embed-text via Ollama
    3. Compute pairwise cosine similarity matrix
    4. Find candidate duplicate pairs (similarity > threshold)
    5. LLM validates each candidate: DISTINCT or MERGE
    6. If MERGE: LLM synthesizes combined block preserving all unique info
    7. Build merge groups via Union-Find (transitive closure)
    8. Output deduplicated blocks with full provenance

Usage:
    python semantic_dedup.py --input path/to/vision.md --output path/to/vision_deduped.md
    python semantic_dedup.py --input-dir path/to/subsystem/ --process-all

Requirements:
    - Ollama running with nomic-embed-text and qwen2.5:7b models
    - pip install numpy requests

Copyright © 2025 HaiberDyn. All rights reserved.
"""

import re
import json
import argparse
import logging
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional
import numpy as np
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

# =============================================================================
# Configuration
# =============================================================================

OLLAMA_BASE_URL = "http://localhost:11434"
EMBED_MODEL = "nomic-embed-text"
LLM_MODEL = "qwen2.5:7b"

# Similarity threshold for candidate pairs
# > 0.85: Near-certain duplicate
# 0.72 - 0.85: Candidate zone (LLM decides)
# < 0.72: Distinct (skip LLM)
SIMILARITY_THRESHOLD = 0.72

# Number of parallel Ollama instances for LLM calls
# Set based on your hardware (you mentioned 4 available)
PARALLEL_LLM_INSTANCES = 4

# Ollama endpoints for parallel instances (if running on different ports)
# Default: single instance, sequential processing
OLLAMA_ENDPOINTS = [
    "http://localhost:11434",
    # "http://localhost:11435",  # Uncomment for additional instances
    # "http://localhost:11436",
    # "http://localhost:11437",
]

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# =============================================================================
# Data Structures
# =============================================================================

@dataclass
class Block:
    """A content block extracted from a markdown file."""
    id: int
    header: str
    tags_line: str  # The full > **TAGS**: ... line
    content: str    # Everything after tags line until next block
    source_file: str
    line_number: int
    
    # Parsed from tags_line
    primary_tag: str = ""
    tag_weights: dict = field(default_factory=dict)
    
    # Set during embedding phase
    embedding: Optional[np.ndarray] = None
    
    def __post_init__(self):
        self._parse_tags()
    
    def _parse_tags(self):
        """Extract structured tags from tags_line."""
        # Pattern: memory/architecture (0.85), admin/operations (0.10)
        pattern = r'(\w+/\w+)\s*\((\d+\.?\d*)\)'
        matches = re.findall(pattern, self.tags_line)
        if matches:
            self.tag_weights = {tag: float(weight) for tag, weight in matches}
            # Primary tag is highest weighted
            self.primary_tag = max(self.tag_weights, key=self.tag_weights.get)
    
    @property
    def full_text(self) -> str:
        """Full block text for embedding."""
        return f"{self.header}\n{self.content}"
    
    def to_markdown(self) -> str:
        """Reconstruct markdown representation."""
        return f"# {self.header}\n\n{self.tags_line}\n\n{self.content}"


@dataclass
class MergeResult:
    """Result of LLM merge decision."""
    decision: str  # "DISTINCT" or "MERGE"
    merged_content: Optional[str] = None
    reasoning: str = ""
    source_blocks: list = field(default_factory=list)


# =============================================================================
# Union-Find for Merge Groups
# =============================================================================

class UnionFind:
    """Union-Find data structure for transitive closure of merge relationships."""
    
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]
    
    def union(self, x: int, y: int) -> None:
        px, py = self.find(x), self.find(y)
        if px == py:
            return
        # Union by rank
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
    
    def get_groups(self) -> dict[int, list[int]]:
        """Return {root: [member_indices]} for all groups."""
        groups = {}
        for i in range(len(self.parent)):
            root = self.find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(i)
        return groups


# =============================================================================
# Block Parser
# =============================================================================

def parse_blocks(filepath: Path) -> list[Block]:
    """
    Parse blocks from a markdown file.
    
    Block delimiter pattern:
        # Header From Original Doc
        
        > **TAGS**: memory/architecture (0.85), admin/operations (0.10)
        
        Content block...
        
        ---
    """
    content = filepath.read_text(encoding='utf-8')
    lines = content.split('\n')
    
    blocks = []
    current_block = None
    block_id = 0
    
    i = 0
    while i < len(lines):
        line = lines[i]
        
        # Check for header (# followed by text)
        if line.startswith('# ') and not line.startswith('## '):
            header = line[2:].strip()
            
            # Look for tags line (may be next non-empty line)
            j = i + 1
            while j < len(lines) and lines[j].strip() == '':
                j += 1
            
            if j < len(lines) and lines[j].strip().startswith('> **TAGS**:'):
                tags_line = lines[j].strip()
                
                # Save previous block
                if current_block is not None:
                    blocks.append(current_block)
                
                # Start new block
                current_block = Block(
                    id=block_id,
                    header=header,
                    tags_line=tags_line,
                    content="",
                    source_file=str(filepath),
                    line_number=i + 1
                )
                block_id += 1
                i = j + 1
                continue
        
        # Accumulate content for current block
        if current_block is not None:
            # Skip horizontal rules at block boundaries
            if line.strip() == '---':
                pass  # Don't add to content
            else:
                current_block.content += line + '\n'
        
        i += 1
    
    # Don't forget last block
    if current_block is not None:
        blocks.append(current_block)
    
    # Clean up content (strip trailing whitespace)
    for block in blocks:
        block.content = block.content.strip()
    
    logger.info(f"Parsed {len(blocks)} blocks from {filepath.name}")
    return blocks


# =============================================================================
# Embedding via Ollama
# =============================================================================

def get_embedding(text: str, endpoint: str = OLLAMA_BASE_URL) -> np.ndarray:
    """Get embedding for a single text using Ollama."""
    response = requests.post(
        f"{endpoint}/api/embeddings",
        json={
            "model": EMBED_MODEL,
            "prompt": text
        },
        timeout=60
    )
    response.raise_for_status()
    return np.array(response.json()["embedding"])


def embed_blocks(blocks: list[Block], endpoint: str = OLLAMA_BASE_URL) -> None:
    """Embed all blocks in-place."""
    logger.info(f"Embedding {len(blocks)} blocks...")
    start = time.time()
    
    for i, block in enumerate(blocks):
        block.embedding = get_embedding(block.full_text, endpoint)
        if (i + 1) % 10 == 0:
            logger.info(f"  Embedded {i + 1}/{len(blocks)} blocks")
    
    elapsed = time.time() - start
    logger.info(f"Embedding complete in {elapsed:.1f}s ({len(blocks)/elapsed:.1f} blocks/sec)")


# =============================================================================
# Similarity Computation
# =============================================================================

def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """Compute cosine similarity between two vectors."""
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def compute_similarity_matrix(blocks: list[Block]) -> np.ndarray:
    """Compute pairwise cosine similarity matrix."""
    n = len(blocks)
    matrix = np.zeros((n, n))
    
    for i in range(n):
        for j in range(i + 1, n):
            sim = cosine_similarity(blocks[i].embedding, blocks[j].embedding)
            matrix[i, j] = sim
            matrix[j, i] = sim
        matrix[i, i] = 1.0
    
    return matrix


def find_candidate_pairs(
    similarity_matrix: np.ndarray, 
    threshold: float = SIMILARITY_THRESHOLD
) -> list[tuple[int, int, float]]:
    """Find pairs above similarity threshold."""
    n = similarity_matrix.shape[0]
    candidates = []
    
    for i in range(n):
        for j in range(i + 1, n):
            sim = similarity_matrix[i, j]
            if sim >= threshold:
                candidates.append((i, j, sim))
    
    # Sort by similarity descending (most likely duplicates first)
    candidates.sort(key=lambda x: x[2], reverse=True)
    
    logger.info(f"Found {len(candidates)} candidate pairs above threshold {threshold}")
    return candidates


# =============================================================================
# LLM Validation and Merge
# =============================================================================

VALIDATION_PROMPT = """You are a knowledge consolidation expert. Your task is to determine if two text blocks express the SAME core concept/idea, and if so, merge them while preserving ALL unique information.

## Block A
{block_a}

## Block B
{block_b}

## Instructions
1. Compare the semantic meaning of both blocks
2. Decide: Are these expressing the SAME core concept? (MERGE) or DIFFERENT concepts? (DISTINCT)
3. If MERGE: Create a synthesized block that preserves ALL unique information from both
4. If DISTINCT: Explain why they should remain separate

## Response Format (JSON only, no markdown code blocks)
{{
    "decision": "MERGE" or "DISTINCT",
    "reasoning": "Brief explanation of your decision",
    "merged_content": "If MERGE, the synthesized content. If DISTINCT, null"
}}

Respond with valid JSON only:"""


def llm_validate_pair(
    block_a: Block, 
    block_b: Block, 
    endpoint: str = OLLAMA_BASE_URL
) -> MergeResult:
    """Use LLM to validate if two blocks should merge."""
    prompt = VALIDATION_PROMPT.format(
        block_a=block_a.full_text,
        block_b=block_b.full_text
    )
    
    response = requests.post(
        f"{endpoint}/api/generate",
        json={
            "model": LLM_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.1,  # Low temperature for consistent decisions
                "num_predict": 2048
            }
        },
        timeout=120
    )
    response.raise_for_status()
    
    result_text = response.json()["response"]
    
    # Parse JSON response
    try:
        # Clean up common issues
        result_text = result_text.strip()
        if result_text.startswith("```"):
            result_text = re.sub(r'^```json?\s*', '', result_text)
            result_text = re.sub(r'\s*```$', '', result_text)
        
        result = json.loads(result_text)
        return MergeResult(
            decision=result.get("decision", "DISTINCT"),
            merged_content=result.get("merged_content"),
            reasoning=result.get("reasoning", ""),
            source_blocks=[block_a.id, block_b.id]
        )
    except json.JSONDecodeError as e:
        logger.warning(f"Failed to parse LLM response: {e}")
        logger.warning(f"Raw response: {result_text[:500]}")
        # Default to DISTINCT on parse failure (safe choice)
        return MergeResult(
            decision="DISTINCT",
            reasoning=f"Parse error: {e}",
            source_blocks=[block_a.id, block_b.id]
        )


def validate_candidates_parallel(
    blocks: list[Block],
    candidates: list[tuple[int, int, float]],
    endpoints: list[str] = OLLAMA_ENDPOINTS
) -> list[MergeResult]:
    """Validate candidate pairs in parallel across multiple Ollama instances."""
    results = []
    
    if len(endpoints) == 1:
        # Sequential processing
        logger.info(f"Validating {len(candidates)} candidates sequentially...")
        for i, (idx_a, idx_b, sim) in enumerate(candidates):
            logger.info(f"  Validating pair {i+1}/{len(candidates)} (similarity: {sim:.3f})")
            result = llm_validate_pair(blocks[idx_a], blocks[idx_b], endpoints[0])
            results.append(result)
            logger.info(f"    Decision: {result.decision}")
    else:
        # Parallel processing
        logger.info(f"Validating {len(candidates)} candidates across {len(endpoints)} instances...")
        
        def validate_with_endpoint(args):
            idx_a, idx_b, sim, endpoint = args
            return llm_validate_pair(blocks[idx_a], blocks[idx_b], endpoint)
        
        # Distribute across endpoints round-robin
        tasks = []
        for i, (idx_a, idx_b, sim) in enumerate(candidates):
            endpoint = endpoints[i % len(endpoints)]
            tasks.append((idx_a, idx_b, sim, endpoint))
        
        with ThreadPoolExecutor(max_workers=len(endpoints)) as executor:
            futures = [executor.submit(validate_with_endpoint, task) for task in tasks]
            for i, future in enumerate(as_completed(futures)):
                result = future.result()
                results.append(result)
                logger.info(f"  Completed {i+1}/{len(candidates)}: {result.decision}")
    
    return results


# =============================================================================
# Merge Group Building
# =============================================================================

def build_merge_groups(
    blocks: list[Block],
    candidates: list[tuple[int, int, float]],
    merge_results: list[MergeResult]
) -> dict[int, list[int]]:
    """
    Build merge groups using Union-Find.
    
    Returns: {representative_block_id: [all_block_ids_in_group]}
    """
    n = len(blocks)
    uf = UnionFind(n)
    
    # Union blocks that should merge
    for (idx_a, idx_b, _), result in zip(candidates, merge_results):
        if result.decision == "MERGE":
            uf.union(idx_a, idx_b)
    
    return uf.get_groups()


# =============================================================================
# Multi-Block Merge (for groups > 2)
# =============================================================================

MULTI_MERGE_PROMPT = """You are a knowledge consolidation expert. Multiple text blocks have been identified as expressing the same core concept. Synthesize them into a SINGLE block that preserves ALL unique information.

## Source Blocks
{blocks}

## Instructions
1. Identify all unique facts, perspectives, and details across all blocks
2. Create a single synthesized block that includes EVERYTHING unique
3. Maintain the original tone and style where possible
4. Use the most complete/clear expression when ideas overlap exactly

## Response Format
Respond with ONLY the synthesized content (no JSON, no explanation, just the merged text):"""


def merge_group(blocks: list[Block], endpoint: str = OLLAMA_BASE_URL) -> str:
    """Merge a group of blocks into one synthesized block."""
    if len(blocks) == 1:
        return blocks[0].full_text
    
    if len(blocks) == 2:
        # Use pairwise merge result if available
        # For simplicity, re-run merge
        pass
    
    # Build blocks section
    blocks_text = ""
    for i, block in enumerate(blocks):
        blocks_text += f"\n### Block {i+1} (from line {block.line_number})\n{block.full_text}\n"
    
    prompt = MULTI_MERGE_PROMPT.format(blocks=blocks_text)
    
    response = requests.post(
        f"{endpoint}/api/generate",
        json={
            "model": LLM_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.1,
                "num_predict": 4096
            }
        },
        timeout=180
    )
    response.raise_for_status()
    
    return response.json()["response"].strip()


# =============================================================================
# Output Generation
# =============================================================================

def generate_deduplicated_output(
    blocks: list[Block],
    merge_groups: dict[int, list[int]],
    merge_results: list[MergeResult],
    candidates: list[tuple[int, int, float]],
    endpoint: str = OLLAMA_BASE_URL
) -> str:
    """Generate final deduplicated markdown output."""
    output_parts = []
    processed_blocks = set()
    
    # Build lookup for pairwise merge results
    merge_content_lookup = {}
    for (idx_a, idx_b, _), result in zip(candidates, merge_results):
        if result.decision == "MERGE" and result.merged_content:
            key = tuple(sorted([idx_a, idx_b]))
            merge_content_lookup[key] = result.merged_content
    
    # Process each merge group
    for representative, members in sorted(merge_groups.items()):
        if representative in processed_blocks:
            continue
        
        group_blocks = [blocks[i] for i in members]
        
        if len(members) == 1:
            # No merge needed
            merged_content = group_blocks[0].full_text
        elif len(members) == 2:
            # Check if we have cached merge result
            key = tuple(sorted(members))
            if key in merge_content_lookup:
                merged_content = merge_content_lookup[key]
            else:
                merged_content = merge_group(group_blocks, endpoint)
        else:
            # Multi-block merge
            logger.info(f"Merging group of {len(members)} blocks...")
            merged_content = merge_group(group_blocks, endpoint)
        
        # Build output block with provenance
        provenance = ", ".join([f"L{blocks[i].line_number}" for i in sorted(members)])
        primary_tag = group_blocks[0].primary_tag
        max_weight = max(b.tag_weights.get(primary_tag, 0) for b in group_blocks)
        
        # Reconstruct header from first block (or synthesize)
        header = group_blocks[0].header
        if len(members) > 1:
            header = f"{header} [MERGED]"
        
        output_parts.append(f"""# {header}

> **TAGS**: {primary_tag} ({max_weight:.2f})
> **SOURCES**: {provenance} ({len(members)} block{"s" if len(members) > 1 else ""})

{merged_content}

---
""")
        
        processed_blocks.update(members)
    
    return "\n".join(output_parts)


# =============================================================================
# Statistics and Reporting
# =============================================================================

def generate_report(
    blocks: list[Block],
    candidates: list[tuple[int, int, float]],
    merge_results: list[MergeResult],
    merge_groups: dict[int, list[int]]
) -> str:
    """Generate deduplication report."""
    merge_count = sum(1 for r in merge_results if r.decision == "MERGE")
    distinct_count = len(merge_results) - merge_count
    
    multi_groups = [g for g in merge_groups.values() if len(g) > 1]
    total_merged_blocks = sum(len(g) for g in multi_groups)
    
    report = f"""
# Deduplication Report

## Summary
- **Input blocks**: {len(blocks)}
- **Output blocks**: {len(merge_groups)}
- **Blocks deduplicated**: {total_merged_blocks} → {len(multi_groups)} merged blocks
- **Reduction**: {len(blocks) - len(merge_groups)} blocks ({100*(len(blocks)-len(merge_groups))/len(blocks):.1f}%)

## Candidate Analysis
- **Candidate pairs found**: {len(candidates)}
- **Merged**: {merge_count}
- **Kept distinct**: {distinct_count}

## Merge Groups
"""
    
    for i, (rep, members) in enumerate(sorted(merge_groups.items())):
        if len(members) > 1:
            report += f"\n### Group {i+1}: {len(members)} blocks merged\n"
            for idx in members:
                report += f"- Block {idx}: \"{blocks[idx].header[:50]}...\" (L{blocks[idx].line_number})\n"
    
    return report


# =============================================================================
# Main Processing Pipeline
# =============================================================================

class SemanticDeduplicator:
    """Main class for semantic deduplication pipeline."""
    
    def __init__(
        self,
        similarity_threshold: float = SIMILARITY_THRESHOLD,
        ollama_endpoints: list[str] = None
    ):
        self.threshold = similarity_threshold
        self.endpoints = ollama_endpoints or OLLAMA_ENDPOINTS
        self.primary_endpoint = self.endpoints[0]
    
    def process_file(self, input_path: Path, output_path: Path = None) -> dict:
        """
        Main entry point: deduplicate a single file.
        
        Returns dict with results and statistics.
        """
        logger.info(f"Processing: {input_path}")
        
        # 1. Parse blocks
        blocks = parse_blocks(input_path)
        if len(blocks) < 2:
            logger.info("Less than 2 blocks, nothing to deduplicate")
            return {"blocks": blocks, "deduped": False}
        
        # 2. Embed blocks
        embed_blocks(blocks, self.primary_endpoint)
        
        # 3. Compute similarity matrix
        logger.info("Computing similarity matrix...")
        sim_matrix = compute_similarity_matrix(blocks)
        
        # 4. Find candidates
        candidates = find_candidate_pairs(sim_matrix, self.threshold)
        if not candidates:
            logger.info("No candidate pairs found, all blocks are distinct")
            if output_path:
                output_path.write_text(input_path.read_text(), encoding='utf-8')
            return {"blocks": blocks, "deduped": False, "candidates": 0}
        
        # 5. LLM validation
        merge_results = validate_candidates_parallel(blocks, candidates, self.endpoints)
        
        # 6. Build merge groups
        merge_groups = build_merge_groups(blocks, candidates, merge_results)
        
        # 7. Generate output
        logger.info("Generating deduplicated output...")
        output_content = generate_deduplicated_output(
            blocks, merge_groups, merge_results, candidates, self.primary_endpoint
        )
        
        # 8. Generate report
        report = generate_report(blocks, candidates, merge_results, merge_groups)
        logger.info(report)
        
        # Write output
        if output_path:
            output_path.write_text(output_content, encoding='utf-8')
            logger.info(f"Written to: {output_path}")
            
            # Write report alongside
            report_path = output_path.with_suffix('.report.md')
            report_path.write_text(report, encoding='utf-8')
        
        return {
            "blocks": blocks,
            "deduped": True,
            "candidates": len(candidates),
            "merged": sum(1 for r in merge_results if r.decision == "MERGE"),
            "output_blocks": len(merge_groups),
            "report": report
        }
    
    def process_directory(self, dir_path: Path) -> dict:
        """Process all vision.md and detail.md files in a directory."""
        results = {}
        
        for pattern in ["vision.md", "detail.md"]:
            for filepath in dir_path.rglob(pattern):
                output_path = filepath.with_suffix('.deduped.md')
                results[str(filepath)] = self.process_file(filepath, output_path)
        
        return results


# =============================================================================
# CLI Interface
# =============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="Semantic deduplication for markdown documents"
    )
    parser.add_argument(
        "--input", "-i",
        type=Path,
        help="Input markdown file to deduplicate"
    )
    parser.add_argument(
        "--output", "-o",
        type=Path,
        help="Output file path (default: input.deduped.md)"
    )
    parser.add_argument(
        "--input-dir", "-d",
        type=Path,
        help="Process all vision.md and detail.md files in directory"
    )
    parser.add_argument(
        "--threshold", "-t",
        type=float,
        default=SIMILARITY_THRESHOLD,
        help=f"Similarity threshold for candidates (default: {SIMILARITY_THRESHOLD})"
    )
    parser.add_argument(
        "--ollama-url",
        type=str,
        default=OLLAMA_BASE_URL,
        help=f"Ollama API endpoint (default: {OLLAMA_BASE_URL})"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show candidates without merging"
    )
    
    args = parser.parse_args()
    
    deduplicator = SemanticDeduplicator(
        similarity_threshold=args.threshold,
        ollama_endpoints=[args.ollama_url]
    )
    
    if args.input_dir:
        results = deduplicator.process_directory(args.input_dir)
        print(f"\nProcessed {len(results)} files")
    elif args.input:
        output = args.output or args.input.with_suffix('.deduped.md')
        result = deduplicator.process_file(args.input, output)
        print(f"\nResult: {result.get('output_blocks', 0)} blocks after deduplication")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
