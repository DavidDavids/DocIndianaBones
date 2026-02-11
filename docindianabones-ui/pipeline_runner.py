# DocIndianaBones Pipeline Runner
# ================================
# Subprocess management for running the pipeline with checkpoint-based pause/resume.
#
# Copyright © 2025 HaiberDyn. All rights reserved.

import json
import logging
import os
import signal
import subprocess
import threading
import time
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Optional, Dict, Any, Callable, List

import yaml

logger = logging.getLogger(__name__)


class PipelineStatus(Enum):
    """Pipeline execution status."""
    IDLE = "idle"
    RUNNING = "running"
    PAUSED = "paused"
    PAUSED_FOR_REVIEW = "paused_for_review"
    STOPPING = "stopping"
    COMPLETED = "completed"
    ERROR = "error"


@dataclass
class PipelineState:
    """Current state of the pipeline."""
    status: PipelineStatus = PipelineStatus.IDLE
    current_stage: str = ""
    current_file: str = ""
    files_processed: int = 0
    files_total: int = 0
    started_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    error_message: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "status": self.status.value,
            "current_stage": self.current_stage,
            "current_file": self.current_file,
            "files_processed": self.files_processed,
            "files_total": self.files_total,
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "error_message": self.error_message,
            "progress_percent": (
                round(self.files_processed / self.files_total * 100, 1) 
                if self.files_total > 0 else 0
            )
        }


@dataclass
class Checkpoint:
    """Pipeline checkpoint for pause/resume."""
    stage: str
    file_index: int
    files_processed: int
    files_total: int
    timestamp: str
    config_hash: str = ""
    
    @classmethod
    def from_file(cls, path: Path) -> Optional["Checkpoint"]:
        """Load checkpoint from file."""
        if not path.exists():
            return None
        try:
            with open(path, 'r') as f:
                data = json.load(f)
            
            # Map external fields to internal dataclass
            # The backend uses 'last_completed_stage'
            stage = data.get('stage') or data.get('last_completed_stage', 'compass')
            
            return cls(
                stage=stage,
                file_index=data.get('file_index', 0),
                files_processed=data.get('files_processed', 0),
                files_total=data.get('files_total', 0),
                timestamp=data.get('timestamp', ''),
                config_hash=data.get('config_hash', '')
            )
        except Exception as e:
            logger.error(f"Failed to load checkpoint: {e}")
            return None
    
    def save(self, path: Path) -> None:
        """Save checkpoint to file."""
        with open(path, 'w') as f:
            json.dump({
                "stage": self.stage,
                "file_index": self.file_index,
                "files_processed": self.files_processed,
                "files_total": self.files_total,
                "timestamp": self.timestamp,
                "config_hash": self.config_hash
            }, f, indent=2)


class PipelineRunner:
    """
    Manages pipeline execution as a subprocess with checkpoint-based pause/resume.
    
    Features:
    - Runs pipeline as subprocess for isolation
    - Checkpoints after each file (max 1 file loss on crash)
    - Pause/resume via checkpoint
    - Real-time status updates
    - Graceful shutdown
    """
    
    def __init__(self, work_path: Path):
        self.work_path = work_path
        self.checkpoint_path = work_path / "pipeline_checkpoint.json"
        self.log_path = work_path / "logs" / "pipeline.log"
        
        self.state = PipelineState()
        self.process: Optional[subprocess.Popen] = None
        self._stop_requested = False
        self._pause_requested = False
        self._output_thread: Optional[threading.Thread] = None
        self._listeners: List[Callable[[Dict[str, Any]], None]] = []
    
    def add_listener(self, callback: Callable[[Dict[str, Any]], None]) -> None:
        """Add a callback to receive state updates."""
        self._listeners.append(callback)
    
    def remove_listener(self, callback: Callable[[Dict[str, Any]], None]) -> None:
        """Remove a state update callback."""
        if callback in self._listeners:
            self._listeners.remove(callback)
    
    def _notify_listeners(self) -> None:
        """Notify all listeners of state change."""
        state_dict = self.state.to_dict()
        for listener in self._listeners:
            try:
                listener(state_dict)
            except Exception as e:
                logger.error(f"Listener error: {e}")
    
    def get_status(self) -> Dict[str, Any]:
        """Get current pipeline status."""
        checkpoint = Checkpoint.from_file(self.checkpoint_path)
        
        return {
            **self.state.to_dict(),
            "has_checkpoint": checkpoint is not None,
            "checkpoint": {
                "stage": checkpoint.stage,
                "file_index": checkpoint.file_index,
                "timestamp": checkpoint.timestamp
            } if checkpoint else None
        }
    
    def start(self, config_path: Path, resume: bool = False, force_clean: bool = False, start_stage: str = None) -> bool:
        """
        Start the pipeline.
        
        Args:
            config_path: Path to config.yaml
            resume: If True, resume from checkpoint
            force_clean: If True, clear all state before starting
            start_stage: If set, start specifically at this stage (e.g. 'excavator')
            
        Returns:
            True if started successfully
        """
        if self.state.status == PipelineStatus.RUNNING:
            logger.warning("Pipeline already running")
            return False
        
        if force_clean:
            logger.info("Force clean requested - purging all state")
            self._purge_all_state()
            # If force clean, we cannot resume
            resume = False
        
        self._stop_requested = False
        self._pause_requested = False
        
        # 1. Load config to extract source_dir and exclude_dirs
        source_dir = "/mnt/c/HaiberDyn-Local/github" # Default fallback
        exclude_dirs = []
        user_extensions = []
        
        if config_path.exists():
            try:
                with open(config_path, "r") as f:
                    config_data = yaml.safe_load(f) or {}
                
                # Get dynamic source directory
                source_dir = config_data.get("source", {}).get("root_directory") or source_dir
                
                # Try source.exclude_directories (default config structure)
                user_excludes = config_data.get("source", {}).get("exclude_directories", [])
                if not user_excludes:
                    # Fallback to compass.exclude_dirs (legacy)
                    user_excludes = config_data.get("compass", {}).get("exclude_dirs", [])
                
                # Normalize user excludes to forward slashes
                user_excludes = [p.replace('\\', '/') for p in user_excludes]
                
                # LOAD DEFAULTS from src/data/default_config.yaml
                default_excludes = []
                try:
                    default_config_path = Path("/app/src/data/default_config.yaml")
                    if default_config_path.exists():
                        with open(default_config_path, "r") as df:
                            default_data = yaml.safe_load(df) or {}
                            default_excludes = default_data.get("source", {}).get("exclude_directories", [])
                            default_excludes = [p.replace('\\', '/') for p in default_excludes]
                except Exception as de:
                    logger.warning(f"Failed to load default exclusions: {de}")
                
                # Merge unique exclusions
                exclude_dirs = list(set(user_excludes + default_excludes + [
                    "WordSoup", "doesn't_work", "doesnt_work", ".git", "__pycache__" # HARDCODED SAFETY NET
                ]))
                    
                logger.info(f"Loaded {len(exclude_dirs)} excluded directories from config: {exclude_dirs}")
                
                # Extract user extensions
                user_extensions = config_data.get("source", {}).get("extensions", [])
                
            except Exception as e:
                logger.warning(f"Failed to load config for pipeline start: {e}")

        try:
            # Build command
            cmd = [
                "python", "-m", "src.main",
                str(source_dir),
                "-o", str(self.work_path)
            ]
            
            if start_stage:
                # OPTIMIZATION: If starting at excavator but output exists, skip to archeologist
                # unless a "force" flag is present (which we don't have yet, but this is a sane default)
                if start_stage == "excavator":
                     excavator_output = self.work_path / "2_excavator" / "all_blocks.json"
                     if excavator_output.exists() and excavator_output.stat().st_size > 0:
                         logger.info(f"Excavator output found ({excavator_output.stat().st_size} bytes). Skipping to Archeologist.")
                         start_stage = "archeologist"
                
                logger.info(f"Explicit stage start requested (Sequential): {start_stage}")
                cmd.extend(["--start-from-stage", start_stage])
            elif resume:
                cmd.append("--resume")
            
            # Ensured log directory exists
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Start subprocess
            # Prepare environment - include Ollama host vars explicitly for container networking
            env = {
                **os.environ,
                "PYTHONUNBUFFERED": "1",
                "DIB_CHECKPOINT_PATH": str(self.checkpoint_path),
                "DIB_EXCLUDE_DIRS": json.dumps(exclude_dirs),
                "DIB_EXTENSIONS": json.dumps(user_extensions),
                "OLLAMA_HOST": os.getenv("OLLAMA_HOST", "http://ollama-orchestrator:11434"),
                "OLLAMA_EMBED_HOST": os.getenv("OLLAMA_EMBED_HOST", "http://ollama-embeddings:11437"),
                "OLLAMA_LLM_MODEL": os.getenv("OLLAMA_LLM_MODEL", "qwen2.5:7b"),
                "OLLAMA_EMBED_MODEL": os.getenv("OLLAMA_EMBED_MODEL", "nomic-embed-text")
            }
            
            self.process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,  # Line buffered
                cwd="/app",  # DocIndianaBones root (where src/ is located)
                env=env
            )
            
            self.state.status = PipelineStatus.RUNNING
            self.state.started_at = datetime.now()
            self.state.error_message = ""
            
            # Start output monitoring thread
            self._output_thread = threading.Thread(
                target=self._monitor_output,
                daemon=True
            )
            self._output_thread.start()
            
            self._notify_listeners()
            logger.info(f"Pipeline started with PID {self.process.pid}")
            return True
            
        except Exception as e:
            self.state.status = PipelineStatus.ERROR
            self.state.error_message = str(e)
            self._notify_listeners()
            logger.error(f"Failed to start pipeline: {e}")
            return False
    
    def stop(self, graceful: bool = True) -> bool:
        """
        Stop the pipeline.
        
        Args:
            graceful: If True, wait for current file to complete
            
        Returns:
            True if stop was initiated
        """
        if self.state.status != PipelineStatus.RUNNING:
            return False
        
        self._stop_requested = True
        self.state.status = PipelineStatus.STOPPING
        self._notify_listeners()
        
        if self.process:
            if graceful:
                # Send SIGTERM for graceful shutdown
                self.process.send_signal(signal.SIGTERM)
                
                # Wait up to 30 seconds for graceful stop
                try:
                    self.process.wait(timeout=30)
                except subprocess.TimeoutExpired:
                    logger.warning("Graceful stop timed out, killing process")
                    self.process.kill()
            else:
                self.process.kill()
            
            self.process = None
        
        # Reset pipeline state: Delete checkpoint to force clean start next time
        if self.checkpoint_path.exists():
            try:
                self.checkpoint_path.unlink()
                logger.info("Checkpoint deleted (Stop requested)")
            except Exception as e:
                logger.error(f"Failed to delete checkpoint: {e}")

        self.state.status = PipelineStatus.IDLE
        
        self._notify_listeners()
        return True
    
    def pause(self) -> bool:
        """
        Pause the pipeline after current file completes.
        
        Returns:
            True if pause was initiated
        """
        if self.state.status != PipelineStatus.RUNNING:
            return False
        
        self._pause_requested = True
        
        # Send SIGUSR1 to signal pause (pipeline should checkpoint and exit)
        if self.process:
            try:
                self.process.send_signal(signal.SIGUSR1)
            except OSError:
                # Process may have already exited
                pass
        
        return True
    
    def resume(self) -> bool:
        """
        Resume from last checkpoint.
        
        Returns:
            True if resume was initiated
        """
        checkpoint = Checkpoint.from_file(self.checkpoint_path)
        if not checkpoint:
            logger.error("No checkpoint found to resume from")
            return False
        
        config_path = self.work_path / "config.yaml"
        if not config_path.exists():
            logger.error("Config file not found")
            return False
        
        return self.start(config_path, resume=True)
    
    def _purge_all_state(self) -> None:
        """Deep purge of all pipeline state directories and manifest."""
        import shutil
        
        dirs_to_purge = [
            self.work_path / "1_compass",
            self.work_path / "2_excavator",
            self.work_path / "3_archeologist",
            self.work_path / "4_curator",
            self.work_path / "5_archive",
            self.work_path / "queues"
        ]
        
        files_to_purge = [
            self.work_path / "checkpoint.json",
            self.work_path / "manifest.json",
            self.work_path / "pipeline_checkpoint.json"
        ]
        
        # Purge directories
        for d in dirs_to_purge:
            if d.exists():
                logger.info(f"Purging directory: {d}")
                try:
                    shutil.rmtree(d)
                except Exception as e:
                    logger.error(f"Failed to purge directory {d}: {e}")
        
        # Purge files
        for f in files_to_purge:
            if f.exists():
                logger.info(f"Purging file: {f}")
                try:
                    f.unlink()
                except Exception as e:
                    logger.error(f"Failed to purge file {f}: {e}")
        
        # Reset internal state
        self.state = PipelineState()
    
    def _monitor_output(self) -> None:
        """Monitor subprocess output for status updates."""
        if not self.process or not self.process.stdout:
            return
        
        log_file = open(self.log_path, 'a')
        
        try:
            for line in self.process.stdout:
                # Write to log file
                log_file.write(line)
                log_file.flush()
                
                # Parse for status updates
                self._parse_output_line(line.strip())
                
                # Check if we should stop
                if self._stop_requested:
                    break
        
        except Exception as e:
            logger.error(f"Output monitoring error: {e}")
        
        finally:
            log_file.close()
            
            # Wait for process to complete
            if self.process:
                return_code = self.process.wait()
                
                if return_code == 0:
                    self.state.status = PipelineStatus.COMPLETED
                elif self._pause_requested:
                    self.state.status = PipelineStatus.PAUSED
                elif self._stop_requested:
                    self.state.status = PipelineStatus.PAUSED
                else:
                    self.state.status = PipelineStatus.ERROR
                    self.state.error_message = f"Process exited with code {return_code}"
                
                self.process = None
                self._notify_listeners()
    
    def _parse_output_line(self, line: str) -> None:
        """Parse a log line for status information."""
        self.state.updated_at = datetime.now()
        
        # Look for stage markers
        if "[STAGE:" in line:
            # Example: [STAGE:compass] Starting file discovery
            try:
                stage = line.split("[STAGE:")[1].split("]")[0]
                self.state.current_stage = stage
            except IndexError:
                pass
                pass
        
        # Look for standard Compass/Progress logs (no tags)
        # Format: 2026-01-12 ... - src.compass - INFO - Progress: 1280/2333 files (1280 added)
        if "Progress:" in line and "files" in line and "/" in line:
            try:
                # Extract "1280/2333"
                parts = line.split("Progress:")[1].split("files")[0].strip()
                processed, total = parts.split("/")
                self.state.files_processed = int(processed)
                self.state.files_total = int(total)
                
                # Assume Compass stage if we see this format
                if not self.state.current_stage:
                    self.state.current_stage = "compass"
            except (IndexError, ValueError):
                pass
        
        # Look for pause markers
        if "[PAUSE:REVIEWS_PENDING]" in line:
            self.state.status = PipelineStatus.PAUSED_FOR_REVIEW
            
        # Look for file progress
        if "[FILE:" in line:
            # Example: [FILE:123/456] Processing /path/to/file.md
            try:
                progress = line.split("[FILE:")[1].split("]")[0]
                current, total = progress.split("/")
                self.state.files_processed = int(current)
                self.state.files_total = int(total)
                
                # Extract current file
                if "Processing" in line:
                    self.state.current_file = line.split("Processing")[-1].strip()
            except (IndexError, ValueError):
                pass
        
        # Look for completion
        if "Pipeline completed" in line:
            self.state.status = PipelineStatus.COMPLETED
        
        # Look for errors
        if "ERROR" in line or "Exception" in line:
            self.state.error_message = line
        
        self._notify_listeners()


# Global instance
_pipeline_runner: Optional[PipelineRunner] = None


def get_pipeline_runner(work_path: Path) -> PipelineRunner:
    """Get or create the global PipelineRunner instance."""
    global _pipeline_runner
    if _pipeline_runner is None or _pipeline_runner.work_path != work_path:
        _pipeline_runner = PipelineRunner(work_path)
    return _pipeline_runner
