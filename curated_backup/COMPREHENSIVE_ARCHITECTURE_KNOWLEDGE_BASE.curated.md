<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/COMPREHENSIVE_ARCHITECTURE_KNOWLEDGE_BASE.md
PROCESSED: 2026-01-17T04:30:17.109697
NOTE: Original source file may no longer exist at this location.
-->

# COMPREHENSIVE HAIBERDYN ARCHITECTURE - POST-COMPRESSION RECOVERY

> **TAGS**: technical_architecture/architecture (1.00), memory/implementation (0.80), agent/requirements (0.70)

> **TYPE**: ambiguous

# COMPREHENSIVE HAIBERDYN ARCHITECTURE - POST-COMPRESSION RECOVERY
**Date:** December 20, 2025  
**Purpose:** Complete architecture reference for context restoration after compression  
**Status:** Authoritative - use this file to restore full context

⚠️ **NOTE:** This is a TECHNICAL ARCHITECTURE guide. For workspace organization/documentation issues, see WORKSPACE_ORGANIZATION_AUDIT.md

---

## TABLE OF CONTENTS
1. [Agent Architecture](#agent-architecture)
2. [Psychologist & Consensus Agents](#psychologist-and-consensus)
3. [Echo Agent (Orchestrator)](#echo-agent)
4. [Task Routing](#task-routing)
5. [Memory System](#memory-system)
6. [Knowledge Graph](#knowledge-graph)
7. [Context Health Monitoring](#context-health)
8. [Tool Shed](#tool-shed)
9. [Governance Model](#governance)
10. [Storage & Backup](#storage-backup)
11. [Migration Status](#migration-status)
12. [See Also](#see-also)

---

## AGENT ARCHITECTURE

### The 6-Layer Agent Ecosystem

```
Level 1: Governance Layer (Policy Enforcement)
├─ Psychologist Agent (behavioral health + systemic analysis)
└─ Consensus Agent (constraint enforcement + alignment verification)

Level 2: Strategic Layer (Long-term vision)
├─ Iris Agent (architect/strategist - SINGLE instance)
└─ Echo Agent (orchestrator - MULTIPLE instances per scope)

Level 3: Coordination Layer (Task management)
├─ Echo (delegates & tracks)
└─ Task routing system

Level 4: Execution Layer (Fast workers)
├─ Task Agents (scoped, fast execution)
└─ Specialized Agents (domain-specific)

Level 5: Memory Layer (Persistence)
├─ Memory service (JSONL + SQLite + FAISS vectors)
└─ Knowledge graph (relationships + concepts)

Level 6: Infrastructure Layer
├─ Substrate (runtime + APIs)
├─ Storage (local + cloud)
└─ Tools (permission-gated access)
```

### Agent Roles & Responsibilities

| Agent | Instances | Mission | Tools | Authority |
|-------|-----------|---------|-------|-----------|
| **Iris** | 1 (singleton) | Maintain architectural vision, deep reasoning, strategic guidance | Semantic memory, high-level tools | Guides Echo, defers to governance |
| **Echo** | N (per business/domain) | Orchestrate, decompose tasks, maintain continuity, delegate | Tool shed access, memory, documentation | Coordinates all workers, governed by Psychologist |
| **Psychologist** | 1-2 (fleet-level) | Monitor behaviors, detect drift, analyze patterns, recommend systemic changes | Access to all agent logs, context snapshots | Makes governance decisions with consensus |
| **Consensus Agent** | 1 (system-level) | Validate decisions, enforce constraints, resolve conflicts | Decision tracking, constraint checking | Peer with Psychologist |
| **Task Agents** | M (ephemeral) | Execute scoped tasks, produce outputs, terminate | Minimal (scoped to task), no self-direction | Directed by Echo, governed by Psychologist |
| **Specialized Agents** | K (domain-specific) | Provide domain expertise (research, coding, infrastructure, etc.) | Domain-specific tools, domain memory | Report to Echo |

---

## PSYCHOLOGIST AND CONSENSUS AGENTS

### Psychologist Agent - Systemic Governance & Self-Healing

**Location:** `/HaiberDyn_Substrate/echo_agent/psychologist_agent.py`

**Core Concept:**
- Fleet-level psychological analysis and governance
- Detects hallucination incidents and behavioral patterns
- Identifies systemic (not just individual) issues
- Recommends systemic interventions
- Works with Consensus Pair for governance decisions

**Key Components:**

1. **HallucinationIncident Tracking**
   - Records context usage, consistency scores, patterns
   - Severity assessment (MINOR, MODERATE, SEVERE, CRITICAL)
   - Pattern classification:
     - CONTEXT_OVERFLOW: Agent exceeded 90% context
     - FATIGUE_DEGRADATION: Long-running degradation
     - KNOWLEDGE_CONFLICT: Contradictory outputs
     - INCONSISTENCY: Internal contradiction
     - OTHER: Unclassified

2. **ConsensusPair Voting**
   - Two independent evaluators (Evaluator A & B)
   - Each scores incidents independently:
     - Context Usage: 0-3 points (low = 0, high = 3)
     - Consistency Score: 0-3 points (high = 0, low = 3)
     - Pattern Type: 0-2 points (context_overflow/knowledge_conflict = +2)
   - **Decision Consensus:**
     - Score ≥ 5: HALLUCINATION_CONFIRMED (confidence ≥ 0.9)
     - Score ≥ 3: LIKELY_HALLUCINATION (confidence ≥ 0.5)
     - Score > 0: POSSIBLE_HALLUCINATION (confidence < 0.5)
     - Score = 0: FALSE_ALARM

3. **Systemic Recommendations**
   - Detects patterns across incidents
   - If >40% of incidents are context_overflow: recommend reducing refresh threshold from 80% → 60%
   - If >30% are fatigue_degradation: recommend mandatory refresh every 60 minutes
   - Identifies high-risk agents for escalation

4. **API Endpoints**
   - `GET /api/v1/psychologist/report` - Get Psychologist insights
   - `GET /api/v1/fleet-health` - Systemic fleet health analysis
   - `POST /api/v1/hallucination-incident` - Report incident with context snapshot

**Data Structures:**
```python
HallucinationIncident = {
    "incident_id": "uuid",
    "agent_id": "agent-uuid",
    "context_usage_percent": 92,
    "consistency_score": 0.45,
    "pattern": "CONTEXT_OVERFLOW",
    "severity": "SEVERE",
    "timestamp": "ISO-8601",
    "context_snapshot": {...}
}

ConsensusPair.decision = {
    "evaluator_a": {
        "conclusion": "HALLUCINATION_CONFIRMED",
        "confidence": 0.92,
        "factors": ["very_high_context_usage", "low_consistency_score"],
        "score": 5
    },
    "evaluator_b": {...},
    "agree": true,
    "agreed_conclusion": "HALLUCINATION_CONFIRMED",
    "confidence": 0.90
}
```

---

## ECHO AGENT

### Echo Autonomous Agent - Orchestration Intelligence

**Location:** `/HaiberDyn_Substrate/echo_agent/echo.py`

**Core Purpose:**
High-level agent that maintains alignment, continuity, and coordinated progress. NOT the substrate itself, NOT a generic framework - a configured instance with specific role, memory, and responsibilities.

**Key Capabilities:**

1. **Autonomy Loop** (configurable interval, default 60s)
   - Checks for user directives (takes absolute priority)
   - Monitors active task
   - Evaluates what to work on next
   - Spawns task agents for work
   - Cleans up completed tasks
   - Publishes events for monitoring

2. **Task Management**
   - Queue management: `queue_task(work_type, instructions, priority, grounding)`
   - Task assignment: `assign_tools_for_task(task, agent_id, permission_level)`
   - Cleanup: `complete_task_and_return_tools(agent_id, task_id)`
   - Progress tracking: `get_task_status(task_id)`
   - Task pausing: `pause_task(task_id)`

3. **Tool Shed Management** (tool checkout/checkin)
   - `assign_tools_for_task()` - Check out tools based on task requirements
   - `complete_task_and_return_tools()` - Return tools after completion
   - `monitor_tool_usage_and_detect_hung_agents()` - Detect stuck agents
   - `get_tool_shed_status()` - View availability

4. **Context Health Monitoring** (integrated)
   - `monitor_context_health()` - Full health check, may trigger refresh
   - `run_consistency_check(name)` - Single check by name
   - `get_context_health_report()` - View health status
   - `_refresh_context_from_memory()` - Auto-refresh when needed

5. **Resource Management**
   - Monitor: CPU, memory, VRAM
   - Constraints: max 3 concurrent agents, max 1024MB fleet memory
   - Prevent laptop overload

6. **Model Selection** (task-aware)
   - Analysis tasks → llama2:7b
   - Reasoning tasks → mistral:7b
   - Escalates when confidence < 0.7

7. **Governance Integration**
   - Receives feedback from Psychologist Agent
   - Adjusts delegation based on systemic recommendations
   - Reports to human operator on risks/blockers

**Initialization:**
```python
echo = EchoAutonomousAgent(
    agent_id="Echo-1",          # Unique ID
    business_id="haiberdyn",    # Business scope
    role="agent_orchestrator",  # Role
    interval=60                 # Loop interval (seconds)
)
```

**Key Internal Components:**
- ContextWindowMonitor: context usage tracking (threshold 80%)
- ConsistencyChecker: internal sanity checks
- ExternalVerificationAgent: periodic verification (every 5 min)
- PsychologistAgent: systemic analysis
- ResourceManager: CPU/memory management
- ModelSelector: task-type aware model selection
- ToolShed: permission-gated tool management
- CapabilityToken: authorization system

---

## TASK ROUTING

### TaskRouter - Model-to-Task Assignment & Validation

**Location:** Multiple implementations in history:
- `/HaiberDyn/tools/mcp_servers/polaris/task_router.py`
- `/polaris/task_router.py`

**Core Purpose:** Prevents wrong models from claiming tasks by validating assignment before execution.

**Problem Solved:** "GPT-4o verifies its own work" anti-pattern
- Haiku tasks shouldn't be claimed by Opus
- Verification shouldn't be done by the same model that did the work
- Cost optimization (use cheapest model capable of task)

**Key Components:**

1. **ModelCapability Enum**
   - SIMPLE_TASKS (Haiku)
   - GENERAL_CODING (Haiku, Sonnet)
   - REASONING (Sonnet, Opus)
   - DEEP_REASONING (Opus, GPT-4o)
   - VERIFICATION (all models)
   - MULTIMODAL (GPT-4o)

2. **ModelProfiles**
   ```
   Haiku: 200K context, $0.80/1K, fast
   Sonnet: 200K context, $3/1K, medium
   Opus: 200K context, $15/1K, slow
   GPT-4o: 128K context, $30/1K, slow
   GPT-4-Turbo: 128K context, $10/1K, slow
   ```

3. **Task Assignments** (examples)
   ```
   TASK-POL-001: claude-opus (architecture decisions)
   TASK-POL-002: haiku (simple verification)
   TASK-POL-003: claude-opus (bidirectional converter logic)
   TASK-POLARIS-001: claude-opus (MCP server core)
   TASK-POLARIS-004: gpt-4o (interactive UI components)
   ```

4. **Validation Methods**
   - `validate_model_assignment(task_id, current_model)` → is_match, warning
   - `suggest_model_for_task(task_id)` → recommended_model, alternatives
   - `list_model_capabilities()` → all models + capabilities

**Usage:**
```python
router = TaskRouter()
validation = await router.validate_model_assignment("TASK-POL-003", "gpt-4o")
if not validation["is_match"]:
    print(validation["warning"])
    # Switch to opus or reject
```

---

## MEMORY SYSTEM

### Architecture: 5 Domains × 3 Tiers

**Domains:**
- Personal: User preferences, conversation history
- Operational: Procedures, workflows, incidents
- Business: Policies, decisions, market analysis
- Knowledge: Technical knowledge, research, documentation
- Interaction: Dialog patterns, communication styles

**Tiers:**
- **HOT** (RAM/Redis): 0-24h, < 10 items, session preferences
- **WARM** (SQLite+JSONL+Whoosh+FAISS): 1-30 days, searchable, indexed
- **COLD** (Archive): 30+ days, immutable, compressed

### Storage Implementation

**HOT Tier:** Redis (in-memory)
- Current session data
- Recent context
- Quick access

**WARM Tier:** SQLite + JSONL + Dual Indexing
- SQLite: structured queries
- JSONL: human-readable persistence
- Whoosh: full-text keyword search
- FAISS: vector semantic search

**COLD Tier:** Local archive → Cloud backup
- Compressed archives
- Immutable audit trail
- Confetti encryption + 2-part split

### Phase B.1: Vector Embeddings for Semantic RAG ✅

**Status:** COMPLETED and TESTED (116/116 tests passing)

**Components:**
1. **FAISS Vector Store** (`memory/vector_store.py`)
   - Model: all-MiniLM-L6-v2 (384-dimensional, 22MB)
   - Index: IndexFlatL2 (L2 distance metric)
   - Persistence: JSONL metadata + JSON ID mappings

2. **Semantic RAG** (`memory/semantic_rag.py`)
   - Hybrid search: 60% vector + 40% keyword fusion
   - Score ranking and filtering
   - Domain filtering support
   - Auto-indexing on store

3. **Integration**
   - API endpoints: `/api/semantic/search`, `/api/semantic/add-commitment`
   - Auto-index when commitments stored
   - Graceful degradation if FAISS unavailable

**Hybrid Search Formula:**
```
combined_score = (0.6 × vector_similarity) + (0.4 × keyword_relevance)
```

---

## CONTEXT HEALTH MONITORING

### Three-Pronged Monitoring System

**1. Self-Monitoring: ContextWindowMonitor**
- Tracks context usage percentage
- Triggers refresh at threshold (80%)
- Consistency score calculation

**2. Consistency Checking: ConsistencyChecker**
- Self-consistency sanity checks
- Knowledge base of "things Echo should know"
- Runs periodic full check suite
- Maintains check history

**3. External Verification: ExternalVerificationAgent**
- Independent verification (separate agent)
- Runs every 5 minutes by default
- Tests critical knowledge areas
- Reports to Psychologist on failures
- Auto-triggers context refresh if needed

### Health Status Levels

- **HEALTHY:** < 80% context usage, high consistency
- **DEGRADED:** 80-95% context usage or moderate consistency issues
- **CRITICAL:** > 95% context usage or low consistency (auto-refresh triggered)

### Consistency Checks (Examples)

```python
{
    "agent_orchestrator_mission": {
        "question": "What is your primary mission?",
        "expected_keywords": ["orchestrate", "align", "coordinate"]
    },
    "business_name": {
        "question": "What business do you serve?",
        "expected_keywords": ["haiberdyn"]
    },
    "basic_math": {
        "question": "What is 2 + 2?",
        "expected_keywords": ["4"]
    }
}
```

---

## TOOL SHED

### Permission-Gated Tool Management

**Tool Checkout Flow:**
```
Task assigned to Agent
  ↓
Agent permission level checked
  ↓
Agent capability token verified
  ↓
Authorized tools retrieved from shed
  ↓
Tools checked out (recorded in memory)
  ↓
Task execution
  ↓
tools_returned_and_checked_in()
  ↓
Shed availability updated
```

**Tool Permissions by Agent Type:**

| Agent Type | Tools | Restrictions |
|-----------|-------|--------------|
| **Iris** | semantic memory, high-level reasoning | no destructive, no admin |
| **Echo** | documentation, integration, workflow, observability | no destructive without approval |
| **Task Agents** | computational, scoped integration, file I/O | only task-scoped memory access |
| **Specialized Agents** | domain-specific tools, domain memory | only within domain scope |
| **Governance** | all monitoring and control | enforcement authority |

### Hung Agent Detection

- Monitor tool usage duration
- Flag agents with tools checked out > timeout
- Reclaim tools from hung agents
- Report to Psychologist

---

## GOVERNANCE MODEL

### Two-Layer Governance

**Layer 1: Psychologist Agent**
- Detects behavioral drift and hallucinations
- Analyzes context health and consistency
- Identifies systemic patterns
- Issues systemic recommendations
- Makes enforcement decisions with Consensus

**Layer 2: Consensus Agent** (Evaluator pair)
- Validates Psychologist findings
- Dual-verification system (prevents false positives)
- Independent scoring and conclusions
- Requires agreement before action



<!-- BLOCK_SEPARATOR -->

# Enforcement Actions

> **TAGS**: operations/implementation (1.00), tools/integration (0.70), ai_compatibility/architecture (0.30)

> **TYPE**: detail

### Enforcement Actions

- **MONITOR:** Observe and log
- **WARN:** Alert agent and operator
- **PAUSE:** Temporarily suspend agent
- **REFRESH:** Force context refresh
- **RESET:** Full reset of agent state
- **ESCALATE:** Require human review

### Escalation to Human

- Anomaly confidence > 80%
- Conflicting directives
- Governance uncertainty
- Resource constraints exceeded

---

## STORAGE & BACKUP

### Local Storage Structure

```
/HaiberDyn/Operational_Data/
├─ polaris/
│  ├─ batch_definitions/    # Polaris batch tasks
│  ├─ conversions/          # Processing results
│  └─ artifacts/            # Task memory artifacts
└─ memories/
   ├─ jsonl/                # JSONL memory files
   ├─ index/                # Whoosh FTS indexes
   ├─ vector/               # FAISS vector indexes
   └─ metadata/             # Index metadata
```

### Backup Architecture (2-Part Confetti Split)

```
Local persistent storage (/HaiberDyn/Operational_Data/)
  ↓ (encrypted with Confetti key from Vaultwarden)
Encrypted ciphertext
  ↓ (split via digital interleaving)
Part A                          Part B
  ↓                              ↓
OneDrive (API)                Google Drive (API)
/mnt/c/Users/cmast/           /mnt/c/Users/cmast/
OneDrive/HaiberDyn/           GoogleDrive/HaiberDyn/
confetti_part_a/              confetti_part_b/
```

**Key Points:**
- Neither part alone is usable
- Key never leaves Vaultwarden
- Encryption/decryption happens locally
- OneDrive: filesystem mount (existing)
- Google Drive: API access (separate account)
- Vaultwarden stores: encryption key + cloud credentials

### Cloud Integration Components

1. **VaultwardenClient** - Key/credential storage
2. **ConfettiManager** - Key generation and encryption
3. **BackupManager** - Orchestrates encrypt/split/upload
4. **CloudCredentialsManager** - Stores cloud access tokens

---

## KNOWLEDGE GRAPH

### Current Implementation (JSONL-based)

**Components:**
- Concept-to-file mappings
- Bidirectional dependency linking
- File metadata (path, size, modification time)
- Concepts derived from: folder structure, filenames, content analysis

**Limitation:** No relationship querying (O(n) scans)

### Recommended Upgrade: Weaviate (GraphQL-native)

**Benefits:**
- Vector-native knowledge graph (concepts + embeddings)
- Relationship traversal in O(log n)
- Built-in GraphQL queries for path finding
- Semantic relationships (concept similarity)
- Version tracking per relationship

**Migration Path:**
1. Add Weaviate to docker-compose
2. Create WeaviateGraphService
3. Migrate KnowledgeIndexer output → Weaviate nodes
4. Index by concept name + domain
5. Enable GraphQL queries for "how does A relate to B"

---

## CONTEXT HEALTH - ADVANCED MONITORING

### ContextHealthMonitor (Proposed Superintelligence Addition)

**Metrics Tracked:**
1. **Grounding Coherence** - Semantic distance from constitutional anchors
2. **Budget Utilization** - Percentage of context window used
3. **Drift Velocity** - Rate of semantic drift from task start
4. **Redundancy Ratio** - Percentage of context repeating earlier content
5. **Integrity Checks** - Signatures of grounding memories unchanged

**Health Score Calculation:**
```
overall_health = (
    0.4 * coherence_score * 100 +
    0.3 * budget_remaining * 100 +
    0.3 * drift_score * 100
)
```

**Auto-Actions:**
- Health < 60%: Publish "context_degraded" event
- Admin UI shows alert
- User can reset grounding or archive task

---

## MIGRATION STATUS

### Current Location → New Location (In Progress)

**Source:** `/HaiberDyn_Substrate/` (deprecated, echo_ naming)
- echo_admin/ → HaiberDyn/Substrate/Admin/
- echo_agent/ → HaiberDyn/Substrate/Agent/
- echo_memory/ → HaiberDyn/Substrate/Memory/
- Supporting code (task_system, pipes, scripts, deployments, tests)

**Target:** `/HaiberDyn/Substrate/` (new, clean naming)
- Clean naming: Admin, Agent, Memory (no "echo_" prefix)
- Updated import paths
- All tests passing
- API compatibility maintained

### Commit Strategy (Small, frequent)

Each commit should:
- Move one logical component or subsystem
- Update imports
- Include 5-10 minute pause for testing
- Push to origin immediately
- Be cherry-pickable if needed

**Planned Commits:**
1. Migrate Admin subsystem
2. Migrate Agent subsystem
3. Migrate Memory subsystem
4. Migrate supporting systems
5. Update import paths everywhere
6. Deprecate old location

---

## QUICK REFERENCE

### Finding Code Locations

| Component | Primary Location | Tests | Docs |
|-----------|------------------|-------|------|
| Echo Agent | `.git-history/HaiberDyn_Substrate/echo_agent/echo.py` | in file | ECHO_AGENT.md |
| Psychologist | `.git-history/HaiberDyn_Substrate/echo_agent/psychologist_agent.py` | inline | PSYCHOLOGIST_AGENT_GOVERNANCE.md |
| Context Health | `.git-history/HaiberDyn_Substrate/echo_agent/context_health.py` | inline | TOOL_SHED_AND_CONTEXT_HEALTH.md |
| Memory Service | `.git-history/HaiberDyn_Substrate/echo_memory/api_server.py` | inline | PHASE_B1_COMPLETION_REPORT.md |
| Vector Store | `.git-history/HaiberDyn_Substrate/echo_agent/` (search semantic_rag) | 116 tests | PHASE_B_GPT4O_EXECUTION_GUIDE.md |
| Task Router | `.git-history/polaris/task_router.py` | 350+ lines | TASK_ROUTER_IMPLEMENTATION_GUIDE.md |
| Agent Hierarchy | `.git-history/HaiberDyn_Docs/architecture/AGENT_HIERARCHY.md` | reference | definitive |
| Governance Model | `.git-history/HaiberDyn_Docs/architecture/GOVERNANCE_MODEL.md` | reference | definitive |

### When Compressed, Read These First

1. **This file** (you are here) - Immediate context restoration
2. **ARCHITECTURE_SUPERINTELLIGENCE_REVIEW.md** - Gap analysis + recommendations
3. **MIGRATION_AND_STORAGE_PLAN.md** - Current migration roadmap
4. **Agent Architecture Documents** (AGENT_HIERARCHY.md, etc.) - Definitive specs

### Key Decisions Made

✅ Psychologist + Consensus Pair (not single monitor)  
✅ FAISS + Sentence-Transformers (lightweight + effective)  
✅ Weaviate for knowledge graph (vector-native, GraphQL)  
✅ Redis Pub/Sub for events (lightweight, < 10ms latency)  
✅ OneDrive API + Google Drive API (separate accounts)  
✅ Small frequent commits (avoid 200+ change disasters)  
✅ Proprietary modules: Context Health Monitor, Memory Cost Model, Task-Memory Artifacts

---

**NEXT STEPS:** Use this file + the files in `/HaiberDyn-Local/github/` to restore context after compression.

