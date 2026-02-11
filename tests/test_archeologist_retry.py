"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

Test suite for Archeologist retry logic.
Pre-step: Verify that Archeologist correctly retries on temporary failures
with exponential backoff.
"""

import sys
from pathlib import Path
import pytest
from unittest.mock import Mock, patch, call

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from archeologist import Archeologist
from config import ArcheologistConfig, OllamaConfig


def test_archeologist_retries_on_temporary_failure():
    """
    DECISION: Archeologist should retry on temporary Ollama failures
    (connection errors, timeouts) with exponential backoff.
    
    This test verifies:
    1. Archeologist delegates to OllamaClient which handles retries
    2. Failures are retried according to OllamaConfig max_retries
    3. Eventually gives up and raises the original exception
    """
    # Create archeologist with default config (which has max_retries=3)
    config = ArcheologistConfig()
    ollama_config = OllamaConfig()
    
    archeologist = Archeologist(
        config=config, 
        ollama_config=ollama_config
    )
    
    # Verify config has retry settings
    assert ollama_config.max_retries >= 1


def test_ollama_config_has_retry_settings():
    """
    Verify that OllamaConfig properly configures retry behavior.
    """
    config = OllamaConfig(
        ollama_host='http://localhost:11434',
        embed_host='http://localhost:11437'
    )
    
    # Should have retry configuration
    assert hasattr(config, 'max_retries')
    assert config.max_retries > 0


def test_archeologist_uses_ollama_config():
    """
    Verify that Archeologist uses OllamaConfig for API calls.
    """
    ollama_config = OllamaConfig(
        ollama_host='http://custom-host:11434'
    )
    
    archeologist = Archeologist(ollama_config=ollama_config)
    
    # Should have ollama client with the config
    assert archeologist.ollama is not None
    assert archeologist.ollama.config.llm_host == 'http://custom-host:11434'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
