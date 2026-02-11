<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/special_research/05_knowledge_substrate_map.md
PROCESSED: 2026-01-17T16:55:27.727618
NOTE: Original source file may no longer exist at this location.
-->

# Knowledge Substrate Map

> **TAGS**: operations/implementation (1.00), operations/deployment (0.80), security/monitoring (0.20)

> **TYPE**: detail

# Knowledge Substrate Map

**Date:** December 27, 2025
**Purpose:** Navigation guide to 55,041 segments across 167 shards
**For:** Claude Haiku context management - "where to find X in substrate"

---

## Current Processing Status

**Progress:** 152/900 files processed (17% complete)
**Extractions:** 55,041 knowledge segments classified
**Shards created:** 167 markdown files
**Remaining:** 748 files (83%)

**Active process:** PID 7624, processing in batches of 50 files

---

## Taxonomy Structure (12 × 13 Matrix)

### 12 Subsystems:
1. **Memory** - Memory architecture, state management, persistence
2. **Task** - Task execution, queue management, routing
3. **Agent** - Agent types, coordination, capabilities
4. **Tools** - ToolShed, capability system, tool implementations
5. **Polaris** - MCP integration, Claude Desktop bridge
6. **Admin** - Administration, governance, oversight
7. **Business_Vision** - Strategy, business model, market analysis
8. **Technical_Architecture** - System design, deployment, infrastructure
9. **State_Management** - State tracking, transitions, consistency
10. **Logic_Flows** - Decision making, workflow orchestration
11. **Security** - Authentication, authorization, compliance
12. **Operations** - Deployment procedures, monitoring, maintenance

Plus: **UNCATEGORIZED** (fallback for ambiguous content)

### 13 Categories:
1. **PHILOSOPHY** - Principles, values, design thinking
2. **ARCHITECTURE** - System design, component interaction
3. **OPERATIONS** - Procedures, deployment, maintenance
4. **GOVERNANCE** - Policies, permissions, audit
5. **SECURITY** - Safety, encryption, access control
6. **ECONOMICS** - Business model, pricing, revenue
7. **TEMPORAL** - Time-based logic, staleness, decay
8. **STRATEGY** - Market positioning, competitive analysis
9. **SPECIFICATION** - Requirements, API contracts
10. **IMPLEMENTATION** - Code, algorithms, concrete solutions
11. **TESTING** - Test strategies, quality assurance
12. **DOCUMENTATION** - Guides, references, explanations
13. **RESEARCH** - Experiments, analysis, investigations

Plus: **UNCATEGORIZED** (fallback)

---

## Content Distribution by Subsystem

| Subsystem | Segments | Percentage | Top Shard |
|---|---|---|---|
| Tools | 15,208 | 27.6% | IMPLEMENTATION_shard_001.md (~8MB) |
| Task | 8,582 | 15.6% | IMPLEMENTATION_shard_001.md |
| Operations | 6,197 | 11.3% | OPERATIONS_shard_001.md |
| Agent | 4,598 | 8.4% | ARCHITECTURE_shard_001.md |
| Technical_Architecture | 4,162 | 7.6% | ARCHITECTURE_shard_001.md |
| State_Management | 3,865 | 7.0% | ARCHITECTURE_shard_001.md |
| Memory | 3,529 | 6.4% | IMPLEMENTATION_shard_001.md |
| UNCATEGORIZED | 2,299 | 4.2% | UNCATEGORIZED_shard_001.md |
| Business_Vision | 2,245 | 4.1% | STRATEGY_shard_001.md |
| Security | 1,959 | 3.6% | SECURITY_shard_001.md |
| Polaris | 1,397 | 2.5% | IMPLEMENTATION_shard_001.md |
| Admin | (remainder) | ~1% | Various |
| Logic_Flows | (remainder) | ~1% | Various |

---

## Content Distribution by Category

| Category | Segments | Percentage | What's Inside |
|---|---|---|---|
| IMPLEMENTATION | 32,261 | 58.6% | Actual code, algorithms, concrete solutions |
| OPERATIONS | 6,717 | 12.2% | Deployment procedures, docker configs |
| ARCHITECTURE | 5,492 | 10.0% | System design, component relationships |
| STRATEGY | 4,234 | 7.7% | Market analysis, business model |
| GOVERNANCE | 1,858 | 3.4% | Policies, permissions, audit trails |
| SECURITY | 1,449 | 2.6% | Authentication, encryption, compliance |
| DOCUMENTATION | (remainder) | ~2% | Guides, READMEs, explanations |
| RESEARCH | (remainder) | ~1% | Experiments, analysis |
| TESTING | (remainder) | <1% | Test strategies |

**Key insight:** 58.6% of ingested content is IMPLEMENTATION (actual code), not design/docs.

---

## How to Query the Substrate

### Method 1: Tracking Logs (What's Been Processed)

**View processed files:**
```bash
cat /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/PROCESSED_FILES.log
```
- Shows all 152 files that have been successfully processed
- Full absolute paths

**Query Brain log (all extractions):**
```bash
cat SUBSTRATE_BRAIN.jsonl | jq '.source_file_full_path' | sort -u
```
- 55,041 extraction events logged
- Each has: timestamp, source_file, traceability_id, subsystem, category, success

**Find specific subsystem/category:**
```bash
cat SUBSTRATE_BRAIN.jsonl | jq 'select(.subsystem=="Agent" and .category=="ARCHITECTURE")'
```

**Count extractions per subsystem:**
```bash
cat SUBSTRATE_BRAIN.jsonl | jq -r '.subsystem' | sort | uniq -c | sort -rn
```

### Method 2: Shard Files (Read Organized Content)

**Shard path pattern:**
```
/HaiberDyn-Authority/Substrate/{SUBSYSTEM}/docs/{CATEGORY}/{CATEGORY}_shard_NNN.md
```

**Examples:**
- `/Substrate/Tools/docs/IMPLEMENTATION/IMPLEMENTATION_shard_001.md` (~8MB, highest density)
- `/Substrate/Agent/docs/ARCHITECTURE/ARCHITECTURE_shard_001.md`
- `/Substrate/Technical_Architecture/docs/ARCHITECTURE/ARCHITECTURE_shard_001.md`

**Each segment has traceability header:**
```markdown
---
TRACEABILITY_ID: 72403980-1766800245146
SOURCE: /mnt/c/HaiberDyn-Local/github/CHUNK_3_TOOLS_CAPABILITY.txt
CHUNK: 0
SPAN: Tools/IMPLEMENTATION
---

[original content - never modified by LLM]
```

### Method 3: Semantic Search (Coming - Needs Qdrant)

**Once integrated:**
```python
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

# Query substrate
results = query_substrate(
    question="How does the capability system work?",
    subsystem="Tools",
    category="IMPLEMENTATION",
    limit=10
)
```

**What's missing right now:**
- Qdrant container not running
- Embeddings computed but NOT indexed
- SubstrateLoom generates embeddings (nomic-embed-text) but only writes to markdown
- No retrieval API for agents

---

## What the Key Shards Contain

### Tools/IMPLEMENTATION (15,208 segments)

**Highest-value content from 500-line sample:**
1. **CHUNK_3_TOOLS_CAPABILITY.txt** - Overview of 50+ tools
   - Capability tags: SAFE, CODE_EXECUTION, NETWORK_ISOLATED, CRYPTO
   - Permission checking before execution
   - Access control rules
   - Full audit trail

2. **CODE_HISTORY_RECONSTRUCTOR.py** - Git forensics tool
   - Tracks file versions through history
   - Finds deleted code paths
   - Focuses on critical deletions (Substrate/Polaris/Echo)

3. **CoreTools/** - Simple tool examples
   - tool_2.py: Memory search operations
   - tool_3.py: Task queue management
   - tool_4.py: Event logging with timestamps
   - tool_5.py: Configuration management
   - tool_6.py: Data validation against schemas
   - tool_8.py: HTTP API client

4. **AdminTerminal/backend/agent_api.py** - Agent monitoring
   - EscalatedFact model (low-confidence facts needing review)
   - StalenessAlert system (domain-specific decay rates)
   - FastAPI endpoints for agent management
   - Mock data store (will be replaced with real agent manager)

**Key themes:**
- Capability-based permission system is core
- Tools are pre-registered, permission-checked
- Different agents have different capability levels
- Full audit trail of tool usage

### Task/IMPLEMENTATION (8,582 segments)

**Highest-value content from 500-line sample:**
1. **CloudSyncDaemon.py** - Background synchronization
   - Daemon pattern for recurring tasks
   - Configurable sync intervals

2. **CoreTools/tool_3.py** - Task queue basics
   - `add_task()`, `list_tasks()` functions
   - Simple list-based queue

3. **AdminTerminal backend** (repeated from Tools)
   - Agent status tracking (state, current_task, last_activity)
   - Task execution metrics (success_rate, error_rate)
   - Escalation queue management
   - Priority-based task routing

4. **Polaris** - MCP integration details
   - Deployment instructions for docker-compose
   - Integration with Copilot (how to use @polaris)
   - MCP request flow: User → Copilot → Polaris → Substrate
   - Task creation via MCP tools

5. **NaturalAssistant strategic analysis**
   - Language learning module design
   - Knowledge requirements (real-world vs. domain-specific)
   - Scheduling needs (real-world time + player timezone)

**Key themes:**
- Task routing through Polaris MCP bridge
- Admin API for agent lifecycle management
- Escalation workflow for low-confidence decisions
- Integration with Claude Desktop via stdio

### Technical_Architecture/ARCHITECTURE (4,162 segments)

**Highest-value content from 500-line sample:**
1. **HAIBERDYN_ARCHITECTURE_v3/README.md** - System overview
   - Vision: Substrate as portable innovation factory
   - Products: NaturalAssistant (Siri/Alexa competitor)
   - Deployment: Laptop → Jetson → Cloud
   - Security: Compartmentalization at every layer
   - Key concepts: Substrate, Auxilium, Persona Agents, Edge/Cloud

2. **NaturalAssistant/HANDOFF.md** - Strategic decisions
   - Wedge strategy: EVE Module 1 → Senior Module 2 → Mental Health Module 3
   - Financial projections: Month 8 ($500K-1.5M), Month 12 ($13.5M-27M+)
   - Two-brain cognitive architecture (Constraint Model + Creative Model)
   - Wearable cognitive aid as healthcare opportunity

3. **NaturalAssistant/IDEATION_READY.md** - Module brainstorming
   - 8+ module concepts (EVE, Senior, Mental Health, Career, Language, Grief, Wearable)
   - Two-brain system design (safety + creativity simultaneously)
   - Architecture decision state

4. **NaturalAssistant/INDEX.md** - Navigation guide
   - Decision status tracking
   - Upcoming documents to create
   - Key metrics and timelines
   - Module prioritization questions

5. **NaturalAssistant/SESSION_FINAL_CHECKLIST.md** - Progress tracking
   - Two-brain architecture locked (concept)
   - Platform thinking over product thinking
   - Real-world knowledge foundational (not optional)

**Key themes:**
- Platform strategy: Multiple AI companion modules on shared substrate
- Two-brain architecture: Separate models for safety vs. creativity
- Modularity: 3-4 week cycles to add new companions
- Financial model: $10-500/mo per user per module
- Wedge strategy: Each module funds next module development

---

## Cross-Reference Guide: "Where to Find X"

**Q: How does the capability system work?**
→ `Substrate/Tools/docs/IMPLEMENTATION/IMPLEMENTATION_shard_001.md` (CHUNK_3_TOOLS_CAPABILITY)

**Q: What agent types exist?**
→ `Substrate/Agent/docs/ARCHITECTURE/ARCHITECTURE_shard_001.md` (needs exploration)
→ `/HaiberDyn/Substrate/ToolShed/__init__.py` (actual code: AgentType enum)

**Q: How does Polaris route MCP requests?**
→ `Substrate/Task/docs/IMPLEMENTATION/IMPLEMENTATION_shard_001.md` (Polaris sections)
→ `/HaiberDyn/Polaris/README.md` (actual code)

**Q: What's the two-brain architecture?**
→ `Substrate/Technical_Architecture/docs/ARCHITECTURE/ARCHITECTURE_shard_001.md` (NaturalAssistant sections)

**Q: What's the financial model?**
→ `Substrate/Business_Vision/docs/STRATEGY/STRATEGY_shard_001.md` (likely location, needs read)
→ `Substrate/Technical_Architecture/docs/ARCHITECTURE/` (NaturalAssistant HANDOFF.md sections)

**Q: How does memory tiering work?**
→ `Substrate/Memory/docs/ARCHITECTURE/ARCHITECTURE_shard_001.md` (needs exploration)
→ `Substrate/Memory/docs/IMPLEMENTATION/IMPLEMENTATION_shard_001.md` (needs exploration)

**Q: What security model exists?**
→ `Substrate/Security/docs/SECURITY/SECURITY_shard_001.md` (needs exploration)
→ `Substrate/Security/docs/ARCHITECTURE/ARCHITECTURE_shard_001.md` (needs exploration)

---

## What's NOT in the Substrate Yet

**748 unprocessed files (83%)** including:
- Potentially: docker-compose.yml
- Potentially: More ToolShed implementation files
- Potentially: agent-task-router code (broken container)
- Potentially: Recent git commits context
- Potentially: Phase 4 implementation files

**How to check what's missing:**
```bash
# Files in manifest but not processed
comm -23 \
  <(jq -r '.[]' substrate_manifest.json | sort) \
  <(cat PROCESSED_FILES.log | sort)
```

---

## Classification Error Patterns

**From SUBSTRATE_CLASSIFICATION_ERRORS.jsonl (401 errors):**

**Common LLM mistakes:**
- Inventing categories: "TAM", "REVENUE_MODEL", "STATISTICS"
- Confusing subsystem/category: "documentation" (category) as subsystem
- Composite names: "VALUES_AND_Ethical_CONSIDERATIONS", "REVENUE_PROJECTIONS"

**Correction mappings added:**
```python
SUBSYSTEM_MAPPINGS = {
    "documentation": "UNCATEGORIZED",  # Category, not subsystem
    "strategy": "UNCATEGORIZED",
    "agent task system": "Agent",
    "decision_making": "Logic_Flows",
}

CATEGORY_MAPPINGS = {
    "business_vision": "STRATEGY",
    "ideas_generation": "RESEARCH",
    "logic_flows": "IMPLEMENTATION",
}
```

**Error rate:** 0.7% (401/55,041)

**Quality control:** Explicit error logging (not silent fallback to UNCATEGORIZED)

---

## Shard File Locations (Full Paths)

**Base directory:** `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/Substrate/`

**Example paths:**
```
Substrate/
├── Admin/
│   └── docs/
│       ├── DOCUMENTATION/DOCUMENTATION_shard_001.md
│       ├── IMPLEMENTATION/IMPLEMENTATION_shard_001.md
│       └── OPERATIONS/OPERATIONS_shard_001.md
├── Agent/
│   └── docs/
│       ├── ARCHITECTURE/ARCHITECTURE_shard_001.md
│       └── RESEARCH/RESEARCH_shard_001.md
├── Tools/
│   └── docs/
│       └── IMPLEMENTATION/
│           ├── IMPLEMENTATION_shard_001.md (8MB)
│           └── IMPLEMENTATION_shard_002.md (auto-rotated)
└── [etc. for all 12 subsystems]
```

**Shard auto-rotation:** 8MB limit per file, increments to `_shard_002.md`, `_shard_003.md`, etc.

---

## Next Steps for Knowledge Substrate

1. **Wait for SubstrateLoom completion** - 748 files remaining (actively processing)
2. **Add Qdrant vector database** - Enable semantic search over segments
3. **Integrate retrieval API** - Let agents query "what does X say about Y?"
4. **Add RAGAS evaluation** - Measure classification accuracy systematically
5. **Create query helper scripts** - Make it easy to search substrate from command line

---

## Key Takeaway

**The substrate is 17% complete but already contains:**
- 55,041 segments of knowledge
- 167 organized shard files
- Comprehensive coverage of Tools, Task, Operations subsystems
- Architectural vision for NaturalAssistant platform
- Financial model and module strategy
- MCP integration design

**What makes it valuable:**
- Audit-grade provenance (every segment traceable to source)
- Semantic-aware chunking (DBSCAN clustering)
- Zero API costs (local Ollama)
- Fail-fast quality (explicit errors, no silent degradation)

**What's missing:**
- Vector search (can't semantically query yet)
- 83% of workspace not yet processed
- No retrieval interface for agents



<!-- BLOCK_SEPARATOR -->

# Key Takeaway

> **TAGS**: technical_architecture/implementation (1.00), state_management/temporal (0.30), operations/deployment (0.20)

> **TYPE**: detail

---

**Last Updated:** December 27, 2025
**Next Review:** After SubstrateLoom batch completes OR Qdrant integration

