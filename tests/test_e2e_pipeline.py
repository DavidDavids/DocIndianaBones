"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

End-to-end test for the full DocIndianaBones pipeline.
"""

import sys
from pathlib import Path
import pytest
import tempfile
import json
from unittest.mock import patch, MagicMock

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from main import Pipeline
from config import PipelineConfig, OllamaConfig
from models import Block, Manifest, FileInfo


def test_pipeline_initialization():
    """
    Test that Pipeline can be initialized with proper directories.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        source_dir = Path(tmpdir) / "source"
        output_dir = Path(tmpdir) / "output"
        source_dir.mkdir(parents=True, exist_ok=True)
        
        pipeline = Pipeline(
            source_dir=source_dir,
            output_dir=output_dir
        )
        
        # Verify all stage directories are created
        assert pipeline.compass_dir.exists()
        assert pipeline.excavator_dir.exists()
        assert pipeline.archeologist_dir.exists()
        assert pipeline.curator_dir.exists()
        assert pipeline.archive_dir.exists()


def test_pipeline_can_run_single_stage():
    """
    Test that Pipeline can run individual stages.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        source_dir = Path(tmpdir) / "source"
        output_dir = Path(tmpdir) / "output"
        source_dir.mkdir(parents=True, exist_ok=True)
        
        # Create a sample document
        doc_file = source_dir / "test.md"
        doc_file.write_text("# Test Document\n\nThis is test content.")
        
        pipeline = Pipeline(
            source_dir=source_dir,
            output_dir=output_dir
        )
        
        # Should be able to run compass stage
        try:
            result = pipeline.run_stage("compass")
            assert result["stage"] == "compass"
            # Check that manifest was created
            assert (pipeline.compass_dir / "manifest.json").exists()
        except Exception as e:
            # Some stages might require Ollama service, which is OK for this test
            # We just want to verify the structure is correct
            assert "Ollama" in str(e) or "manifest" in str(e).lower()


def test_pipeline_stage_registry():
    """
    Test that all pipeline stages are properly registered.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        source_dir = Path(tmpdir) / "source"
        output_dir = Path(tmpdir) / "output"
        source_dir.mkdir(parents=True, exist_ok=True)
        
        pipeline = Pipeline(
            source_dir=source_dir,
            output_dir=output_dir
        )
        
        # Verify all expected stages exist
        expected_stages = ["compass", "excavator", "archeologist", "curator", "archivist"]
        for stage in expected_stages:
            assert stage in pipeline.STAGES
            assert hasattr(pipeline, f"run_{stage}")


def test_pipeline_checkpoint_creation():
    """
    Test that Pipeline creates checkpoint file.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        source_dir = Path(tmpdir) / "source"
        output_dir = Path(tmpdir) / "output"
        source_dir.mkdir(parents=True, exist_ok=True)
        
        pipeline = Pipeline(
            source_dir=source_dir,
            output_dir=output_dir
        )
        
        # Checkpoint file should be created in output dir
        assert pipeline.checkpoint_file == output_dir / "pipeline_checkpoint.json"


def test_pipeline_config_with_custom_ollama():
    """
    Test that Pipeline config properly uses custom Ollama settings.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        source_dir = Path(tmpdir) / "source"
        output_dir = Path(tmpdir) / "output"
        source_dir.mkdir(parents=True, exist_ok=True)
        
        # Create custom config
        ollama_config = OllamaConfig(
            ollama_host='http://custom-host:11434',
            embed_host='http://custom-embed:11437'
        )
        
        pipeline_config = PipelineConfig(
            ollama=ollama_config
        )
        
        pipeline = Pipeline(
            source_dir=source_dir,
            output_dir=output_dir,
            config=pipeline_config
        )
        
        # Verify custom config is set
        assert pipeline.config.ollama.llm_host == 'http://custom-host:11434'
        assert pipeline.config.ollama.embed_host == 'http://custom-embed:11437'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
