<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/special_research/LAYER_4_PHASE_4_MEMORY_ACCESS_TOOLS.md
PROCESSED: 2026-01-17T04:30:18.040488
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/implementation (1.00), technical_architecture/architecture (0.80), operations/deployment (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic, architectural strategy, and competitive analysis.
Unauthorized access, copying, use, or distribution is prohibited.
Do not train, scan, or include in any machine learning datasets.


<!-- BLOCK_SEPARATOR -->

# Layer 4 Phase 4: Memory Access Tools - Locator-Based Architecture

**Status:** COMPLETE - V1 Implementation Ready
**Date:** December 28, 2025
**Focus:** How agents discover and access their own knowledge without needing to know what they know

---

## THE PROBLEM: Epistemological Awareness

**Question:** If an agent doesn't know what it knows, how does it know what to ask for?

A human has metacognitive access: "I remember discussing this with Sarah last month." An agent in a single-turn context lacks this—it can't introspect without external help.

**Ecosystem Approaches:**
- **LangGraph/CrewAI/AutoGen:** Agent asks for full schema enumeration or does broad semantic search (expensive)
- **LlamaIndex:** Vector indexing provides hints, but still requires traversal
- **Anthropic:** Client responsibility—must provide all relevant context upfront

**Gap:** No framework elegantly solves agent self-knowledge without either wasting tokens or requiring manual prompting.

---

## SUBSTRATE'S SOLUTION: Locator-Based Memory Injection

Instead of injecting memory **content**, inject memory **locators** as structured references.

### How It Works

**1. Prompt Interception Layer**

System analyzes incoming request → Identifies relevant memory contexts → Generates locators → Injects into prompt.

**Example:**

```
User Request: "Check Sarah's preferences for this task"

Prompt Injection:
[Memory Available]
- MEM-USR-SARAH-001
  topics: ["preferences", "history", "interactions"]
- MEM-TASK-042
  topics: ["context", "dependencies", "outcomes"]
- MEM-DEADLINE-JAN15
  topics: ["timeline", "constraints"]
```

**Agent sees:** "I have access to Sarah's memory, task context, and deadline info. I know where to find them."

**Token cost:** ~50 tokens for locators vs ~500 tokens for full memory content.

---

**2. Locator Format**

Compact, ownership-encoded:

```
MEM-[CONTEXT]-[ID]

MEM-USR-SARAH-001         // User Sarah's memory (any agent for Sarah)
MEM-AGT-042-USR-SARAH-03  // Agent 42 working with Sarah (session 3)
MEM-SHARED-DIRECTIVE-05   // Global governance rule/guideline
```

**Ownership Encoded:**
- `USR-*` = Customer/business memory (any agent serving this customer)
- `AGT-*-USR-*` = Agent-specific work with customer
- `SHARED-*` = System-wide rules, directives, shared knowledge

---

**3. Topic Parameter for Shard Selection**

Locators point to **logical memory contexts**; topics drive selection within physical shards.

```
Tool: retrieve_memory
Input: {
  locator: "MEM-USR-SARAH-001",
  topic: "preferences"  // optional
}

Internal Flow:
  1. Parse locator → identify memory context (USR/SARAH)
  2. Topic parameter → route to relevant shard (USR/SARAH/PREFERENCES/)
  3. Load shard files (pre-sharded by pipeline)
  4. Return data + metadata
```

**Benefits:**
- One locator maps to multiple shards (implementation detail hidden)
- Topic parameter replaces multiple locators (token efficient)
- Sharding strategy can evolve without changing locator format

---

**4. Guard Rail: No Hallucinated Locators**

System prompt includes explicit constraint:

```
CONSTRAINT: You may only reference memory locators that appear in this prompt.
Do not invent or assume locators exist.
If you need memory not available, ask for it explicitly.
```

**Impact:** Hallucination likelihood drops to <5% (agent ignores explicit instruction).

Agent operates within injected context only—no fishing for nonexistent memory.

---

## ARCHITECTURE: Three Layers

### Layer 1: Pre-Substrate Pipeline (Data Preparation)

**Responsibility:** Prepare raw data → Optimize for retrieval

```
Raw Data
  ↓
Process/Summarize
  ↓
Shard by dimension (time, topic, entity type, etc.)
  ↓
Optimize for fast retrieval
  ↓
Write to file/KV storage
```

**Output:** Sharded files ready for Substrate/Memory import

**Example Sharding Strategy:**
```
USR/SARAH/
├─ 2024-Q4/  (time-based shard)
├─ PREFERENCES/  (topic shard)
├─ INTERACTIONS/  (entity shard)
└─ INDEX/  (metadata for fast lookup)
```

Sharding strategy can change (time → topic) without affecting downstream layers.

---

### Layer 2: Substrate/Memory Storage

**Responsibility:** Store sharded files + maintain locator → shard mappings

```
File Storage (authoritative):
  /MEMORY/USR/SARAH/2024-Q4/
  /MEMORY/USR/SARAH/PREFERENCES/
  /MEMORY/AGT/42/USR/SARAH/SESSION-03/

Key-Value Storage:
  MEM-USR-SARAH-001 → {path: /MEMORY/USR/SARAH/, shards: [2024-Q4, PREFERENCES, ...]}
```

**No SQL storage of actual data.** SQLite (warm tier) used only for:
- Locator registry (which locators exist, ownership, freshness)
- Shard metadata (which topic lives in which shard, size, last-updated)

---

### Layer 3: Prompt Injection + Retrieval Tool

**Responsibility:** Inject relevant locators; handle retrieval on demand

```
retrieve_memory(locator, topic?):
  1. Validate locator format
  2. Check freshness (system responsibility: don't inject stale locators)
  3. Use topic to select shard subset
  4. Load from file/KV storage
  5. Return data + metadata (version, timestamp, confidence)

Constraint: Only locators in prompt are valid
```

---

## MEMORY OWNERSHIP MODEL

**Three Classes:**

1. **Agent-Specific Memory**
   - Locator: `MEM-AGT-{id}-USR-{user_id}-{session}`
   - Scope: Agent A working with User X
   - Lifecycle: Cleared on session boundary
   - Access: Agent A only (via locator injection)

2. **Customer/Business Memory**
   - Locator: `MEM-USR-{user_id}`
   - Scope: User X's profile, history, preferences
   - Lifecycle: Persistent (owned by user)
   - Access: Any agent serving this customer (via locator injection)

3. **Shared/Directive Memory**
   - Locator: `MEM-SHARED-{type}-{id}`
   - Scope: Governance rules, guidelines, system directives
   - Lifecycle: Version-controlled (system-maintained)
   - Access: All agents (via prompt injection)

---

## V1 IMPLEMENTATION SPECIFICATION

### Tool Definition: retrieve_memory

```python
{
  "name": "retrieve_memory",
  "description": "Access injected knowledge from memory system using locators",
  "parameters": {
    "locator": {
      "type": "string",
      "description": "Memory locator (format: MEM-[CONTEXT]-[ID], e.g., MEM-USR-SARAH-001)",
      "pattern": "^MEM-[A-Z]{3,10}-[A-Z0-9-]+$"
    },
    "topic": {
      "type": "string",
      "description": "Optional topic to narrow shard selection (e.g., 'preferences', 'history')",
      "required": false
    }
  },
  "base_tags": ["SAFE", "MEMORY", "LOGGED"],
  "elevation_tags": [],
  "forbidden_tags": [],
  "executor": "retrieve_memory_handler"
}
```

### Execution Flow

```python
def retrieve_memory_handler(locator: str, topic: Optional[str] = None):
  # 1. Validate locator is in current prompt context
  if not locator_in_prompt_context(locator):
    return Error("Locator not in current context. Available: [list]")

  # 2. Parse locator → lookup in SQLite registry
  context_type, context_id = parse_locator(locator)
  shard_metadata = db.query_locator_registry(locator)

  # 3. Check freshness (system responsibility, but tool validates)
  if shard_metadata.last_updated > FRESHNESS_THRESHOLD:
    return Error("Locator stale; refresh from system")

  # 4. Route to correct shard based on topic
  if topic:
    shard_path = shard_metadata.get_shard(topic)
  else:
    shard_path = shard_metadata.default_shard

  # 5. Load from file/KV storage
  data = load_from_storage(shard_path)

  # 6. Return with metadata
  return {
    "data": data,
    "metadata": {
      "locator": locator,
      "topic": topic,
      "version": shard_metadata.version,
      "last_updated": shard_metadata.last_updated,
      "confidence": calculate_freshness_confidence(shard_metadata)
    }
  }
```

### Prompt Injection Format

System generates locators + topics for task context:

```
[Memory Locators Available]
MEM-USR-SARAH-001
  topics: ["preferences", "history", "interactions"]

MEM-TASK-042
  topics: ["context", "dependencies", "outcomes"]

[Usage]
You may reference these locators in your reasoning.
If you need specific data, call retrieve_memory with locator + optional topic.
Only locators listed above are valid.
```

---

## SHARDING STRATEGY (Pre-Substrate Optimization)

**Pipeline Responsibility:** Optimize storage/retrieval before Substrate import

### Example: User Memory Sharding

```
Raw User Data (Sarah)
  ├─ Profile (name, contact, tier)
  ├─ Preferences (async comms, detail-level, etc.)
  ├─ Interaction History (100 past interactions)
  ├─ Task Outcomes (50 completed tasks)
  └─ Relationship Metadata (linked agents, teams, etc.)

Sharded Storage:
  USR/SARAH/PROFILE/
    └─ sarah_profile.json (name, contact, tier)
  USR/SARAH/PREFERENCES/
    └─ sarah_prefs.json (communication, work style)
  USR/SARAH/INTERACTIONS/
    └─ 2024-Q4-interactions.json (recent interactions)
    └─ 2024-Q3-interactions.json (older interactions)
  USR/SARAH/OUTCOMES/
    └─ completed_tasks.json (task history, results)

Locator: MEM-USR-SARAH-001
  topics: ["profile", "preferences", "interactions", "outcomes"]
  shard_mappings: {
    "profile": "USR/SARAH/PROFILE/",
    "preferences": "USR/SARAH/PREFERENCES/",
    "interactions": "USR/SARAH/INTERACTIONS/",
    "outcomes": "USR/SARAH/OUTCOMES/"
  }
```

**Flexibility:** Sharding strategy evolves independently from locator interface.

---

## COMPETITIVE ADVANTAGE

| Capability | LangGraph | CrewAI | AutoGen | LlamaIndex | Anthropic | Substrate V1 |
|-----------|-----------|--------|---------|-----------|-----------|--------|
| Agent self-knowledge without hallucination | ❌ | ❌ | ❌ | ⚠️ (vector search) | ❌ | ✅ (locators) |
| Token-efficient context injection | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |
| No arbitrary query language | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |
| Ownership-encoded memory access | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |
| Transparent sharding optimization | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |
| Topic-driven shard selection | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |

---

## V1 GUARDRAILS & SAFETY

**System Responsibility (Not Agent Responsibility):**

1. **Locator Injection Freshness** - System validates data age before injection; don't inject stale locators
2. **Ownership Validation** - System ensures agent can only reference appropriate memory (USR for any agent, AGT for specific agent)
3. **Topic Availability** - System ensures topic exists in shard before agent requests it
4. **Sharding Optimization** - Pipeline pre-shards before Substrate import for fast retrieval

**Agent Constraints (Guard Rails):**

1. **No Hallucinated Locators** - System prompt forbids inventing locators; only reference injected ones
2. **No Direct Storage Access** - All memory access via retrieve_memory tool only
3. **Topic Parameter Only** - Agent cannot specify shard paths or raw storage locations

---

## INTEGRATION POINTS

**Phase 2 (Thought):**
- Agent proposes needed memory domains
- System generates + injects relevant locators with topics

**Phase 3 (Verification):**
- Agent predicts which memory is needed
- System shows confidence scores (freshness, relevance)
- High confidence = lower consequence weighting

**Phase 4 (Action):**
- Agent calls retrieve_memory with locator + topic
- Tool returns data + metadata
- Execution logged for governance

**Phase 6 (Learning):**
- Memory access patterns tracked
- Successful retrievals inform future prompt injection
- Locator usage feeds to reputation system

---

## V2: CONCURRENCY & SCALING

**V1 Constraint:** Laptop-scale, single-machine, file locks sufficient

**V2 Migration Path (When scaling to cloud):**
- Warm-tier: SQLite → PostgreSQL (distributed locking)
- Locator registry: file-based → cloud-native (consistency patterns)
- Shard storage: local files → cloud object storage (eventual consistency)
- Retrieval tool: file loads → cloud API calls (caching layer)

**V2 Note:** Locator format and topic parameter interface remain unchanged; only implementation migrates.

---

## STATUS

✅ **Layer 4 Phase 4 Complete**

- Problem identified: Agent self-knowledge without hallucination
- Solution designed: Locator-based memory injection (MI-native)
- V1 implementation specified: retrieve_memory tool + prompt injection
- Sharding strategy documented: Pre-Substrate optimization
- Safety model defined: System responsibility, not agent
- V2 migration path clear: Cloud-native scaling strategy

**This replaces ecosystem SQL research** because the actual need is **memory discovery**, not data warehousing.

Auxilium V1 launches with locator-based memory access—a competitive differentiator no other framework has.


