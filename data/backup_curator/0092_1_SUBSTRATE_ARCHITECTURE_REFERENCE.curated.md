<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/architecture/1_SUBSTRATE_ARCHITECTURE_REFERENCE.md
PROCESSED: 2026-01-17T16:55:23.473461
NOTE: Original source file may no longer exist at this location.
-->

# SUBSTRATE ARCHITECTURE REFERENCE

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), memory/requirements (0.20)

> **TYPE**: ambiguous

# SUBSTRATE ARCHITECTURE REFERENCE
**Consolidated from:** SUBSTRATE_ARCHITECTURE_ROADMAP.md, SUBSTRATE_ARCHITECTURE_EVOLUTION_RESEARCH.md, MESSAGING_LAYER_ARCHITECTURE_NOTES.md, RESOURCE_MANAGEMENT_ARCHITECTURE.md, COMPREHENSIVE_ARCHITECTURE_KNOWLEDGE_BASE.md  
**Date:** December 22, 2025  
**Purpose:** Definitive reference for HaiberDyn substrate and system architecture

---

## EXECUTIVE SUMMARY

The HaiberDyn substrate is a distributed system architecture that provides:

1. **Task Execution** - Asynchronous task queue with model routing (TaskRouter system)
2. **Agent Coordination** - MCP-based inter-agent communication and orchestration
3. **Memory Management** - Persistent knowledge storage with retrieval
4. **Policy Enforcement** - Rules-based execution constraints
5. **Event Streaming** - Event-driven architecture for state synchronization

This document serves as the canonical reference for architectural decisions and evolution roadmap.

---

## PART 1: CORE ARCHITECTURE PRINCIPLES

### 1.1 Design Pillars

**1. Decoupling**
- Components communicate through well-defined interfaces
- No direct shared memory between agents
- Message-based rather than RPC-based where possible
- Enables independent scaling and development

**2. Fault Tolerance**
- All operations are idempotent (safe to replay)
- State persisted to durable storage
- Event sourcing for recovery
- Circuit breakers for cascading failures

**3. Transparency**
- All operations logged for audit
- Request tracing across system
- Metrics and telemetry at every layer
- Human-readable event records

**4. Extensibility**
- Plugin architecture for new policies
- Custom agent types supported
- Storage backends swappable
- Protocol version support for evolution

### 1.2 Critical Constraints

**Latency**: Task execution <5 seconds for interactive work, <4 hours for analytical work  
**Throughput**: Support 50+ concurrent agents without degradation  
**Consistency**: Eventual consistency acceptable; strict serializability only where required  
**Storage**: All agent state must be recoverable from event log  
**Scalability**: Single machine deployment starting point; distributed deployment planned

---

## PART 2: MEMORY ARCHITECTURE

### 2.1 Memory Model

**Three-Tier Memory Structure:**

```
┌─────────────────────────────────────────────────────────┐
│ WORKING MEMORY (Transient)                              │
│ ├─ Agent session context (2-4 hour retention)           │
│ ├─ Active task state                                     │
│ ├─ In-flight messages                                    │
│ └─ Cached computations                                   │
│ Storage: Redis / In-process dict                        │
│ TTL: 2 hours default                                    │
└─────────────────────────────────────────────────────────┘
         ↓ (Checkpoint)
┌─────────────────────────────────────────────────────────┐
│ PERSISTENT MEMORY (Durable)                             │
│ ├─ Agent knowledge base                                  │
│ ├─ Task history and results                              │
│ ├─ User preferences and settings                         │
│ ├─ Model conversation history (last N turns)             │
│ └─ Policies and constraints                              │
│ Storage: SQLite / PostgreSQL                            │
│ TTL: Until explicitly deleted (years)                   │
└─────────────────────────────────────────────────────────┘
         ↓ (Archive)
┌─────────────────────────────────────────────────────────┐
│ ARCHIVE MEMORY (Historical)                             │
│ ├─ All completed tasks and results                       │
│ ├─ All agent interactions (for analysis)                 │
│ ├─ Decision logs and rationale                           │
│ └─ Metrics and performance data                          │
│ Storage: S3 / Cloud object store                        │
│ TTL: Indefinite (accessible but requires loading)       │
└─────────────────────────────────────────────────────────┘
```

### 2.2 Memory Operations

**Read Pattern:**
```
Agent requests knowledge
  ↓
Check working memory (cache miss?)
  ↓
Check persistent memory (retrieved + cached)
  ↓
Return to agent
  ↓
Record read operation for telemetry
```

**Write Pattern:**
```
Agent writes state
  ↓
Update working memory immediately
  ↓
Queue write to persistent memory
  ↓
Background: Flush to durable storage every 60 seconds
  ↓
Background: Archive old entries after 30 days
```

**Retrieval Pattern:**
```
Agent needs "historical knowledge about topic X"
  ↓
Query persistent memory index
  ↓
If recent: return from cache
  ↓
If historical: load from archive
  ↓
Rebuild working memory context
  ↓
Return to agent
```

### 2.3 Memory Consistency Guarantees

- **Working Memory**: Consistent within single agent process
- **Persistent Memory**: Eventual consistency (writes propagate <100ms)
- **Archive Memory**: Strong consistency (immutable once archived)

---

## PART 3: AGENT COMMUNICATION

### 3.1 Message Protocol

**Base Message Format:**
```json
{
  "message_id": "MSG-20251222-001",
  "timestamp": "2025-12-22T15:30:00Z",
  "sender": {
    "agent_id": "AGENT-assessment-001",
    "agent_type": "assessment-analyzer",
    "capability": "code-analysis"
  },
  "recipient": {
    "agent_id": "AGENT-qa-001",
    "agent_type": "qa-reviewer"
  },
  "message_type": "request|response|event|broadcast",
  "payload": {
    "action": "analyze_code",
    "parameters": { /* task-specific */ },
    "priority": "high|normal|low",
    "deadline": "2025-12-22T16:30:00Z"
  },
  "routing": {
    "path": ["AGENT-assessment-001", "TASKROUTER", "AGENT-qa-001"],
    "ttl": 3600,
    "retry_count": 0
  },
  "metadata": {
    "request_id": "REQ-task-1247",
    "correlation_id": "CORR-order-5831",
    "trace_id": "TRACE-abc123"
  }
}
```

### 3.2 Communication Patterns

**Request-Response:**
```
Agent A: "Get assessment report for repo X"
         ↓ (MCP message, waits for response)
Agent B: Process request (30 min - 4 hours)
         ↓
Agent B: "Report ready, URL: s3://..."
         ↓
Agent A: Receives response, continues
```

**Publish-Subscribe (Events):**
```
Agent A: Publishes event "task-completed"
         ↓ (broadcasts to all subscribed agents)
Agent B, C, D: All receive notification
         ↓
Each agent decides whether to act on event
```

**One-Way Messages:**
```
Agent A: "Log this metric to telemetry"
         ↓ (fire and forget, no wait for response)
Telemetry: Receives and logs
```

### 3.3 Agent Discovery

Agents register themselves on startup:
```
Agent: POST /registry/register
{
  "agent_id": "AGENT-assessment-001",
  "agent_type": "assessment-analyzer",
  "capabilities": ["code-analysis", "security-review", "performance-analysis"],
  "endpoints": {
    "rpc": "http://localhost:5000",
    "events": "ws://localhost:8000/events"
  },
  "health_check": "http://localhost:5000/health",
  "ttl": 300
}
```

Agents poll registry to discover others:
```
Agent: GET /registry/agents?capability=code-analysis
Response:
{
  "agents": [
    {
      "agent_id": "AGENT-assessment-001",
      "endpoints": {...},
      "last_seen": "2025-12-22T15:30:00Z"
    }
  ]
}
```

---

## PART 4: POLICY SYSTEM

### 4.1 Policy Model

Policies are declarative rules that constrain execution:

**Policy Structure:**
```json
{
  "policy_id": "POLICY-cost-limit-high",
  "name": "Cost Limit - High Priority Tasks",
  "scope": "task",
  "conditions": {
    "task.priority": "high",
    "task.estimated_cost": { "$gt": 10.00 }
  },
  "actions": {
    "enforcement": "require-approval",
    "approval_group": "finance",
    "timeout": 3600
  },
  "exceptions": [
    {
      "user_id": "david",
      "valid_until": "2026-12-31"
    }
  ],
  "audit": {
    "created_by": "system",
    "created_at": "2025-12-20T00:00:00Z",
    "last_modified": "2025-12-22T00:00:00Z"
  }
}
```

### 4.2 Policy Evaluation

When a task reaches execution:

```
1. Load all policies applicable to task
   ├─ Policies matching task type
   ├─ Policies matching user
   ├─ Policies matching priority
   └─ Policies matching cost range

2. Evaluate conditions for each policy
   ├─ Check if conditions match task properties
   ├─ If matched: apply actions
   └─ Track which policies fired

3. Resolve conflicts if multiple policies apply
   ├─ Priority-based resolution (higher priority first)
   ├─ Most specific policy wins
   └─ Explicit denials override approvals

4. Execute actions
   ├─ Enforcement: require-approval → hold task, notify approver
   ├─ Enforcement: audit-log → log action for later review
   ├─ Enforcement: auto-reject → deny execution

5. Record policy evaluation
   ├─ Which policies evaluated
   ├─ Which policies fired
   ├─ Final enforcement action
   └─ Store in audit log
```

### 4.3 Built-In Policies

**Cost Control Policies:**
- Require approval for tasks > $50 estimated cost
- Require David's approval for tasks > $500
- Block tasks exceeding $2000 without CFO approval

**Security Policies:**
- Require encryption for PII data access
- Require audit log for sensitive operations
- Block execution outside business hours for admin tasks

**Quality Policies:**
- Require test coverage > 80% for code tasks
- Require peer review for security changes
- Require Dave's approval before production deployment

**Resource Policies:**
- Limit concurrent tasks per agent (max 5)
- Limit daily token usage per product ($500/day)
- Limit queue depth (max 20 pending)

---

## PART 5: EVENT ARCHITECTURE

### 5.1 Event Model

All state changes emit events for auditability and recovery:

**Event Structure:**
```json
{
  "event_id": "EVT-task-1247-complete",
  "timestamp": "2025-12-22T15:30:00Z",
  "event_type": "task.completed",
  "aggregate_id": "TASK-ASSESS-1247",
  "aggregate_type": "task",
  "version": 12,
  "actor": {
    "agent_id": "AGENT-assessment-001",
    "user_id": null
  },
  "data": {
    "status": "success",
    "duration_seconds": 7200,
    "token_count": 13450,
    "cost": "$1.20"
  },
  "metadata": {
    "request_id": "REQ-task-1247",
    "correlation_id": "CORR-order-5831",
    "source": "agent-execution"
  }
}
```

### 5.2 Event Types

**Task Events:**
- `task.created` - Task queued for execution
- `task.claimed` - Agent claimed task
- `task.started` - Agent started execution
- `task.progress` - Progress update during execution
- `task.completed` - Task finished successfully
- `task.failed` - Task execution failed
- `task.blocked` - Task needs human decision
- `task.cancelled` - Task was cancelled

**Agent Events:**
- `agent.registered` - Agent came online
- `agent.healthy` - Health check passed
- `agent.degraded` - Performance degradation detected
- `agent.offline` - Agent went offline
- `agent.error` - Agent error occurred

**Policy Events:**
- `policy.evaluated` - Policy checked against task
- `policy.applied` - Policy action enforced
- `policy.conflict` - Multiple policies conflict detected

**System Events:**
- `system.alert` - Critical system issue
- `system.metric` - Telemetry data point
- `system.configuration_changed` - Config updated

### 5.3 Event Sourcing

All state can be reconstructed from event log:

```
Step 1: Load all events for aggregate (e.g., TASK-ASSESS-1247)
Step 2: Apply events in order to reconstruct current state
Step 3: Result: exact current state without separate storage

Example:
  Event 1: task.created (status=queued, priority=high)
  Event 2: task.claimed (agent=AGENT-001, timestamp=T1)
  Event 3: task.started (timestamp=T2)
  Event 4: task.progress (progress=50%, current_stage=analysis)
  Event 5: task.completed (status=success, result=...)
  
Result: TASK-ASSESS-1247 current state = success, completed at T5
```

---

## PART 6: DEPLOYMENT ARCHITECTURE

### 6.1 Single-Machine Deployment (Current)

```
┌─────────────────────────────────────────────────────┐
│ Host Machine (David's Laptop / Jetson Xavier NX)   │
│                                                     │
│ ┌──────────────────────────────────────────────┐  │
│ │ Discord Bot (Python discord.py)              │  │
│ │ ├─ Listens for commands in Discord servers  │  │
│ │ ├─ Queues tasks to MCP server               │  │
│ │ └─ Delivers results via DMs                 │  │
│ └──────────────────────────────────────────────┘  │
│                ↓                                   │
│ ┌──────────────────────────────────────────────┐  │
│ │ MCP Task Queue Server (Python)               │  │
│ │ ├─ REST API on port 5000                    │  │
│ │ ├─ Task router with model validation        │  │
│ │ ├─ SQLite task storage                      │  │
│ │ └─ WebSocket for real-time updates          │  │
│ └──────────────────────────────────────────────┘  │
│                ↓                                   │
│ ┌──────────────────────────────────────────────┐  │
│ │ Storage Layer                                │  │
│ │ ├─ SQLite (task state, memory)              │  │
│ │ ├─ Redis (cache layer)                      │  │
│ │ └─ Local filesystem (temp artifacts)        │  │
│ └──────────────────────────────────────────────┘  │
│                ↓                                   │
│ ┌──────────────────────────────────────────────┐  │
│ │ External Services (API calls)                │  │
│ │ ├─ Claude API (GPT-4 execution)             │  │
│ │ ├─ GitHub API (code analysis)               │  │
│ │ └─ Stripe API (payment processing)          │  │
│ └──────────────────────────────────────────────┘  │
│                                                     │
└─────────────────────────────────────────────────────┘


<!-- BLOCK_SEPARATOR -->

# 6.1 Single-Machine Deployment (Current)

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), logic_flows/requirements (0.20)

> **TYPE**: ambiguous

```

### 6.2 Multi-Machine Deployment (Future)

```
┌─────────────────────────────────────────────────────────┐
│ Load Balancer (Traefik)                                 │
│ ├─ Routes Discord requests                              │
│ └─ Distributes across bot instances                     │
└─────────────────────────────────────────────────────────┘
    ↓              ↓              ↓
  Bot-1          Bot-2          Bot-3
(Discord.py)   (Discord.py)   (Discord.py)
    │              │              │
    └──────────────┼──────────────┘
                   ↓
┌─────────────────────────────────────────────────────────┐
│ Task Queue Cluster (PostgreSQL-backed)                  │
│ ├─ Primary (write operations)                           │
│ ├─ Replica 1 (read operations, failover)               │
│ └─ Replica 2 (read operations, failover)               │
└─────────────────────────────────────────────────────────┘
    ↓              ↓              ↓
  Agent-1        Agent-2        Agent-N
(Executor)     (Executor)     (Executor)
    │              │              │
    └──────────────┼──────────────┘
                   ↓
┌─────────────────────────────────────────────────────────┐
│ Cache Layer (Redis Cluster)                             │
│ ├─ Task cache                                           │
│ ├─ Agent registry                                       │
│ └─ Knowledge cache                                      │
└─────────────────────────────────────────────────────────┘
```

---

## PART 7: ARCHITECTURAL EVOLUTION

### Phase 1: Foundation ✅ (COMPLETE)
- ✅ Core substrate data structures defined
- ✅ Task queue API implemented
- ✅ Agent registry operational
- ✅ Basic memory model working
- ✅ Event logging in place

### Phase 2: Integration (CURRENT)
- 🟡 Memory model refinement
- 🟡 Agent discovery optimization
- 🟡 Message routing patterns
- 🟡 Subscribe patterns

### Phase 3: Policies (PLANNED)
- ⬜ Policy evaluator implementation
- ⬜ Conflict resolution engine
- ⬜ Policy audit system
- ⬜ Dynamic policy updates

### Phase 4: Persistence (PLANNED)
- ⬜ Event store optimization
- ⬜ Snapshot mechanism
- ⬜ Recovery procedures
- ⬜ Historical queries

### Phase 5: Optimization (PLANNED)
- ⬜ Performance profiling
- ⬜ Caching strategies
- ⬜ Connection pooling
- ⬜ Distributed deployment

---

## PART 8: KEY ARCHITECTURAL DECISIONS

### Decision 1: Message-Based Over RPC
**Choice:** Message-based async communication  
**Rationale:** Decouples agents, enables easy scaling, tolerates latency  
**Trade-off:** More complex debugging; eventual consistency

### Decision 2: Event Sourcing for State
**Choice:** All state changes emit events; reconstructable from log  
**Rationale:** Perfect audit trail, easy recovery, temporal queries  
**Trade-off:** More storage, replay performance

### Decision 3: Three-Tier Memory
**Choice:** Working → Persistent → Archive  
**Rationale:** Balances speed (working), durability (persistent), and history (archive)  
**Trade-off:** Complexity in memory management

### Decision 4: Declarative Policies
**Choice:** Policies as JSON documents, evaluated at runtime  
**Rationale:** No code changes for policy updates, clear audit trail  
**Trade-off:** Less flexible than code-based constraints

### Decision 5: Single-Machine → Multi-Machine Path
**Choice:** Start single-machine, scale to distributed  
**Rationale:** Simple to operate initially, proven patterns for scaling  
**Trade-off:** Rearchitecture required for distributed deployment

---

## IMPLEMENTATION ROADMAP

### Q1 2026: Foundation Consolidation
- Finalize memory model implementation
- Complete agent communication testing
- Document all API contracts
- Create operations runbook

### Q2 2026: Policy System
- Implement policy evaluator
- Create built-in policies
- Add policy conflict detection
- Enable policy hot-reloading

### Q3 2026: Scaling Preparation
- Performance profiling
- Identify bottlenecks
- Design caching strategies
- Plan distributed deployment

### Q4 2026: Distributed Deployment
- Migrate to PostgreSQL
- Implement distributed queue
- Set up Redis cluster
- Load testing at scale

---

## GLOSSARY

**Agent** - Autonomous execution entity (AI model, service, or bot)  
**Task** - Unit of work queued for execution  
**Policy** - Declarative rule constraining execution  
**Event** - Immutable record of state change  
**Memory** - Persistent knowledge storage (working, persistent, archive)  
**Message** - Data structure for inter-agent communication  
**Substrate** - The underlying infrastructure providing these capabilities  

---

## Next Steps

See Phase 3 Substrate Architecture Design (coming next) for detailed implementation specs.

