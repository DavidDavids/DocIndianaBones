# DocIndianaBones SSE Events
# ===========================
# Server-Sent Events for real-time dashboard updates.
#
# Copyright (c) 2025 HaiberDyn. All rights reserved.

import json
import logging
import queue
import threading
import time
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Generator, Dict, Any, List, Optional, Callable

from flask import Response

logger = logging.getLogger(__name__)


class EventType(Enum):
    """Types of SSE events."""
    PIPELINE_STATUS = "pipeline_status"
    QUEUE_UPDATE = "queue_update"
    FILE_CHANGE = "file_change"
    STAGE_PROGRESS = "stage_progress"
    ERROR = "error"
    HEARTBEAT = "heartbeat"
    # Added for app.py compatibility
    MANIFEST_REVIEW = "manifest_review"
    MANIFEST_REVIEW_COMPLETE = "manifest_review_complete"


@dataclass
class SSEEvent:
    """Server-Sent Event."""
    event_type: EventType
    data: Dict[str, Any]
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
    
    def format(self) -> str:
        """Format as SSE message."""
        payload = {
            **self.data,
            "timestamp": self.timestamp.isoformat()
        }
        return f"event: {self.event_type.value}\ndata: {json.dumps(payload)}\n\n"


class SSEManager:
    """
    Manages Server-Sent Events for real-time updates.
    
    Features:
    - Multiple client connections
    - Event broadcasting
    - Heartbeat for connection keep-alive
    - Thread-safe event queue per client
    """
    
    HEARTBEAT_INTERVAL = 15  # seconds
    
    def __init__(self):
        self._clients: Dict[str, queue.Queue] = {}
        self._client_lock = threading.Lock()
        self._heartbeat_thread: Optional[threading.Thread] = None
        self._running = False
    
    def start(self) -> None:
        """Start the SSE manager."""
        if self._running:
            return
        
        self._running = True
        self._heartbeat_thread = threading.Thread(
            target=self._heartbeat_loop,
            daemon=True
        )
        self._heartbeat_thread.start()
        logger.info("SSE Manager started")
    
    def stop(self) -> None:
        """Stop the SSE manager."""
        self._running = False
        if self._heartbeat_thread:
            self._heartbeat_thread.join(timeout=2)
            self._heartbeat_thread = None
        
        with self._client_lock:
            self._clients.clear()
        
        logger.info("SSE Manager stopped")
    
    def register_client(self, client_id: str) -> queue.Queue:
        """Register a new SSE client."""
        with self._client_lock:
            if client_id not in self._clients:
                self._clients[client_id] = queue.Queue()
                logger.debug(f"SSE client registered: {client_id}")
            return self._clients[client_id]
    
    def unregister_client(self, client_id: str) -> None:
        """Unregister an SSE client."""
        with self._client_lock:
            if client_id in self._clients:
                del self._clients[client_id]
                logger.debug(f"SSE client unregistered: {client_id}")
    
    def broadcast(self, event: SSEEvent) -> None:
        """Broadcast an event to all connected clients."""
        with self._client_lock:
            for client_queue in self._clients.values():
                try:
                    client_queue.put_nowait(event)
                except queue.Full:
                    pass  # Client queue full, skip
    
    def send_to_client(self, client_id: str, event: SSEEvent) -> None:
        """Send an event to a specific client."""
        with self._client_lock:
            if client_id in self._clients:
                try:
                    self._clients[client_id].put_nowait(event)
                except queue.Full:
                    pass
    
    def _heartbeat_loop(self) -> None:
        """Send periodic heartbeats to keep connections alive."""
        while self._running:
            time.sleep(self.HEARTBEAT_INTERVAL)
            
            heartbeat = SSEEvent(
                event_type=EventType.HEARTBEAT,
                data={"status": "alive"}
            )
            self.broadcast(heartbeat)
    
    def create_stream(self, client_id: str) -> Generator[str, None, None]:
        """
        Create an SSE stream generator for a client.
        """
        client_queue = self.register_client(client_id)
        
        try:
            # Send initial connection event
            yield SSEEvent(
                event_type=EventType.HEARTBEAT,
                data={"status": "connected", "client_id": client_id}
            ).format()
            
            while self._running:
                try:
                    event = client_queue.get(timeout=1)
                    yield event.format()
                except queue.Empty:
                    continue
                except GeneratorExit:
                    break
        
        finally:
            self.unregister_client(client_id)


class EventEmitter:
    """
    High-level event emitter for DocIndianaBones.
    
    Integrates with:
    - PipelineRunner for status updates
    - FileWatcherManager for file changes
    - Queue counting for review stats
    """
    
    def __init__(self, sse_manager: SSEManager):
        self.sse_manager = sse_manager
    
    def emit_pipeline_status(self, status: Dict[str, Any]) -> None:
        """Emit pipeline status update."""
        self.sse_manager.broadcast(SSEEvent(
            event_type=EventType.PIPELINE_STATUS,
            data=status
        ))
    
    def emit_queue_update(self, counts: Dict[str, int]) -> None:
        """Emit queue counts update."""
        self.sse_manager.broadcast(SSEEvent(
            event_type=EventType.QUEUE_UPDATE,
            data={"counts": counts, "total": sum(counts.values())}
        ))
    
    def emit_file_change(self, event_data: Dict[str, Any]) -> None:
        """Emit file change notification."""
        self.sse_manager.broadcast(SSEEvent(
            event_type=EventType.FILE_CHANGE,
            data=event_data
        ))
    
    def emit_stage_progress(self, stage: str, progress: Dict[str, Any]) -> None:
        """Emit stage progress update."""
        self.sse_manager.broadcast(SSEEvent(
            event_type=EventType.STAGE_PROGRESS,
            data={"stage": stage, **progress}
        ))
    
    def emit_error(self, message: str, details: Optional[Dict[str, Any]] = None) -> None:
        """Emit error notification."""
        self.sse_manager.broadcast(SSEEvent(
            event_type=EventType.ERROR,
            data={"message": message, "details": details or {}}
        ))

    def emit(self, event_name: str, data: Dict[str, Any]) -> None:
        """
        Generic emit method for compatibility with app.py string-based events.
        Resolves string name to EventType enum.
        """
        try:
            # Try to find matching enum value
            event_type = None
            for e in EventType:
                if e.value == event_name:
                    event_type = e
                    break
            
            if not event_type:
                logger.warning(f"Unknown event type string: {event_name}")
                return

            self.sse_manager.broadcast(SSEEvent(
                event_type=event_type,
                data=data
            ))
        except Exception as e:
            logger.error(f"Error in generic emit: {e}")


# Global instances
_sse_manager: Optional[SSEManager] = None
_event_emitter: Optional[EventEmitter] = None


def get_sse_manager() -> SSEManager:
    """Get or create the global SSEManager instance."""
    global _sse_manager
    if _sse_manager is None:
        _sse_manager = SSEManager()
    return _sse_manager


def get_event_emitter() -> EventEmitter:
    """Get or create the global EventEmitter instance."""
    global _event_emitter, _sse_manager
    if _event_emitter is None:
        _event_emitter = EventEmitter(get_sse_manager())
    return _event_emitter


def create_sse_response(client_id: str) -> Response:
    """
    Create a Flask Response for SSE streaming.
    """
    sse_manager = get_sse_manager()
    
    return Response(
        sse_manager.create_stream(client_id),
        mimetype='text/event-stream',
        headers={
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive',
            'X-Accel-Buffering': 'no'  # Disable nginx buffering
        }
    )
