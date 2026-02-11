"""
Test directory exclusion functionality.

Tests that Compass properly excludes configured directories from file discovery.
"""

import json
import os
import tempfile
from pathlib import Path

import pytest

# Set WORK_PATH BEFORE importing app to ensure config validation works
os.environ['WORK_PATH'] = '/home/ddavids/.dib_work'

from src.config import CompassConfig, PipelineConfig


class TestExcludeDirs:
    """Test that exclude_dirs configuration is properly applied."""

    def test_compass_config_default_exclude_dirs(self):
        """Test that CompassConfig has sensible default exclude_dirs."""
        config = CompassConfig()
        
        # Should have some default excluded directories
        assert len(config.exclude_dirs) > 0
        assert ".git" in config.exclude_dirs
        assert "__pycache__" in config.exclude_dirs

    def test_pipeline_config_loads_exclude_dirs_from_env(self):
        """Test that PipelineConfig reads DIB_EXCLUDE_DIRS from environment."""
        exclude_list = [".git", ".git-history", ".vscode", "node_modules"]
        
        # Set environment variable with JSON-encoded exclude dirs
        os.environ["DIB_EXCLUDE_DIRS"] = json.dumps(exclude_list)
        
        try:
            config = PipelineConfig.from_env()
            
            # Verify that exclude_dirs was populated from environment
            assert config.compass.exclude_dirs == exclude_list
            
            # Verify each dir is in the list
            for excluded_dir in exclude_list:
                assert excluded_dir in config.compass.exclude_dirs
        finally:
            # Clean up
            if "DIB_EXCLUDE_DIRS" in os.environ:
                del os.environ["DIB_EXCLUDE_DIRS"]

    def test_pipeline_config_fallback_to_defaults_on_invalid_json(self):
        """Test that invalid DIB_EXCLUDE_DIRS JSON falls back to defaults."""
        # Set invalid JSON
        os.environ["DIB_EXCLUDE_DIRS"] = "not-valid-json{{"
        
        try:
            config = PipelineConfig.from_env()
            
            # Should have defaults (not the invalid value)
            assert ".git" in config.compass.exclude_dirs
            # Should NOT have "not-valid-json" as a dir
            assert "not-valid-json{{" not in config.compass.exclude_dirs
        finally:
            # Clean up
            if "DIB_EXCLUDE_DIRS" in os.environ:
                del os.environ["DIB_EXCLUDE_DIRS"]


    def test_compass_excludes_directories_during_walk(self):
        """Test that Compass actually skips excluded directories during file discovery."""
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            
            # Create directory structure with some excluded dirs
            (root / "normal_dir").mkdir()
            (root / "normal_dir" / "file.md").write_text("# Normal File")
            
            (root / ".git").mkdir()
            (root / ".git" / "config").write_text("git config")
            
            (root / ".git-history").mkdir()
            (root / ".git-history" / "README.md").write_text("# History")
            
            (root / "__pycache__").mkdir()
            (root / "__pycache__" / "cache.pyc").write_text("compiled")
            
            # Configure Compass with standard exclusions
            config = CompassConfig()
            config.root_dir = root
            config.exclude_dirs = [".git", ".git-history", "__pycache__"]
            
            from src.compass import Compass
            compass = Compass(config, None)
            
            # Discover files
            manifest = compass.discover()
            
            # Verify excluded directories are not in manifest
            file_paths = {str(file.path) for file in manifest.files}
            
            # Should have normal file
            assert any("normal_dir" in path and "file.md" in path for path in file_paths)
            
            # Should NOT have files from excluded directories
            assert not any(".git" in path for path in file_paths), \
                f"Found .git files in manifest: {[p for p in file_paths if '.git' in p]}"
            assert not any(".git-history" in path for path in file_paths), \
                f"Found .git-history files in manifest: {[p for p in file_paths if '.git-history' in p]}"
            assert not any("__pycache__" in path for path in file_paths), \
                f"Found __pycache__ files in manifest: {[p for p in file_paths if '__pycache__' in p]}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
