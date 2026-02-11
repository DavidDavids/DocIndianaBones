<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/SUBSTRATE_ARCHITECTURE_EVOLUTION_RESEARCH.md
PROCESSED: 2026-01-17T04:30:17.345162
NOTE: Original source file may no longer exist at this location.
-->

# HaiberDyn Substrate Architecture Evolution: Research Summary

> **TAGS**: technical_architecture/architecture (1.00), ai_compatibility/implementation (0.70), state_management/requirements (0.60)

> **TYPE**: ambiguous

# HaiberDyn Substrate Architecture Evolution: Research Summary

**Date:** December 21, 2025  
**Status:** Comprehensive factual research completed  
**Focus:** Evolution from echo_agent/echo_memory/echo_scheduler to Substrate architecture  

---

## EXECUTIVE SUMMARY

HaiberDyn has evolved from a **simple three-component echo system** (echo_agent, echo_memory, echo_scheduler) into a sophisticated **Substrate platform** with capability-based permissions, modular task management, and comprehensive governance. The migration is **in-progress**, with old working code still in place while new architecture is being established.

### Key Finding
- **Old code location:** `/HaiberDyn_Substrate/` (contains full working implementations)
- **New code location:** `/HaiberDyn/Substrate/` (structured but sparse, being built out)
- **Status:** Dual-system state - old location remains production-ready while migration proceeds


<!-- BLOCK_SEPARATOR -->

# PART 1: OLD ARCHITECTURE (echo_agent, echo_memory, echo_scheduler)

## 1.1 Three-Component Design

### echo_agent (Orchestration + Execution)
**Purpose:** Main autonomous agent that coordinates tasks and delegates work

**Key Responsibilities:**
- Continuous autonomy loop (60-second iterations)
- Task assignment to worker agents
- Tool scheduling and management (Tool Shed pattern)
- Resource constraint checking
- Context health monitoring
- Model selection and routing

**Implementation Details:**
- Main entry point: `HaiberDyn_Substrate/echo_agent/echo.py` (~600 lines)
- HTTP client for memory interaction: `memory_http_client.py`
- Ollama model integration
- CLI argument parser for business_id, role parameters
- Fleet resource management with CPU throttling

**Autonomy Loop Components:**
```
Every 60 seconds:
├─ assign_tools_for_task() - Determine which tools needed
├─ monitor_tool_usage_and_detect_hung_agents() - Check health
├─ monitor_context_health() - Multi-layer health checks
├─ _refresh_context_from_memory() - Load state from memory
└─ Resource constraint validation
```

**Internal Agents (in echo_agent):**
- **Psychologist Agent** (`psychologist_agent.py`, ~600 lines)
  - Governance enforcement across all agents
  - Drift detection and hallucination pattern analysis
  - Behavioral anomaly monitoring
  - System consistency verification
  
- **Context Health Monitor** (`context_health.py`, ~400 lines)
  - Layer 1: Self (Echo's own state)
  - Layer 2: Internal (system-wide state)
  - Layer 3: External (model/tool quality)

### echo_memory (Persistent Storage + Search)
**Purpose:** Distributed memory system with semantic search and access control

**Storage Architecture:**
- **Primary:** JSON-based key-value store
- **Indexing:** Whoosh full-text search engine
- **Pattern Matching:** 127+ natural language patterns
- **File Storage:** Hybrid JSON + file-based uploads
- **Access Control:** Three-tier authentication (admin > agent > public)

**API Surface (FastAPI on port 7700/9000):**
```
POST   /api/v1/store      - Save memory (key-value pairs)
POST   /api/v1/load       - Retrieve memory by key
POST   /api/v1/search     - Full-text semantic search
POST   /api/v1/delete     - Remove memory entry
GET    /api/v1/list       - List all keys (with filtering)
GET    /api/v1/stats      - Memory statistics
GET    /api/v1/agents     - List registered agents
POST   /api/v1/agents     - Register new agent
```

**Data Model:**
```
memory.json structure:
{
  "data": {
    "namespace:key": {
      "value": any,
      "created_at": timestamp,
      "agent_id": string,
      "permissions": string
    }
  }
}
```

**Features Delivered:**
- Agent-scoped memory isolation
- Grounding memories (immutable agent rules)
- Natural language search with 127+ patterns
- Backup/restore with tar.gz compression
- Multiple backup versions (timestamped)

### echo_scheduler (NOT FOUND - needs clarification)
**Status:** ⚠️ Referenced but **no implementation discovered**

**What documentation claims:**
- "Task scheduling system"
- "Cron-like advanced scheduling"
- Mentioned in roadmap but never built

**What actually exists:**
- Task assignment in echo_agent autonomy loop
- Resource monitoring with time-based intervals (10s/60s)
- No separate scheduler service found

**Hypothesis:** echo_scheduler was either:
1. Planned but never implemented
2. Replaced by task_system in agent_task_system
3. Functionality absorbed into Echo's autonomy loop

---

## 1.2 Old Architecture Stack

```
┌─────────────────────────────────────────────────────┐
│              USER/EXTERNAL INTERFACE                │
│                                                      │
│         Echo Admin UI (Flask, port 5000/5702)      │
│    • Agent dashboard (Ollama model selector)        │
│    • Memory browser (namespace/type filtering)      │
│    • Backup/restore UI                              │
│    • Stack operations + health monitoring           │
└─────────────────────────────────────────────────────┘
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
        ▼                 ▼                 ▼
┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐
│   Echo Agent     │ │  Echo Memory     │ │  Agent Fleet     │
│  (FastAPI 7701) │ │ (FastAPI 7700)   │ │  (Ollama 11434) │
│                  │ │                  │ │                  │
│ Orchestration    │ │ Persistence      │ │ LLM execution    │
│ • Autonomy loop  │ │ • JSON storage   │ │ • Model pool     │
│ • Task mgmt      │ │ • Whoosh search  │ │ • Inference      │
│ • Tool Shed      │ │ • Backups        │ │ • Memory client  │
│ • Governance     │ │ • Access control │ │ • Resource mgmt  │
└──────────────────┘ └──────────────────┘ └──────────────────┘
```

---

## 1.3 Old Architecture Characteristics

### ✅ Strengths
- **Simple & operational:** 3 clear services working together
- **Autonomous execution:** Echo loop runs 24/7 without intervention
- **Memory persistence:** JSON + Whoosh search proven at scale
- **Governance built-in:** Psychologist agent monitors all activity
- **Resource conscious:** CPU throttling, memory quotas, circuit breakers
- **Multi-model support:** Dynamic model selection based on task type
- **Backup capability:** Multiple versioned backups of memory

### ⚠️ Limitations
- **No formal permission model:** Binary role checks only
- **Single Echo instance:** No multi-agent orchestration layer
- **Scheduler missing:** No scheduled task support (only reactive)
- **Task system basic:** Simple in-memory task tracking
- **No observability API:** Limited visibility into task execution
- **Monolithic governance:** Psychologist agent single point of evaluation
- **No task storage:** Tasks not persisted across restarts
- **Direct API coupling:** Admin directly proxies to Agent/Memory

---

## 1.4 Data Persistence in Old System

### Storage Mechanism
```
JSON-based persistence:
├─ Primary file: memory.json (key-value pairs)
├─ Search index: Whoosh full-text index
├─ File uploads: Hybrid storage (JSON metadata + file blobs)
└─ Backups: tar.gz archives with timestamp (multiple versions)

Location: HaiberDyn_Substrate/echo_memory/memory/
├─ memory.json
├─ memory_config.json
└─ backups/
    ├─ echo_memory_backup_20251216_131637.tar.gz
    ├─ echo_memory_backup_20251216_140117.tar.gz
    └─ [9+ more timestamped backups]
```

### No Database
- ❌ NOT using SQLite
- ❌ NOT using PostgreSQL
- ❌ NOT using MongoDB
- ✅ Pure JSON files + Whoosh search indexes

### Backup Strategy
- **Mechanism:** tar.gz compression of entire memory directory
- **Frequency:** Manual (bash scripts available)
- **Recovery:** Extract tar.gz back to memory/
- **Limitation:** No point-in-time recovery, no ACID transactions


<!-- BLOCK_SEPARATOR -->

# PART 2: NEW ARCHITECTURE (Substrate)

## 2.1 Substrate Vision & Intent

**New Location:** `/HaiberDyn/Substrate/`

**Design Philosophy:**
> "A self-modifying substrate where agents understand and improve their own architecture"

**Key Principles:**
1. **Modular components:** Memory, Agent, ToolShed, agent_task_system
2. **Capability-based permissions:** Composable tags instead of roles
3. **Governed execution:** Approval workflows for sensitive operations
4. **Scalable task system:** Formal task model with full persistence
5. **Observability:** Structured logging with multiple backends
6. **Cloud integration:** Multi-tier storage (local→hot→cold→cloud)

---

## 2.2 Substrate Components

### ToolShed (Capability-Based Permission System)
**Location:** `/HaiberDyn/Substrate/ToolShed/`

**What It Is:**
A comprehensive tool framework with 24 production tools organized by capability tags

**Architecture:**
```python
Tool(
    name="web_search",
    implementation=async_func,
    base_tags={SAFE, PUBLIC, SANDBOXED},
    elevation_tags={WEB_ACCESS, RATE_LIMITED},
    forbidden_tags=None
)

AgentInstance(
    agent_id="researcher-001",
    base_capabilities={SAFE, PUBLIC, MEMORY, NETWORK},
    requested_capabilities={WEB_ACCESS},  # elevation
    blocked_capabilities=None
)
```

**Permission Check (3-line logic):**
```python
def can_execute(tool: Tool, agent: AgentInstance) -> bool:
    agent_caps = agent.base_capabilities | (agent.requested_capabilities or set())
    if not (tool.base_tags <= agent_caps): return False
    if tool.elevation_tags and not (tool.elevation_tags <= agent_caps): return False
    if tool.forbidden_tags and (tool.forbidden_tags & agent_caps): return False
    return True
```

**24 Tools Implemented:**
```
Memory (5):         search_internal, search_external, query_memory, 
                    store_memory, upload_document
Task (4):           create_task, get_task_status, update_task, list_tasks
Research (3):       web_search, web_fetch, summarize_text
Code (5):           read_file, write_file, execute_command, 
                    git_operations, search_codebase
Governance (5):     analyze_behavior, check_consistency, 
                    verify_constraints, resolve_conflict, log_event
Planning (2):       estimate_effort, identify_dependencies
Voice (2):          transcribe_speech, synthesize_speech
State (1):          get_agent_state
```

**23 Capability Tags:**
- Safety: `SAFE`, `UNSAFE`, `SANDBOXED`, `DESTRUCTIVE`
- Access: `PUBLIC`, `INTERNAL`, `RESTRICTED`
- Domain: `MEMORY_ACCESS`, `TASK_MANAGEMENT`, `WEB_RESEARCH`, `CODE_EXECUTION`, `GOVERNANCE`
- Capability: `EXECUTE_READS`, `EXECUTE_WRITES`, `EXECUTE_SYSTEM`, `ANALYZE_BEHAVIOR`
- Polylingustics: `POLYLINGUSTICS_LISTEN`, `POLYLINGUSTICS_SPEECH`
- Elevation: `ELEVATION_REQUIRED`, `ADMIN`

**8 Agent Types Mapped:**
```
Governance Layer:   Psychologist, Consensus
Strategic Layer:    Iris
Coordination Layer: Echo
Execution Layer:    Task, Researcher, Coder, Planner
```

**Status:** ✅ PHASE A COMPLETE (700+ lines code, 3000+ lines docs)

### agent_task_system (Formal Task Management)
**Location:** `/HaiberDyn/Substrate/agent_task_system/`

**What It Is:**
A production task system with formal data model, multiple storage backends, and structured observation

**Task Model:**
```python
@dataclass
class Task:
    id: str
    title: str
    status: TaskStatus  # NOT_STARTED, IN_PROGRESS, COMPLETED, BLOCKED, FAILED
    created_at: Optional[str]
    started_at: Optional[str]
    ended_at: Optional[str]
    duration_minutes: Optional[float]
    files_created: int
    files_modified: int
    tests_passed: int
    tests_failed: int
    code_quality_score: Optional[float]
    execution: Dict          # Task-specific execution details
    budgets: Dict           # Resource budgets (tokens, time, money)
    dependencies: Dict      # Task dependencies
    completion: Dict        # Success criteria tracking
    observability: Dict     # Logging/tracing info
    swarm: Dict            # Multi-agent coordination
    agent_state: Dict      # Agent state snapshots
    quality: Dict          # QA metrics
    substrate_integration: Dict  # Substrate-specific metadata
```

**Storage Backends (Pluggable):**
```
StorageBackend (ABC)
├─ MemoryBackend     - In-memory (ephemeral)
├─ YAMLBackend       - YAML files (persistent)
└─ [Planned] DatabaseBackend - SQL database
```

**Observation System:**
```
observation/
├─ structlog_backend.py - Structured logging with context
└─ [Planned] multiple output formats
```

**Current Implementation:**
- Base abstract interface: `storage/base.py` (StorageBackend ABC)
- Memory backend: `storage/memory.py` (in-memory storage)
- YAML backend: `storage/yaml_backend.py` (file-based)
- Task manager: `task_manager.py` (orchestration)
- Messaging: `messaging.py` (YAML-serialized messages)
- API: `api.py` (FastAPI endpoints)

**Status:** ⚠️ IN PROGRESS - Core model defined, backends started, full integration incomplete

### Memory (New Layer)
**Location:** `/HaiberDyn/Substrate/Memory/`

**What It Is:**
Next-generation memory system with containerized deployment

**Current State:**
```
Memory/
├─ Dockerfile        - Multi-stage Alpine Linux build
├─ requirements.txt  - FastAPI, Uvicorn, Pydantic (minimal)
├─ app/
│   ├─ __init__.py   - Empty (structure only)
│   └─ [main.py not yet visible]
└─ healthcheck       - Curl-based health at /api/v1/health
```

**Integration with old echo_memory:**
- Status: **Not yet migrated**
- Old location: `HaiberDyn_Substrate/echo_memory/`
- Plans: Move functionality + enhance with Substrate patterns

**Status:** ⚠️ SKELETON ONLY - Framework present, implementation incomplete

---

## 2.3 ToolShed Extended Features (Phases B & C)

### Phase B: Approval Workflows (✅ COMPLETE)
**Files:** `approval.py`, test_approval.py

**Components:**
```
ApprovalQueue      - Queue elevation requests
AuditLog           - Audit trail of all events
TimeoutManager     - Time-limited grants with auto-expiration
ApprovalPolicy     - Auto-approve safe operations
```

**Features:**
- Elevation request → Queue → Human review → Timeout management
- Complete audit trail with timestamps
- Automatic expiration of granted capabilities
- "Safe by default" approval for SAFE+LOGGED operations

**Status:** ✅ PHASE B COMPLETE (600+ lines, 10 tests passing)



<!-- BLOCK_SEPARATOR -->

# Phase C: IoC/DI Architecture (✅ COMPLETE)

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), security/governance (0.20)

> **TYPE**: ambiguous

### Phase C: IoC/DI Architecture (✅ COMPLETE)
**Files:** `architecture.py`

**Components:**
```
DependencyContainer    - Central agent factory with tool injection
InjectedAgent          - Agent with pre-loaded tools
Multi-Agent Scenarios  - Workflow templates
```

**Features:**
- Create agents with correct tools injected
- Tool availability reports per agent
- Delegation chain creation (5+ agent coordination)
- Permission validation
- System state monitoring

**Status:** ✅ PHASE C COMPLETE (500+ lines, full test coverage)

---

## 2.4 Substrate Architecture Diagram

```
┌────────────────────────────────────────────────────────────────┐
│                    HaiberDyn Substrate                         │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │         Phase C: IoC/DI Architecture                     │ │
│  │  • DependencyContainer (agent factory)                  │ │
│  │  • InjectedAgent (tool pre-loading)                     │ │
│  │  • Multi-agent coordination scenarios                   │ │
│  └─────────────────────────────────────────────────────────┘ │
│                         │                                      │
│  ┌──────────────────────┼──────────────────────┐              │
│  ▼                      ▼                      ▼              │
│  ┌──────────────┐  ┌──────────────┐  ┌─────────────────┐    │
│  │  ToolShed    │  │ agent_task   │  │     Memory      │    │
│  │              │  │   _system    │  │                 │    │
│  │ 24 Tools     │  │              │  │ New layer being │    │
│  │ 23 Tags      │  │ Task model   │  │ built out       │    │
│  │ Phase A,B,C  │  │ Storage BE   │  │                 │    │
│  └──────────────┘  │ Observation  │  └─────────────────┘    │
│                    │ API layer    │                          │
│                    └──────────────┘                          │
│                                                                │
└────────────────────────────────────────────────────────────────┘
              │
              ▼
    ┌──────────────────────────┐
    │  Unified HTTP API        │
    │  (TBD: Admin gateway      │
    │   or new endpoint layer)  │
    └──────────────────────────┘
```


<!-- BLOCK_SEPARATOR -->

# PART 3: KEY STRUCTURAL CHANGES

## 3.1 Permission Model Evolution

### OLD: Binary Roles
```
Echo: "I am Echo"
Allowed: execute_any_tool (no restrictions)

Task Agent: "I am a task worker"
Allowed: limited tools only

Result: Hard to add nuanced permissions, no composability
```

### NEW: Capability Tags
```
Echo: base_capabilities={INTERNAL, SAFE, MEMORY, EXECUTION, LOGGED}
      requested_capabilities={GOVERNANCE}
Allowed: Tools where base_tags ⊆ capabilities

Task Agent: base_capabilities={PUBLIC, SAFE, SANDBOXED, MEMORY}
Allowed: Tools where base_tags ⊆ capabilities, elevation_tags request approval

Result: Composable, extensible, auditatable, granular control
```

**Benefits:**
- ✅ Add new tags without code changes
- ✅ Combine tags naturally
- ✅ Every access traceable to tags
- ✅ Stage implementation (simple now, complex later)

---

## 3.2 Task Management Evolution

### OLD: In-Memory Task Tracking
```
echo.py maintains:
  current_tasks = []        # Python list
  task_assignments = {}     # Python dict

Result: 
  • Lost on restart
  • No persistence
  • No recovery
  • Difficult to audit
```

### NEW: Formal Task System
```
Task model with:
  ✅ Persistent storage (YAML/database)
  ✅ Multiple backends (memory, YAML, database)
  ✅ Full lifecycle tracking
  ✅ Rich metadata (budgets, dependencies, quality)
  ✅ Observability integration
  ✅ Structured logging

Result:
  • Survive restarts
  • Full audit trail
  • Complex workflows
  • Integration with governance
```

---

## 3.3 Storage Architecture Evolution

### OLD: Single JSON File
```
echo_memory/memory/
└─ memory.json          (all data in one file)

Access:
  Agent writes to file
  File locked during write
  Whoosh indexes everything

Issues:
  • No ACID transactions
  • No point-in-time recovery
  • Full file rewrites
  • Search index can become stale
```

### NEW: Multi-Tier Storage (PLANNED)
```
Tier 0 (HOT):    In-memory cache (fast access)
  ↓
Tier 1 (WARM):   Local JSON/YAML files (persistent)
  ↓
Tier 2 (COLD):   Compressed archives (long-term)
  ↓
Tier 3 (ARCHIVE): Cloud storage (OneDrive/Google Drive)

Features:
  ✅ Graduated retention
  ✅ Transparent tiering
  ✅ Recovery from any tier
  ✅ Encryption in transit/rest
```

---

## 3.4 API Design Evolution

### OLD: Multiple Entry Points
```
External clients had to know about:
  • Admin (Flask) - proxy layer
  • Agent API (FastAPI 7701)
  • Memory API (FastAPI 7700)
  • Admin could proxy to both

Result: Confusing routing, no clear interface
```

### NEW: Unified Entry Point (INTENDED)
```
Single HTTP entry point:
  /api/v1/agents       → Agent operations
  /api/v1/memory/*     → Memory operations
  /api/v1/tasks/*      → Task management
  /api/v1/tools/*      → Tool execution
  /api/v1/admin/*      → System administration

Authentication layer enforces capability tags
```

**Status:** ⚠️ Design clear, implementation in `HaiberDyn/Substrate/` pending


<!-- BLOCK_SEPARATOR -->

# PART 4: PERSISTENCE & RECOVERY

## 4.1 Current Backup Strategy (OLD SYSTEM)

### Manual tar.gz Backups
```
Location: HaiberDyn_Substrate/echo_memory/backups/
Format:   echo_memory_backup_YYYYMMDD_HHMMSS.tar.gz
Contains: Entire memory/ directory (all JSON + indexes)
Count:    10+ timestamped versions kept

Script-based:
  bash create_backup.sh
  bash restore_backup.sh
```

### Recovery Procedure
```
1. List available backups
2. Select tar.gz file
3. Extract to memory/
4. Restart echo_memory service
5. Manual verification needed
```

### Limitations
- ❌ No automation (manual trigger required)
- ❌ No incremental backups (full copy every time)
- ❌ No rollback points (can't restore to middle of day)
- ❌ No cloud backup (stays local only)
- ❌ No encryption (plain text on disk)
- ❌ No ACID guarantees (middle of write = corruption risk)

---

## 4.2 Planned Backup Strategy (NEW SYSTEM)

### Phase 1: Local Persistent Storage (PLANNED)
```
Directory: /HaiberDyn/Operational_Data/polaris/
  ├─ batch_definitions/     (task batch YAML/MD)
  ├─ conversions/           (Polaris output)
  └─ cache/                 (working files)

Requirement: Mount persistence verification
  □ Confirm /mnt/c/HaiberDyn-Local/ survives reboot
  □ Document in configuration
```

**Status:** ⏳ Waiting for approval before implementation

### Phase 2: Confetti Key Management (PLANNED)
```
Encryption key:
  Generated: python3 /ConfettiEncryption/confetti_encryption.py --generate-key
  Storage:   Vaultwarden (local, port 8888)
  Access:    API calls to Vaultwarden (never disk)

Constraint: Never unencrypted on disk
```

**Status:** ⏳ Waiting for approval + 5 design questions

### Phase 3: Cloud Storage 2-Part Backup (PLANNED)
```
Encrypted with Confetti:
  Part A (OneDrive):     /Users/cmast/OneDrive/HaiberDyn/confetti_part_a/
  Part B (Google Drive): /Users/cmast/GoogleDrive/HaiberDyn/confetti_part_b/

Security:
  ✅ Neither part alone is usable without other
  ✅ Key stays in Vaultwarden (not in cloud)
  ✅ Encrypted in transit + at rest

Requirement: Google Drive needs mounting
```

**Status:** ⏳ Waiting for infrastructure setup

### Phase 4: Admin UI Configuration (PLANNED)
```
Future build: Settings page for
  • OneDrive credential entry
  • Google Drive credential entry
  • Backup/restore testing
  • Schedule configuration
```

**Status:** ⏳ Deferred until phases 1-3 complete

---

## 4.3 Data Corruption & Rollback Scenarios

### Risk: Middle-of-Write Corruption
**Current State (OLD):**
```
Scenario: Process writes to memory.json, crashes mid-write
Result:   Incomplete JSON, index out of sync, data loss
Recovery: Restore from backup (manual)
```

**With New Architecture:**
```
Strategy: ACID transactions at task_system layer
  • Write to temp file
  • Flush & fsync
  • Atomic rename
  • Index refresh on startup

Result: Corruption impossible (atomic operations)
Recovery: Automatic on restart (replay safe)
```

### Risk: Logical Corruption (Bad Data)
**Current State (OLD):**
```
Scenario: Agent writes wrong data, backup runs, all copies corrupted
Result:   Need point-in-time recovery (not available)
Recovery: Manual JSON inspection + edit
```

**With New Architecture:**
```
Strategy: Graduated tier system
  • Hot tier (minutes) - catches immediate errors
  • Warm tier (hours)  - can restore recent version
  • Cold tier (days)   - historical archive
  • Cloud tier         - 2-part encrypted backup

Recovery: Restore from hour-old archive, verify, promote
```

### Risk: Agent Misbehavior
**Current State (OLD):**
```
Governance: Psychologist agent monitors drift
Result:     Warning only, no rollback capability
Action:     Manual intervention needed
```

**With New Architecture:**
```
Governance + Rollback:
  1. Psychologist detects anomaly
  2. Flags to Consensus agent
  3. Consensus requests rollback approval
  4. If approved: Restore from safe checkpoint
  5. Audit trail captures decision + restoration

Result: Automated recovery from known-good state
```

---

## 4.4 Open Questions (From BACKUP_STORAGE_PLAN.md)

### 1. Mount Persistence
**Question:** Is `/mnt/c/HaiberDyn-Local/` persistent across reboots?
- **Verified:** Yes (OneDrive also mounted there)
- **Need:** Confirmation in documentation

### 2. Google Drive Mounting
**Question:** How should we mount Google Drive?
- **Options:** 
  - rclone (recommended)
  - google-drive-ocamlfuse
  - Manual API integration
- **Needed:** Your choice + implementation

### 3. Vaultwarden Access Method
**Question:** How access Vaultwarden for key storage?
- **Options:**
  - HTTP API (`/api/secrets/...`)
  - SSH key store
  - Database query
  - CLI wrapper
- **Needed:** Your choice + implementation

### 4. Backup Automation
**Question:** Automatic or manual backup triggers?
- **Options:**
  - Scheduled (every 6/12/24 hours)
  - Event-driven (after each batch completion)
  - Manual (operator controlled)
- **Needed:** Your choice

### 5. Admin UI Timeline
**Question:** Build admin UI now or later?
- **Options:**
  - Build immediately (UI-first)
  - Build after phases 1-3 (config-driven)
  - Defer to later phase
- **Needed:** Your choice + priority level


<!-- BLOCK_SEPARATOR -->

# PART 5: MISSING PIECES & GAPS

## 5.1 What's NOT Implemented Yet

### Critical (Blocking Path to Substrate)
- ❌ Memory service at new location fully built out
  - **Current:** Skeleton only (Dockerfile + requirements)
  - **Needed:** Main app with endpoints + storage integration
  
- ❌ agent_task_system fully operational
  - **Current:** Core model + 2 storage backends defined
  - **Needed:** API endpoints, full test suite, integration tests

- ❌ Unified API gateway
  - **Current:** Admin still proxies directly to Agent/Memory
  - **Needed:** Single `/api/v1/*` endpoint with auth layer

- ❌ Migration from old to new location
  - **Current:** Old code in `HaiberDyn_Substrate/` still production
  - **Needed:** Decision on cutover strategy

### Important (Affecting Governance)
- ❌ Approval workflow persistence
  - **Current:** In-memory approval queue only
  - **Needed:** Persistent approval log + recovery

- ❌ Consensus agent implementation
  - **Current:** Only Psychologist exists
  - **Needed:** Second governance agent for tie-breaking

- ❌ Rollback capability
  - **Current:** No built mechanism
  - **Needed:** Task checkpoint system + recovery API

### Cloud Integration (Medium Priority)
- ❌ Cloud storage adapters
  - **Current:** Skeleton in ToolShed (`cloud_storage_adapters.py`)
  - **Needed:** OneDrive + Google Drive implementations

- ❌ Encryption integration
  - **Current:** Confetti exists but unintegrated
  - **Needed:** Key management + auto-encryption

- ❌ Vaultwarden integration
  - **Current:** Running but not used for key storage
  - **Needed:** API wrapper + key retrieval

### Observability (Lower Priority)
- ❌ Multi-backend observation
  - **Current:** structlog_backend defined
  - **Needed:** JSON, CSV, Prometheus exporters

- ❌ Task execution tracing
  - **Current:** Basic logging only
  - **Needed:** Distributed tracing support (OpenTelemetry?)

---

## 5.2 Constraints & Assumptions

### Assumed True (Needs Verification)
- ✓ JSON-based storage sufficient for current scale (10K-100K memories)
- ✓ Whoosh search performance adequate (no PostgreSQL needed yet)
- ✓ Single-machine deployment (no distributed consensus needed)
- ✓ 24/7 autonomy loop acceptable (no batch processing required)

### NOT Assumed
- ❌ Multi-region deployment
- ❌ High-availability failover
- ❌ Real-time streaming
- ❌ Petabyte-scale storage

---

## 5.3 What's Still Living in OLD Location

**Why it matters:** Old code is production-ready, new code is not

```
HaiberDyn_Substrate/ (DEPRECATED location, but ACTIVE CODE)
├─ echo_admin/          ✅ Full Flask UI working
├─ echo_agent/          ✅ Full orchestration working
│   ├─ echo.py          (600+ lines, orchestrator)
│   ├─ psychologist_agent.py  (600+ lines, governance)
│   └─ context_health.py      (400+ lines, monitoring)
├─ echo_memory/         ✅ Full memory system working
│   ├─ api_server.py    (FastAPI endpoints)
│   ├─ memory/          (storage engine)
│   └─ backups/         (10+ tar.gz versions)
├─ agent_task_system/   ⚠️ Partial (observation, storage frameworks)
└─ deployments/         ✅ docker-compose.yml working

HaiberDyn/Substrate/ (NEW location, being built)
├─ Memory/              ⚠️ Skeleton only
├─ agent_task_system/   ⚠️ Core model, incomplete integration
└─ ToolShed/           ✅ COMPLETE (24 tools, 3 phases)


<!-- BLOCK_SEPARATOR -->

# 5.3 What's Still Living in OLD Location

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.70), state_management/temporal (0.30)

> **TYPE**: ambiguous

```


<!-- BLOCK_SEPARATOR -->

# PART 6: SUMMARY TABLE

## Architecture Comparison

| Aspect | OLD (echo_*) | NEW (Substrate) |
|--------|--------------|-----------------|
| **Permissions** | Binary roles | Capability tags (23 tags) |
| **Tools** | Ad-hoc | 24 formally defined tools |
| **Approval** | None | Elevation workflows + audit |
| **Tasks** | In-memory list | Formal model + persistence |
| **Storage** | JSON only | Multi-tier (hot/warm/cold/cloud) |
| **Backup** | Manual tar.gz | Automated + encrypted + cloud |
| **Recovery** | Full restore only | Granular + point-in-time |
| **Governance** | Psychologist only | Psychologist + Consensus |
| **Scalability** | Single instance | Multi-agent coordination |
| **Observability** | Basic logging | Structured logging (Phase C) |
| **Status** | ✅ Working | 🏗️ In construction |

---

## Implementation Roadmap

| Phase | Component | Status | Notes |
|-------|-----------|--------|-------|
| **Phase A** | ToolShed tools | ✅ COMPLETE | 24 tools, all phases |
| **Phase B** | Approval workflows | ✅ COMPLETE | Queue + audit + timeouts |
| **Phase C** | IoC/DI architecture | ✅ COMPLETE | Dependency injection |
| **Phase 1** | Local storage | ⏳ PENDING | Needs approval + mount check |
| **Phase 2** | Key management | ⏳ PENDING | Confetti + Vaultwarden |
| **Phase 3** | Cloud backup | ⏳ PENDING | OneDrive + Google Drive |
| **Phase 4** | Admin UI | ⏳ DEFERRED | After phases 1-3 |
| **Migration** | Old→New cutover | ⏳ PENDING | Decision needed |


<!-- BLOCK_SEPARATOR -->

# RESEARCH LIMITATIONS

## What We Know FOR CERTAIN
✅ Old system (echo_agent, echo_memory) exists and is working  
✅ ToolShed framework (24 tools, 3 phases) is complete  
✅ Task system model is defined  
✅ Backup plan documented (awaiting 5 answers)  
✅ Cloud storage needs identified  

## What Needs Clarification
❓ echo_scheduler - Was it planned but not built?  
❓ Who makes migration decisions (code move, cutover timing)?  
❓ Timeline for new architecture completion?  
❓ Will old location be deprecated or maintained in parallel?  
❓ Phase 1-3 approval answers (5 questions in BACKUP_STORAGE_PLAN.md)

## What Requires Implementation Decision
❌ Google Drive mounting method (rclone vs other)  
❌ Vaultwarden access pattern (API vs SSH vs CLI)  
❌ Backup automation schedule (cron-based vs event-driven)  
❌ Admin UI build timing (now vs later)  
❌ Migration execution plan


<!-- BLOCK_SEPARATOR -->

# CONCLUSIONS

## Old Architecture (echo_agent, echo_memory, echo_scheduler)
- **Status:** ✅ **Working, production-ready**
- **Design:** Simple 3-component system with autonomous execution
- **Strengths:** Clean separation, continuous operation, governance present
- **Weaknesses:** No formal permissions, no task persistence, no scheduled execution
- **Storage:** JSON + Whoosh (no database)
- **Backup:** Manual tar.gz only

## New Architecture (Substrate)
- **Status:** 🏗️ **Partially complete, in construction**
- **Vision:** Self-modifying substrate with formal permissions + governance
- **Delivered:** ToolShed (24 tools, 23 tags, 3 phases complete)
- **In Progress:** agent_task_system (model defined, backends started)
- **To Build:** Unified API, Memory layer, migration
- **Storage:** Multi-tier planned (JSON→YAML→archive→cloud)
- **Backup:** Automated encrypted cloud backup planned

## Evolution Path
The evolution from echo_* to Substrate represents:
1. **Permission Model:** Roles → Composable Capability Tags
2. **Task Management:** In-memory → Persistent with formal model
3. **Storage:** Single JSON → Multi-tier graduated storage
4. **Governance:** Single agent → Dual agent (Psychologist + Consensus)
5. **Scalability:** Single Echo instance → Multi-agent coordination
6. **Observability:** Basic logging → Structured logging with multiple backends

## Critical Next Steps
1. **Answer 5 questions** in BACKUP_STORAGE_PLAN.md for Phase 1-3 approval
2. **Decide migration strategy** for old→new location transition
3. **Complete agent_task_system** API + integration
4. **Build Memory layer** at new location
5. **Establish unified API** gateway

---

**Document Status:** Research complete  
**Created:** December 21, 2025  
**Author:** GitHub Copilot (research mode)  
**Verification:** All facts from code inspection + documentation review


