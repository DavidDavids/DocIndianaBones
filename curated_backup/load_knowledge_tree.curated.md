<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/load_knowledge_tree.md
PROCESSED: 2026-01-17T04:30:17.420405
NOTE: Original source file may no longer exist at this location.
-->

# Knowledge Tree - Agent Navigation Index

> **TAGS**: technical_architecture/architecture (1.00), agent/philosophy (0.30), memory/governance (0.20)

> **TYPE**: ambiguous

# Knowledge Tree - Agent Navigation Index

**Purpose:** When you say "We're working on POLARIS now", I read this file to find the reading order and branch to all relevant docs.

**Format:** Each section is a **topic** with a **file chain** - read top to bottom when that topic is active.

---

## POLARIS (MCP Server + Task System)

**When to load:** "We're working on POLARIS" / "Build POLARIS" / Task involves TASK-POL-*

**Read in order:**
1. [POLARIS_DOCUMENTATION_INDEX.md](POLARIS_DOCUMENTATION_INDEX.md) - Navigation guide, understand structure
2. [POLARIS_TWO_BATCH_EXECUTIVE_SUMMARY.md](POLARIS_TWO_BATCH_EXECUTIVE_SUMMARY.md) - Both batches overview
3. [HaiberDyn/tools/mcp_servers/polaris/START_HERE.md](HaiberDyn/tools/mcp_servers/polaris/START_HERE.md) - Why 9 layers matter
4. [HaiberDyn/tools/mcp_servers/polaris/BATCH_ARCHITECTURE.md](HaiberDyn/tools/mcp_servers/polaris/BATCH_ARCHITECTURE.md) - Python package structure
5. [tasks/definitions/SUBSTRATE-BATCH-001.md](tasks/definitions/SUBSTRATE-BATCH-001.md) - Tasker system (foundation)
6. [tasks/definitions/POLARIS-BATCH-002.md](tasks/definitions/POLARIS-BATCH-002.md) - MCP server & tools (build on Substrate)

**Related context:**
- Task routing: [TASK_ROUTER_IMPLEMENTATION_GUIDE.md](TASK_ROUTER_IMPLEMENTATION_GUIDE.md)
- Current status: [WHERE_I_AM_AT.md](WHERE_I_AM_AT.md)
- Validation: [TASKROUTER_VS_CODE_ONLY.md](TASKROUTER_VS_CODE_ONLY.md)

**Storage/Data:**
- Persistent data: `/HaiberDyn/Operational_Data/polaris/`
- Code: `/HaiberDyn/tools/mcp_servers/polaris/`
- Substrate: `/HaiberDyn_Substrate/agent_task_system/`

---

## ECHO (Memory + Agent + Admin)

**When to load:** "We're working on ECHO" / "Echo setup" / "Memory system"

**Read in order:**
1. [README.md](README.md) - System architecture overview (lines 14-130)
2. [docs/ECHO_QUICK_START.md](docs/ECHO_QUICK_START.md) - Getting started
3. [setup_echo_master_spec.sh](setup_echo_master_spec.sh) - Phase specs (lines 1-100)
4. [echo_docs/](echo_docs/) - Phase-specific specs (spec_phase1.md through spec_phase8.md)
5. [Echo_Memory/GROUNDING_MEMORIES_DESIGN.md](Echo_Memory/GROUNDING_MEMORIES_DESIGN.md) - Agent constitution

**Components:**
- Memory API: `Echo_Memory/`
- Admin UI: `Echo_Admin/`
- Agent CLI: `Echo_Agent/`
- Pipes (WebUI): `Pipes/`

**Storage:**
- Memory data: `/data/` (Docker) or `Echo_Memory/data/` (local)
- Configuration: `Echo_Admin/stack_config.py`

---

## SUBSTRATE (Task System Foundation)

**When to load:** "We're working on SUBSTRATE" / "Task system" / Understanding Tasker

**Read in order:**
1. [MASTER_KNOWLEDGE_INDEX.md](MASTER_KNOWLEDGE_INDEX.md) - Current state of all systems
2. [tasks/definitions/SUBSTRATE-BATCH-001.md](tasks/definitions/SUBSTRATE-BATCH-001.md) - Complete Substrate spec
3. [HaiberDyn_Substrate/](HaiberDyn_Substrate/) - Existing task_system code

**Related:**
- Task router: [TASK_ROUTER_IMPLEMENTATION_GUIDE.md](TASK_ROUTER_IMPLEMENTATION_GUIDE.md)
- Current implementation: `/HaiberDyn_Substrate/agent_task_system/`

---

## STORAGE + BACKUP (Confetti + Cloud)

**When to load:** "We're working on STORAGE" / "Backup system" / "Cloud sync"

**Read in order:**
1. [BACKUP_STORAGE_PLAN.md](BACKUP_STORAGE_PLAN.md) - Complete storage architecture
2. [MASTER_KNOWLEDGE_INDEX.md](MASTER_KNOWLEDGE_INDEX.md) - Lines about Confetti (see line 136-164)
3. [CloudSyncDaemon/cloud_sync_daemon.py](CloudSyncDaemon/cloud_sync_daemon.py) - Sync implementation
4. [ConfettiEncryption/confetti_encryption.py](ConfettiEncryption/confetti_encryption.py) - Encryption system

**Data locations:**
- OneDrive sync: `/mnt/c/Users/cmast/OneDrive/HaiberDyn/`
- Google Drive (API): `/mnt/c/Users/cmast/GoogleDrive/HaiberDyn/`
- Polaris data (local): `/HaiberDyn/Operational_Data/polaris/`

---

## HAIBERDYN CORE (Philosophy + Strategy + Structure)

**When to load:** "We're working on HAIBERDYN strategy" / "Understand the vision" / "Documentation organization"

**Read in order:**
1. [TO_THE_AGENTS.md](TO_THE_AGENTS.md) - Philosophy + principles (foundational)
2. [HAIBERDYN_PHILOSOPHY_DOCTRINE.md](HAIBERDYN_PHILOSOPHY_DOCTRINE.md) - Deep principles
3. [HaiberDyn/Core_Documentation/CHARTER.md](HaiberDyn/Core_Documentation/CHARTER.md) - Governance
4. [HAIBERDYN_IP_AND_PUBLISHING_STRATEGY.md](HAIBERDYN_IP_AND_PUBLISHING_STRATEGY.md) - IP strategy
5. [HaiberDyn_Docs_Reorganized/](HaiberDyn_Docs_Reorganized/) - Business + operational docs

**Strategic:**
- Project Nexus: `/Project-Nexus/`
- Tools: `/HaiberDyn/tools/`
- Research: `/HaiberDyn/Research_and_Development/`

---

## PROJECT-NEXUS (MCP + Orchestration Research)

**When to load:** "We're working on PROJECT-NEXUS" / "MCP research" / "Multi-agent orchestration"

**Read in order:**
1. [Project-Nexus/](Project-Nexus/) - Scripts and research
2. [MULTI_AGENT_RESEARCH_SUMMARY.md](MULTI_AGENT_RESEARCH_SUMMARY.md) - Findings
3. [MULTI_AGENT_CONCURRENT_EXECUTION_RESEARCH.md](MULTI_AGENT_CONCURRENT_EXECUTION_RESEARCH.md) - Execution patterns

---

## DECISION + ARCHITECTURE (Frameworks + Validation)

**When to load:** "Review our architecture" / "Decision framework" / "Governance"

**Read in order:**
1. [ARCHITECTURAL_DECISION_FRAMEWORK_VALIDATION.md](ARCHITECTURAL_DECISION_FRAMEWORK_VALIDATION.md)
2. [GOVERNANCE_FRAMEWORK_COMPLETE.md](GOVERNANCE_FRAMEWORK_COMPLETE.md)
3. [COST_OF_CHANGE_RESEARCH_COMPLETE.md](COST_OF_CHANGE_RESEARCH_COMPLETE.md)

---

## HOW TO USE THIS FILE

**Step 1: You say magic phrase**
```
"We're working on POLARIS now"
OR
"Load POLARIS knowledge"
OR
"POLARIS context"
```

**Step 2: I read this file, find the POLARIS section**

**Step 3: I read files in order (top to bottom)**

**Step 4: I now have complete context for POLARIS work**

**Step 5: You ask me to build/debug/explain something**

---

## MACHINE PARSING

Sections are delimited by `## TOPICNAME` headers.  
File chains are in numbered lists.  
Related files are in **Related context** or **Related** subsections.  
Storage locations are in **Storage** or **Data locations** subsections.

When updating: Add new TOPICNAME section, or append file to existing chain.

---

**Last updated:** December 20, 2025

