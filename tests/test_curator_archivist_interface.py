"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

Test suite for Curator and Archivist interfaces.
Pre-step: Verify that Curator and Archivist implement the expected
interfaces and can be instantiated.
"""

import sys
from pathlib import Path
import pytest
from unittest.mock import Mock, patch
import tempfile

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from curator import Curator
from archivist import Archivist
from config import OllamaConfig


def test_curator_interface():
    """
    DECISION: Curator should have clear interface for initializing with
    an output directory and writing blocks.
    
    This test verifies the interface is present and functional.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        output_dir = Path(tmpdir) / "curator_output"
        
        # Should be instantiable with output_dir
        curator = Curator(output_dir=output_dir)
        assert curator is not None
        assert curator.output_dir == output_dir
        
        # Should have write_block method
        assert hasattr(curator, 'write_block')
        assert callable(curator.write_block)


def test_archivist_interface():
    """
    DECISION: Archivist should have clear interface for initializing with
    input/output directories and deduplicating blocks.
    
    This test verifies the interface is present and functional.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        input_dir = Path(tmpdir) / "curator_output"
        output_dir = Path(tmpdir) / "archive"
        
        input_dir.mkdir(parents=True, exist_ok=True)
        
        # Should be instantiable with input_dir and output_dir
        archivist = Archivist(input_dir=input_dir, output_dir=output_dir)
        assert archivist is not None
        assert archivist.input_dir == input_dir
        assert archivist.output_dir == output_dir
        
        # Should have run method
        assert hasattr(archivist, 'run')
        assert callable(archivist.run)


def test_curator_with_custom_throttle():
    """
    Verify that Curator and Archivist can accept custom throttle config.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        from config import ThrottleConfig
        
        output_dir = Path(tmpdir) / "curator_output"
        throttle = ThrottleConfig(api_call_delay=0.05)
        
        curator = Curator(output_dir=output_dir, throttle=throttle)
        assert curator.throttle.api_call_delay == 0.05


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
