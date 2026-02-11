"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

Test suite for OllamaConfig environment variable propagation.
Pre-step: Verify that Ollama configuration env vars are correctly
propagated through CLI arguments.
"""

import os
import sys
from pathlib import Path
import pytest
from unittest.mock import patch, MagicMock

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from config import OllamaConfig


def test_ollama_config_env_var_propagation():
    """
    DECISION: OllamaConfig should accept ollama_host and embed_host
    as constructor parameters, and fall back to environment variables.
    
    This test verifies that:
    1. Explicit parameters override env vars
    2. Env vars are used when parameters are not provided
    3. Default values are used when neither are provided
    """
    # Test 1: Explicit parameters override env vars
    with patch.dict(os.environ, {
        'OLLAMA_HOST': 'http://env-host:11434',
        'OLLAMA_EMBED_HOST': 'http://env-embed:11437'
    }):
        config = OllamaConfig(
            ollama_host='http://param-host:11434',
            embed_host='http://param-embed:11437'
        )
        assert config.llm_host == 'http://param-host:11434'
        assert config.embed_host == 'http://param-embed:11437'
    
    # Test 2: Env vars are used when parameters are not provided
    with patch.dict(os.environ, {
        'OLLAMA_HOST': 'http://env-host:11434',
        'OLLAMA_EMBED_HOST': 'http://env-embed:11437'
    }):
        config = OllamaConfig()
        assert config.llm_host == 'http://env-host:11434'
        assert config.embed_host == 'http://env-embed:11437'
    
    # Test 3: Default values when neither parameters nor env vars provided
    with patch.dict(os.environ, {}, clear=True):
        config = OllamaConfig()
        assert config.llm_host == 'http://localhost:11434'
        assert config.embed_host == ''  # Empty means fallback to llm_host


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
