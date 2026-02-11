#!/usr/bin/env python3
"""
Test suite for semantic deduplication.

Tests parsing, similarity detection, and mock LLM responses.
Run without Ollama to validate logic, or with Ollama for integration tests.

Copyright © 2025 HaiberDyn. All rights reserved.
"""

import pytest
import numpy as np
from pathlib import Path
from unittest.mock import patch, MagicMock
import tempfile
import json

from semantic_dedup import (
    Block,
    UnionFind,
    parse_blocks,
    cosine_similarity,
    compute_similarity_matrix,
    find_candidate_pairs,
    SemanticDeduplicator,
    MergeResult,
)


# =============================================================================
# Test Data
# =============================================================================

SAMPLE_MARKDOWN = """# Memory Architecture Overview

> **TAGS**: memory/architecture (0.85), system/design (0.10)

The memory subsystem provides persistent storage for AI context.
It uses a hierarchical approach with hot/warm/cold tiers.

---

# Core Memory Design Principles

> **TAGS**: memory/architecture (0.82), philosophy/design (0.08)

Memory architecture follows a tiered approach for persistence.
Hot tier for active context, warm for recent, cold for archival.
This is the same concept as the hierarchical storage mentioned elsewhere.

---

# Admin Operations for Memory

> **TAGS**: admin/operations (0.90), memory/management (0.05)

Administrators can manage memory tiers through the admin console.
Operations include: migrate, archive, restore, purge.

---

# Memory Persistence Layer

> **TAGS**: memory/architecture (0.78), storage/backend (0.12)

The persistence layer handles actual storage of memory data.
Supports multiple backends: SQLite, PostgreSQL, custom binary format.
"""


# =============================================================================
# Unit Tests: Parsing
# =============================================================================

class TestBlockParsing:
    
    def test_parse_basic_blocks(self):
        """Test parsing blocks from sample markdown."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            f.write(SAMPLE_MARKDOWN)
            f.flush()
            
            blocks = parse_blocks(Path(f.name))
            
            assert len(blocks) == 4
            assert blocks[0].header == "Memory Architecture Overview"
            assert blocks[0].primary_tag == "memory/architecture"
            assert blocks[0].tag_weights["memory/architecture"] == 0.85
    
    def test_parse_content_extraction(self):
        """Test that content is correctly extracted."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            f.write(SAMPLE_MARKDOWN)
            f.flush()
            
            blocks = parse_blocks(Path(f.name))
            
            # First block content should mention "hierarchical"
            assert "hierarchical" in blocks[0].content
            # Should not include the horizontal rule
            assert "---" not in blocks[0].content
    
    def test_parse_empty_file(self):
        """Test parsing empty file."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            f.write("")
            f.flush()
            
            blocks = parse_blocks(Path(f.name))
            assert len(blocks) == 0


# =============================================================================
# Unit Tests: Union-Find
# =============================================================================

class TestUnionFind:
    
    def test_basic_union(self):
        """Test basic union operations."""
        uf = UnionFind(5)
        uf.union(0, 1)
        uf.union(2, 3)
        
        assert uf.find(0) == uf.find(1)
        assert uf.find(2) == uf.find(3)
        assert uf.find(0) != uf.find(2)
    
    def test_transitive_union(self):
        """Test transitive closure."""
        uf = UnionFind(4)
        uf.union(0, 1)
        uf.union(1, 2)
        
        # 0, 1, 2 should all be in same group
        assert uf.find(0) == uf.find(2)
    
    def test_get_groups(self):
        """Test group extraction."""
        uf = UnionFind(5)
        uf.union(0, 1)
        uf.union(2, 3)
        # 4 stays alone
        
        groups = uf.get_groups()
        
        # Should have 3 groups
        assert len(groups) == 3
        
        # Find the merged groups
        group_sizes = sorted([len(g) for g in groups.values()])
        assert group_sizes == [1, 2, 2]


# =============================================================================
# Unit Tests: Similarity
# =============================================================================

class TestSimilarity:
    
    def test_cosine_identical(self):
        """Identical vectors should have similarity 1.0."""
        v = np.array([1.0, 2.0, 3.0])
        assert abs(cosine_similarity(v, v) - 1.0) < 0.001
    
    def test_cosine_orthogonal(self):
        """Orthogonal vectors should have similarity 0.0."""
        v1 = np.array([1.0, 0.0, 0.0])
        v2 = np.array([0.0, 1.0, 0.0])
        assert abs(cosine_similarity(v1, v2)) < 0.001
    
    def test_cosine_opposite(self):
        """Opposite vectors should have similarity -1.0."""
        v1 = np.array([1.0, 0.0, 0.0])
        v2 = np.array([-1.0, 0.0, 0.0])
        assert abs(cosine_similarity(v1, v2) - (-1.0)) < 0.001


class TestCandidatePairs:
    
    def test_find_candidates(self):
        """Test finding candidate pairs above threshold."""
        # Create mock similarity matrix
        matrix = np.array([
            [1.0, 0.9, 0.3],
            [0.9, 1.0, 0.4],
            [0.3, 0.4, 1.0]
        ])
        
        candidates = find_candidate_pairs(matrix, threshold=0.72)
        
        # Only pair (0,1) should be above 0.72
        assert len(candidates) == 1
        assert candidates[0][0] == 0
        assert candidates[0][1] == 1
        assert candidates[0][2] == 0.9


# =============================================================================
# Integration Tests (require Ollama)
# =============================================================================

@pytest.mark.integration
class TestOllamaIntegration:
    """Integration tests that require Ollama to be running."""
    
    @pytest.fixture
    def sample_file(self):
        """Create a temporary sample file."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            f.write(SAMPLE_MARKDOWN)
            f.flush()
            yield Path(f.name)
    
    def test_embedding_generation(self, sample_file):
        """Test that embeddings can be generated."""
        from semantic_dedup import embed_blocks
        
        blocks = parse_blocks(sample_file)
        embed_blocks(blocks[:2])  # Just embed first 2 to keep fast
        
        assert blocks[0].embedding is not None
        assert len(blocks[0].embedding) > 0
    
    def test_full_pipeline(self, sample_file):
        """Test full deduplication pipeline."""
        dedup = SemanticDeduplicator(similarity_threshold=0.72)
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as out:
            output_path = Path(out.name)
        
        result = dedup.process_file(sample_file, output_path)
        
        # Should have processed
        assert result["deduped"] or result.get("candidates", 0) == 0
        
        # Output should exist
        assert output_path.exists()


# =============================================================================
# Mock Tests (no Ollama required)
# =============================================================================

class TestWithMocks:
    """Tests using mocked Ollama responses."""
    
    def test_block_data_class(self):
        """Test Block dataclass functionality."""
        block = Block(
            id=0,
            header="Test Header",
            tags_line="> **TAGS**: memory/architecture (0.85), admin/ops (0.10)",
            content="Test content here",
            source_file="test.md",
            line_number=1
        )
        
        assert block.primary_tag == "memory/architecture"
        assert block.tag_weights["memory/architecture"] == 0.85
        assert block.tag_weights["admin/ops"] == 0.10
    
    def test_block_full_text(self):
        """Test full_text property."""
        block = Block(
            id=0,
            header="Test Header",
            tags_line="> **TAGS**: memory/architecture (0.85)",
            content="Test content",
            source_file="test.md",
            line_number=1
        )
        
        assert "Test Header" in block.full_text
        assert "Test content" in block.full_text
    
    def test_block_to_markdown(self):
        """Test markdown reconstruction."""
        block = Block(
            id=0,
            header="Test Header",
            tags_line="> **TAGS**: memory/architecture (0.85)",
            content="Test content",
            source_file="test.md",
            line_number=1
        )
        
        md = block.to_markdown()
        assert md.startswith("# Test Header")
        assert "> **TAGS**:" in md


# =============================================================================
# Run Tests
# =============================================================================

if __name__ == "__main__":
    # Run without integration tests by default
    pytest.main([__file__, "-v", "-m", "not integration"])
