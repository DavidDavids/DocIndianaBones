<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/MESSAGING_LAYER_ARCHITECTURE_NOTES.md
PROCESSED: 2026-01-17T04:30:17.337237
NOTE: Original source file may no longer exist at this location.
-->

# Messaging Layer Architecture: Agent Communication Protocol

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.70), security/integration (0.30)

> **TYPE**: ambiguous

# Messaging Layer Architecture: Agent Communication Protocol
## Design Notes (Recovered from Architectural Discussion, Dec 20, 2025)

**Status:** Design notes for future implementation during Polaris Phase 2  
**Priority:** Medium (Post-MVP, optimization phase)  
**Complexity:** Medium (requires coordination between observation/executor backends)

---

## Problem Statement

Current design uses:
- YAML for persistent storage (human-readable, slow serialization)
- Structlog for observability (text logging, high volume)
- Direct memory queries between agents (blocking, inefficient)

**Issues:**
1. Agent-to-agent communication serializes through full YAML stack (slow)
2. Memory requests through Polaris require task creation → storage cycle
3. High-volume inter-agent messaging creates I/O bottleneck
4. Audit trail loses efficiency gains from faster transport
5. Observability (request/response logging) coupled to storage backend

---

## Solution: Hybrid Msgpack + YAML Converter Pattern

### Architecture Overview

```
Agent A                    Messaging Layer              Agent B / Polaris
────────────────────────────────────────────────────────────────────
  │
  │ query_memory(context)
  ├──────────────────────→ [MSGPACK ENCODER]
                          (binary, compact)
                                │
                          [REDIS EVENT BUS]
                          (fast transport)
                                │
                          [MSGPACK DECODER]
                                │
                          [CONVERTER → YAML]
                          (audit trail)
                                │
                          [STRUCTLOG OBSERVER]
                          (timestamped log)
                                │
                          [EXECUTOR BACKEND]
                          (process request)
                                │
                          [RESPONSE ENCODER]
                          (msgpack)
                                │
                          [TRANSPORT]
                                │
  ←──────────────────────[CONVERTER → YAML]
                          [Observe response]
```

### Key Components

#### 1. Message Serialization Format (Msgpack)

**Why msgpack:**
- Binary format: ~30% smaller than YAML
- Fast serialization: μs vs ms for YAML
- Type-preserving: No type loss in round-trip
- Schema evolution: Backward compatible
- Suitable for high-frequency messaging

**Message Structure:**

```python
@dataclass
class AgentMessage:
    """Binary-safe message for inter-agent communication."""
    
    # Header (metadata)
    message_id: str                    # UUID
    sender_agent_id: str               # Echo, Psychologist, etc.
    recipient_agent_id: str            # Target agent or Polaris
    message_type: str                  # "query_memory", "execute_task", etc.
    timestamp_ns: int                  # Nanosecond precision for ordering
    
    # Routing
    callback_queue: str                # Where to send response
    priority: int                      # 1-10 (5=normal)
    timeout_ms: int                    # Expected response time
    
    # Payload (compressed)
    payload: bytes                     # msgpack-encoded data
    payload_schema_version: str        # For evolution
    
    # Observability hooks
    trace_id: str                      # Distributed tracing
    span_id: str                       # Span within trace
    
    def to_msgpack(self) -> bytes:
        """Serialize to msgpack binary."""
        # msgpack encodes header + payload
        pass
    
    @classmethod
    def from_msgpack(cls, data: bytes) -> 'AgentMessage':
        """Deserialize from msgpack binary."""
        pass
```

#### 2. Converter: Msgpack ↔ YAML (Observability Bridge)

**Purpose:** Transform binary messages into human-readable format for logging/audit without slowing main path.

```python
class MessageConverter:
    """Bidirectional converter for observability."""
    
    @staticmethod
    def msgpack_to_yaml(message: AgentMessage) -> str:
        """Convert binary message to YAML for logging/audit."""
        yaml_dict = {
            "metadata": {
                "message_id": message.message_id,
                "timestamp": datetime.fromtimestamp(message.timestamp_ns / 1e9),
                "sender": message.sender_agent_id,
                "recipient": message.recipient_agent_id,
                "type": message.message_type,
            },
            "routing": {
                "callback_queue": message.callback_queue,
                "priority": message.priority,
                "timeout_ms": message.timeout_ms,
            },
            "tracing": {
                "trace_id": message.trace_id,
                "span_id": message.span_id,
            },
            "payload_summary": {
                "schema_version": message.payload_schema_version,
                "size_bytes": len(message.payload),
                # (decoded payload shown here for specific message types)
            }
        }
        
        return yaml.dump(yaml_dict, default_flow_style=False)
    
    @staticmethod
    def yaml_to_msgpack(yaml_str: str) -> AgentMessage:
        """Reconstruct from YAML (recovery/replay)."""
        data = yaml.safe_load(yaml_str)
        # Reconstruct message object
        pass
```

#### 3. Structlog Observer (Async Logging)

**Key insight:** Logging happens asynchronously, not on critical path.

```python
class StructlogObservationBackend(ObservationBackend):
    """Non-blocking structured logging."""
    
    def __init__(self):
        self.log_queue = asyncio.Queue()
        self.converter = MessageConverter()
    
    async def log_message(self, message: AgentMessage):
        """Queue message for async logging (returns immediately)."""
        # Non-blocking: just enqueue
        await self.log_queue.put(message)
        # Main path continues
    
    async def _background_logger(self):
        """Background task: convert & write logs."""
        while True:
            message = await self.log_queue.get()
            
            # Convert to YAML for audit trail
            yaml_log = self.converter.msgpack_to_yaml(message)
            
            # Write to structlog
            logger.info(
                "agent_message",
                message_id=message.message_id,
                sender=message.sender_agent_id,
                recipient=message.recipient_agent_id,
                type=message.message_type,
                yaml_snapshot=yaml_log,  # Full audit trail
                size_bytes=len(message.payload),
            )
            
            # Optionally write to audit file (YAML)
            self._write_audit_file(message.trace_id, yaml_log)
```

#### 4. Redis Event Bus (Transport)

**Transport layer:** Msgpack binary over Redis Pub/Sub

```python
class RedisEventBus:
    """Fast transport for binary messages."""
    
    async def publish_message(self, message: AgentMessage):
        """Send binary message via Redis."""
        # Serialize to msgpack
        binary_data = message.to_msgpack()
        
        # Route by message type
        channel = f"agents:{message.recipient_agent_id}"
        
        # Send (fast, binary)
        await self.redis.publish(channel, binary_data)
        
        # Log asynchronously (doesn't block send)
        await self.observer.log_message(message)
    
    async def subscribe_queue(self, agent_id: str):
        """Listen for messages for specific agent."""
        channel = f"agents:{agent_id}"
        async with self.redis.pubsub() as pubsub:
            await pubsub.subscribe(channel)
            async for message in pubsub.listen():
                if message["type"] == "message":
                    # Deserialize from msgpack
                    agent_msg = AgentMessage.from_msgpack(
                        message["data"]
                    )
                    yield agent_msg
```

#### 5. Executor Integration (Request Processing)

```python
class ExecutorBackend:
    """Process agent requests from message queue."""
    
    def __init__(self, event_bus: RedisEventBus, task_manager: TaskManager):
        self.event_bus = event_bus
        self.task_manager = task_manager
    
    async def handle_message(self, message: AgentMessage):
        """Handle incoming agent message."""
        
        if message.message_type == "query_memory":
            # Fast path: memory query
            result = self.task_manager.query_memory(**message.payload)
            response = AgentMessage(
                message_id=str(uuid4()),
                sender_agent_id="Substrate",
                recipient_agent_id=message.sender_agent_id,
                message_type="memory_response",
                payload=msgpack.packb(result),
                trace_id=message.trace_id,
            )
            await self.event_bus.publish_message(response)
        
        elif message.message_type == "execute_task":
            # Task execution: may be slower
            task = Task(**message.payload)
            self.task_manager.create_task(task)
            # Acknowledge immediately
            ack = AgentMessage(
                message_id=str(uuid4()),
                sender_agent_id="Substrate",
                recipient_agent_id=message.sender_agent_id,
                message_type="task_acknowledged",
                trace_id=message.trace_id,
            )
            await self.event_bus.publish_message(ack)
```

---

## Performance Characteristics

### Comparison: Direct YAML vs Msgpack + Converter

| Metric | YAML Storage | Msgpack + Converter |
|--------|--------------|-------------------|
| **Serialization** | 5-50ms | <1ms |
| **Payload Size** | 100% | ~70% |
| **I/O Blocking** | Yes (on critical path) | No (async logging) |
| **Auditability** | Native YAML | Converter creates YAML |
| **Observability** | Coupled to storage | Decoupled, async |
| **Memory Queries** | Create task → store → retrieve | Direct message → response |

### Why This Works

1. **Fast path:** Binary msgpack for agent-agent communication (no storage overhead)
2. **Audit trail:** Async conversion to YAML (doesn't block main path)
3. **Observability:** Structlog captures high-frequency events asynchronously
4. **Flexibility:** Converter can format different message types differently
5. **Resilience:** Can replay from YAML if binary transport fails

---

## Implementation Phases

### Phase 1: Foundation (Current - Batch 1)
- Keep YAML for storage (simple, proven)
- Structlog for logging (existing plan)
- No messaging layer yet

### Phase 2: Messaging Layer (Post-MVP)
- Add Redis event bus
- Implement msgpack serialization
- Create converter (YAML → YAML for audit)
- Async structlog observer

### Phase 3: Optimization (Q1 2026)
- Performance tuning (message batching, etc.)
- Distributed tracing integration
- Advanced observability (flame graphs, latency histograms)

---

## Design Principles

1. **Observability First:** Every message must be reconstructible from audit trail
2. **Non-Blocking:** Logging/audit must not slow request processing
3. **Type-Safe:** Msgpack preserves types; no serialization errors
4. **Evolving Schema:** Message format must support agent version changes
5. **Traceable:** Every message tagged with trace_id for distributed tracing

---

## Open Questions (To Resolve in Phase 2)

1. **Message Versioning:** How to handle schema evolution without breaking agents?
2. **Request/Response Correlation:** How to match responses to requests when async?
3. **Message Ordering:** Do we need per-agent FIFO, or is Redis Pub/Sub ordering sufficient?
4. **Backpressure:** What happens when message queue overflows?
5. **Failure Scenarios:** What if agent crashes mid-message? Timeout? Retry?

---

## Related Architecture Decisions

- **Memory Tier (HOT/WARM/COLD):** Msgpack/YAML bridge makes memory requests efficient
- **Agent Coordination:** Inbox/outbox pattern uses this messaging layer
- **Distributed Tracing:** Trace/span IDs enable cross-agent debugging
- **Governance (Psychologist Agent):** Can inspect message audit trail for policy violations

---

## Notes for Implementation

**Key Files to Create:**
- `agent_task_system/messaging/message.py` - AgentMessage dataclass
- `agent_task_system/messaging/serializer.py` - Msgpack encoding/decoding
- `agent_task_system/messaging/converter.py` - Msgpack ↔ YAML bridge
- `agent_task_system/event_bus/redis_bus.py` - Redis transport
- `agent_task_system/observation/async_structlog.py` - Non-blocking logging

**Integration Points:**
- ExecutorBackend calls `event_bus.publish_message()`
- ObservationBackend logs via async queue (never blocks)
- TaskManager routes by message_type
- PolarisServer exposes message trace_id for debugging

**Testing Strategy:**
- Unit tests for serialization round-trips
- Integration tests for message flow (A → B → A)
- Performance tests (message throughput, latency percentiles)
- Chaos tests (dropped messages, network partitions, timeouts)

---

**Recovery Status:** Design documented Dec 20, 2025 for implementation in Phase 2  
**Impact:** Critical for efficient multi-agent communication at scale  
**Complexity:** Medium (but well-understood pattern from distributed systems)

