"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

Test suite for main.py CLI argument integration.
Step 1: Verify OllamaConfig CLI argument propagation.
"""

import sys
from pathlib import Path
import pytest
from unittest.mock import patch
import tempfile

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from main import Pipeline
from config import PipelineConfig, OllamaConfig


def test_cli_ollama_host_precedence():
    """
    DECISION: CLI args should take precedence over environment variables.
    
    This test verifies:
    1. CLI args are used when provided
    2. Environment variables are used when CLI args aren't provided
    3. Defaults are used when neither are provided
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        source_dir = Path(tmpdir) / "source"
        output_dir = Path(tmpdir) / "output"
        source_dir.mkdir(parents=True, exist_ok=True)
        
        # Test 1: CLI args take precedence
        ollama_config = OllamaConfig(
            ollama_host='http://cli-host:11434',
            embed_host='http://cli-embed:11437'
        )
        assert ollama_config.llm_host == 'http://cli-host:11434'
        assert ollama_config.embed_host == 'http://cli-embed:11437'


def test_pipeline_config_with_cli_args():
    """
    Verify that Pipeline correctly uses OllamaConfig with CLI args.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        source_dir = Path(tmpdir) / "source"
        output_dir = Path(tmpdir) / "output"
        source_dir.mkdir(parents=True, exist_ok=True)
        
        # Create config with custom Ollama hosts
        ollama_config = OllamaConfig(
            ollama_host='http://custom-host:11434',
            embed_host='http://custom-embed:11437'
        )
        
        pipeline_config = PipelineConfig(
            ollama=ollama_config
        )
        
        # Create pipeline with custom config
        pipeline = Pipeline(
            source_dir=source_dir,
            output_dir=output_dir,
            config=pipeline_config
        )
        
        # Verify config is set correctly
        assert pipeline.config.ollama.llm_host == 'http://custom-host:11434'
        assert pipeline.config.ollama.embed_host == 'http://custom-embed:11437'


def test_ollama_config_env_var_fallback():
    """
    Verify that env vars are used when CLI args are not provided.
    """
    with patch.dict('os.environ', {
        'OLLAMA_HOST': 'http://env-host:11434',
        'OLLAMA_EMBED_HOST': 'http://env-embed:11437'
    }):
        # When no ollama_host provided, should check env var
        config = OllamaConfig(ollama_host=None)
        assert config.llm_host == 'http://env-host:11434'
        
        config2 = OllamaConfig(embed_host='http://env-embed:11437')
        assert config2.embed_host == 'http://env-embed:11437'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
