# DocIndianaBones File Watchers
# ==============================
# Watchdog-based file monitoring for real-time queue and checkpoint updates.
#
# Copyright © 2025 HaiberDyn. All rights reserved.

import logging
import threading
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from queue import Queue, Empty
from typing import Callable, Dict, Any, List, Optional, Set

from watchdog.observers import Observer
from watchdog.events import (
    FileSystemEventHandler,
    FileCreatedEvent,
    FileModifiedEvent,
    FileDeletedEvent,
    DirCreatedEvent
)

logger = logging.getLogger(__name__)


@dataclass
class FileEvent:
    """Represents a file system event."""
    event_type: str  # created, modified, deleted
    path: str
    timestamp: datetime
    category: str  # queue, checkpoint, stage, log
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "event_type": self.event_type,
            "path": self.path,
            "timestamp": self.timestamp.isoformat(),
            "category": self.category
        }


class DIBEventHandler(FileSystemEventHandler):
    """
    Custom event handler for DocIndianaBones file changes.
    
    Categorizes events by file type:
    - Queue files: classification_queue.jsonl, dedup_queue.jsonl, etc.
    - Checkpoint: checkpoint.json
    - Stage outputs: stages/*/
    - Logs: logs/pipeline.log
    """
    
    QUEUE_FILES = {
        "classification_queue.jsonl",
        "dedup_queue.jsonl", 
        "contradiction_queue.jsonl"
    }
    
    def __init__(self, event_queue: Queue):
        super().__init__()
        self.event_queue = event_queue
        self._last_events: Dict[str, datetime] = {}
        self._debounce_ms = 100  # Debounce rapid events
    
    def _should_process(self, path: str) -> bool:
        """Check if event should be processed (debounce)."""
        now = datetime.now()
        last = self._last_events.get(path)
        
        if last and (now - last).total_seconds() * 1000 < self._debounce_ms:
            return False
        
        self._last_events[path] = now
        return True
    
    def _categorize(self, path: Path) -> Optional[str]:
        """Determine the category of a file."""
        name = path.name
        
        if name in self.QUEUE_FILES:
            return "queue"
        if name == "checkpoint.json":
            return "checkpoint"
        if name == "pipeline.log":
            return "log"
        if "stages" in path.parts:
            return "stage"
        if name == "config.yaml":
            return "config"
        
        return None
    
    def _emit_event(self, event_type: str, src_path: str) -> None:
        """Emit an event to the queue."""
        path = Path(src_path)
        category = self._categorize(path)
        
        if not category:
            return  # Ignore uncategorized files
        
        if not self._should_process(src_path):
            return  # Debounced
        
        file_event = FileEvent(
            event_type=event_type,
            path=str(path),
            timestamp=datetime.now(),
            category=category
        )
        
        self.event_queue.put(file_event)
        logger.debug(f"File event: {event_type} {path.name} ({category})")
    
    def on_created(self, event):
        if isinstance(event, (FileCreatedEvent, DirCreatedEvent)):
            self._emit_event("created", event.src_path)
    
    def on_modified(self, event):
        if isinstance(event, FileModifiedEvent):
            self._emit_event("modified", event.src_path)
    
    def on_deleted(self, event):
        if isinstance(event, FileDeletedEvent):
            self._emit_event("deleted", event.src_path)


class FileWatcherManager:
    """
    Manages file watchers for the DocIndianaBones working directory.
    
    Provides:
    - Real-time file change notifications
    - Thread-safe event queue
    - Listener callbacks for SSE integration
    """
    
    def __init__(self, work_path: Path):
        self.work_path = work_path
        self.event_queue: Queue = Queue()
        self.observer: Optional[Observer] = None
        self._running = False
        self._processor_thread: Optional[threading.Thread] = None
        self._listeners: List[Callable[[FileEvent], None]] = []
        self._lock = threading.Lock()
    
    def add_listener(self, callback: Callable[[FileEvent], None]) -> None:
        """Add a callback to receive file events."""
        with self._lock:
            self._listeners.append(callback)
    
    def remove_listener(self, callback: Callable[[FileEvent], None]) -> None:
        """Remove a file event callback."""
        with self._lock:
            if callback in self._listeners:
                self._listeners.remove(callback)
    
    def start(self) -> None:
        """Start watching the work directory."""
        if self._running:
            return
        
        # Ensure directories exist
        (self.work_path / "queues").mkdir(exist_ok=True)
        (self.work_path / "stages").mkdir(exist_ok=True)
        (self.work_path / "logs").mkdir(exist_ok=True)
        
        # Create observer
        self.observer = Observer()
        handler = DIBEventHandler(self.event_queue)
        
        # Watch the entire work directory recursively
        self.observer.schedule(handler, str(self.work_path), recursive=True)
        self.observer.start()
        
        # Start event processor thread
        self._running = True
        self._processor_thread = threading.Thread(
            target=self._process_events,
            daemon=True
        )
        self._processor_thread.start()
        
        logger.info(f"File watcher started for {self.work_path}")
    
    def stop(self) -> None:
        """Stop watching."""
        self._running = False
        
        if self.observer:
            self.observer.stop()
            self.observer.join(timeout=5)
            self.observer = None
        
        if self._processor_thread:
            self._processor_thread.join(timeout=2)
            self._processor_thread = None
        
        logger.info("File watcher stopped")
    
    def _process_events(self) -> None:
        """Process events from the queue and notify listeners."""
        while self._running:
            try:
                event = self.event_queue.get(timeout=0.5)
                
                with self._lock:
                    listeners = self._listeners.copy()
                
                for listener in listeners:
                    try:
                        listener(event)
                    except Exception as e:
                        logger.error(f"Listener error: {e}")
                
            except Empty:
                continue
            except Exception as e:
                logger.error(f"Event processing error: {e}")
    
    def get_queue_counts(self) -> Dict[str, int]:
        """Get current counts for all queues."""
        counts = {
            "classification": 0,
            "dedup": 0,
            "contradiction": 0
        }
        
        queues_dir = self.work_path / "queues"
        if not queues_dir.exists():
            return counts
        
        for queue_name in counts.keys():
            queue_file = queues_dir / f"{queue_name}_queue.jsonl"
            if queue_file.exists():
                try:
                    with open(queue_file, 'r') as f:
                        # Count non-empty lines
                        counts[queue_name] = sum(1 for line in f if line.strip())
                except Exception as e:
                    logger.error(f"Error reading {queue_file}: {e}")
        
        return counts
    
    def get_stage_progress(self) -> Dict[str, Dict[str, Any]]:
        """Get progress for each pipeline stage."""
        stages = {}
        stages_dir = self.work_path / "stages"
        
        if not stages_dir.exists():
            return stages
        
        for stage_dir in stages_dir.iterdir():
            if stage_dir.is_dir():
                files = list(stage_dir.glob("*"))
                stages[stage_dir.name] = {
                    "file_count": len(files),
                    "last_modified": max(
                        (f.stat().st_mtime for f in files),
                        default=0
                    )
                }
        
        return stages


# Global instance
_file_watcher: Optional[FileWatcherManager] = None


def get_file_watcher(work_path: Path) -> FileWatcherManager:
    """Get or create the global FileWatcherManager instance."""
    global _file_watcher
    if _file_watcher is None or _file_watcher.work_path != work_path:
        if _file_watcher:
            _file_watcher.stop()
        _file_watcher = FileWatcherManager(work_path)
    return _file_watcher


def start_file_watcher(work_path: Path) -> FileWatcherManager:
    """Start the file watcher for the given work path."""
    watcher = get_file_watcher(work_path)
    watcher.start()
    return watcher


def stop_file_watcher() -> None:
    """Stop the global file watcher."""
    global _file_watcher
    if _file_watcher:
        _file_watcher.stop()
        _file_watcher = None
