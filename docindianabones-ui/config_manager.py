# DocIndianaBones Configuration Manager
# ======================================
# Handles WORK_PATH validation, config loading/saving, and first-launch detection.
#
# Copyright © 2025 HaiberDyn. All rights reserved.

import os
import shutil
from pathlib import Path
from typing import Tuple, Optional, Dict, Any

import yaml

# Placeholder paths that indicate user hasn't configured compose.yml
PLACEHOLDER_PATHS = [
    "/your/path/here",
    "/your-path-here", 
    "/path/to/your/output",
    "",
]

# Default config template location (baked into image)
DEFAULT_CONFIG_PATH = Path(__file__).parent.parent / "src" / "data" / "default_config.yaml"


class ConfigError(Exception):
    """Raised when configuration is invalid or missing."""
    pass


class ConfigManager:
    """Manages DocIndianaBones configuration with WORK_PATH validation."""
    
    def __init__(self):
        self._config: Optional[Dict[str, Any]] = None
        self._work_path: Optional[Path] = None
        self._is_valid: bool = False
        self._error_message: str = ""
    
    @property
    def work_path(self) -> Optional[Path]:
        """Get the validated work path."""
        return self._work_path
    
    @property
    def config_file(self) -> Optional[Path]:
        """Get the path to config.yaml in the work directory."""
        if self._work_path:
            return self._work_path / "config.yaml"
        return None
    
    @property
    def is_valid(self) -> bool:
        """Check if configuration is valid and ready."""
        return self._is_valid
    
    @property
    def error_message(self) -> str:
        """Get the error message if validation failed."""
        return self._error_message
    
    @property
    def is_first_launch(self) -> bool:
        """Check if this is first launch (no config.yaml exists)."""
        if not self._is_valid:
            return False
        return not self.config_file.exists()
    
    @property
    def config(self) -> Dict[str, Any]:
        """Get the loaded configuration.
        
        Always reloads from disk to pick up changes without container restart.
        """
        self._config = self.load_config()
        return self._config
    
    def validate_work_path(self) -> Tuple[bool, str]:
        """
        Validate the WORK_PATH environment variable.
        
        Returns:
            Tuple of (is_valid, message)
        """
        work_path_env = os.environ.get("WORK_PATH", "")
        
        # Check if WORK_PATH is set
        if not work_path_env:
            self._is_valid = False
            self._error_message = (
                "WORK_PATH environment variable is not set. "
                "Edit compose.yml and set your working directory."
            )
            return False, self._error_message
        
        # Check if it's a placeholder
        if work_path_env in PLACEHOLDER_PATHS:
            self._is_valid = False
            self._error_message = (
                f"WORK_PATH is set to placeholder value '{work_path_env}'. "
                "Edit compose.yml and set your actual working directory path."
            )
            return False, self._error_message
        
        work_path = Path(work_path_env)
        
        # Check if directory exists
        if not work_path.exists():
            # Try to create it
            try:
                work_path.mkdir(parents=True, exist_ok=True)
            except PermissionError:
                self._is_valid = False
                self._error_message = (
                    f"Cannot create WORK_PATH '{work_path}'. Permission denied. "
                    "Ensure the host directory exists and is writable."
                )
                return False, self._error_message
            except Exception as e:
                self._is_valid = False
                self._error_message = f"Cannot create WORK_PATH '{work_path}': {e}"
                return False, self._error_message
        
        # Check if it's a directory
        if not work_path.is_dir():
            self._is_valid = False
            self._error_message = f"WORK_PATH '{work_path}' exists but is not a directory."
            return False, self._error_message
        
        # Check if writable
        test_file = work_path / ".write_test"
        try:
            test_file.touch()
            if test_file.exists():
                try:
                    test_file.unlink()
                except FileNotFoundError:
                    pass
        except PermissionError:
            self._is_valid = False
            self._error_message = (
                f"WORK_PATH '{work_path}' is not writable. "
                "Check volume mount permissions in compose.yml."
            )
            return False, self._error_message
        
        self._work_path = work_path
        self._is_valid = True
        self._error_message = ""
        return True, str(work_path)
    
    def ensure_config_exists(self) -> bool:
        """
        Ensure config.yaml exists in work directory.
        Copies default if missing.
        
        Returns:
            True if config exists (or was created), False on error.
        """
        if not self._is_valid:
            return False
        
        config_path = self.config_file
        
        if config_path.exists():
            return True
        
        # Copy default config
        if DEFAULT_CONFIG_PATH.exists():
            try:
                shutil.copy(DEFAULT_CONFIG_PATH, config_path)
                return True
            except Exception as e:
                self._error_message = f"Failed to create default config: {e}"
                return False
        else:
            # Create minimal config
            try:
                minimal_config = {
                    "version": 1,
                    "source": {
                        "root_directory": "",
                        "extensions": [".md", ".txt", ".json", ".jsonl"],
                        "exclude_directories": [".git", "__pycache__", "node_modules"]
                    },
                    "keywords": [],
                    "thresholds": {
                        "auto_approve": 0.50,
                        "dedup_review": 0.72,
                        "dedup_auto_merge": 0.82,
                        "relevance_minimum": 0.30
                    },
                    "ollama": {
                        "llm_host": "http://localhost:11434",
                        "llm_model": "qwen2.5:7b",
                        "embed_host": "http://localhost:11434",
                        "embed_model": "nomic-embed-text",
                        "timeout": 120
                    },
                    "performance": {
                        "scan_bytes": 51200,
                        "block_size": 20480,
                        "throttle_delay": 0.1,
                        "streaming": True
                    }
                }
                self.save_config(minimal_config)
                return True
            except Exception as e:
                self._error_message = f"Failed to create minimal config: {e}"
                return False
    
    def load_config(self) -> Dict[str, Any]:
        """
        Load configuration from work directory.
        
        Returns:
            Configuration dictionary.
        """
        if not self._is_valid:
            raise ConfigError("Cannot load config: WORK_PATH not valid")
        
        config_path = self.config_file
        
        if not config_path.exists():
            self.ensure_config_exists()
        
        try:
            with open(config_path, 'r') as f:
                config = yaml.safe_load(f) or {}
            self._config = config
            return config
        except yaml.YAMLError as e:
            raise ConfigError(f"Invalid YAML in config.yaml: {e}")
        except Exception as e:
            raise ConfigError(f"Failed to load config.yaml: {e}")
    
    def save_config(self, config: Dict[str, Any]) -> None:
        """
        Save configuration to work directory.
        
        Args:
            config: Configuration dictionary to save.
        """
        if not self._is_valid:
            raise ConfigError("Cannot save config: WORK_PATH not valid")
        
        config_path = self.config_file
        
        try:
            with open(config_path, 'w') as f:
                yaml.dump(config, f, default_flow_style=False, sort_keys=False)
            self._config = config
        except Exception as e:
            raise ConfigError(f"Failed to save config.yaml: {e}")
    
    def update_config(self, updates: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update specific fields in configuration.
        
        Args:
            updates: Dictionary of updates to apply.
            
        Returns:
            Updated configuration.
        """
        config = self.load_config()
        
        def deep_update(base: dict, updates: dict) -> dict:
            for key, value in updates.items():
                if isinstance(value, dict) and key in base and isinstance(base[key], dict):
                    deep_update(base[key], value)
                else:
                    base[key] = value
            return base
        
        config = deep_update(config, updates)
        self.save_config(config)
        return config
    
    def get_queue_path(self, queue_name: str) -> Path:
        """Get path to a queue file."""
        if not self._is_valid:
            raise ConfigError("Cannot get queue path: WORK_PATH not valid")
        queues_dir = self._work_path / "queues"
        queues_dir.mkdir(exist_ok=True)
        return queues_dir / f"{queue_name}_queue.jsonl"
    
    def get_checkpoint_path(self) -> Path:
        """Get path to checkpoint file."""
        if not self._is_valid:
            raise ConfigError("Cannot get checkpoint path: WORK_PATH not valid")
        return self._work_path / "checkpoint.json"
    
    def get_stages_path(self) -> Path:
        """Get path to stages directory."""
        if not self._is_valid:
            raise ConfigError("Cannot get stages path: WORK_PATH not valid")
        stages_dir = self._work_path / "stages"
        stages_dir.mkdir(exist_ok=True)
        return stages_dir
    
    def get_logs_path(self) -> Path:
        """Get path to logs directory."""
        if not self._is_valid:
            raise ConfigError("Cannot get logs path: WORK_PATH not valid")
        logs_dir = self._work_path / "logs"
        logs_dir.mkdir(exist_ok=True)
        return logs_dir


# Global instance for easy access
_config_manager: Optional[ConfigManager] = None


def get_config_manager() -> ConfigManager:
    """Get or create the global ConfigManager instance."""
    global _config_manager
    if _config_manager is None:
        _config_manager = ConfigManager()
        _config_manager.validate_work_path()
    return _config_manager


def reset_config_manager() -> None:
    """Reset the global ConfigManager (for testing)."""
    global _config_manager
    _config_manager = None
