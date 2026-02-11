"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

Test suite for Block serialization round-trip.
Pre-step: Verify that Block can be serialized and deserialized
without data loss.
"""

import json
import sys
from pathlib import Path
import pytest
from datetime import datetime

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from models import Block


def test_block_serialization_round_trip():
    """
    DECISION: Block should support JSON serialization and deserialization
    without data loss.
    
    This test verifies that:
    1. Block can be serialized to JSON
    2. Block can be deserialized from JSON
    3. The deserialized Block is identical to the original
    4. All field types (str, int, float, datetime, list) round-trip correctly
    """
    # Create a Block with all field types
    original_block = Block(
        block_id="block-001",
        source_file="/path/to/source.md",
        start_line=10,
        end_line=25,
        header="Test Header",
        content="This is test content.",
        size=21,
        file_modified="2025-01-15T10:30:00",
        subsystem="documentation",
        category="tutorial",
        doc_type="vision",
        classification_confidence=0.95,
        tags=[
            {"tag": "test", "weight": 0.8},
            {"tag": "documentation", "weight": 0.9}
        ]
    )
    
    # Serialize to JSON
    json_str = json.dumps(original_block.to_dict())
    
    # Deserialize from JSON
    json_dict = json.loads(json_str)
    deserialized_block = Block.from_dict(json_dict)
    
    # Verify all fields match
    assert deserialized_block.block_id == original_block.block_id
    assert deserialized_block.source_file == original_block.source_file
    assert deserialized_block.start_line == original_block.start_line
    assert deserialized_block.end_line == original_block.end_line
    assert deserialized_block.header == original_block.header
    assert deserialized_block.content == original_block.content
    assert deserialized_block.size == original_block.size
    assert deserialized_block.file_modified == original_block.file_modified
    assert deserialized_block.subsystem == original_block.subsystem
    assert deserialized_block.category == original_block.category
    assert deserialized_block.doc_type == original_block.doc_type
    assert deserialized_block.classification_confidence == original_block.classification_confidence
    assert deserialized_block.tags == original_block.tags


def test_block_serialization_with_special_characters():
    """
    Verify that Block serialization handles special characters correctly.
    """
    block = Block(
        block_id="block-special",
        source_file="/path/to/特殊文字.md",
        start_line=1,
        end_line=5,
        header="Title with 'quotes' and \"double quotes\"",
        content="Content with\nnewlines\nand\ttabs"
    )
    
    json_str = json.dumps(block.to_dict())
    json_dict = json.loads(json_str)
    deserialized = Block.from_dict(json_dict)
    
    assert deserialized.content == block.content
    assert deserialized.header == block.header
    assert deserialized.source_file == block.source_file


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
