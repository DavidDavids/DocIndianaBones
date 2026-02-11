<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/AGENT_CONTEXT_ENTRY_POINT.md
PROCESSED: 2026-01-17T04:30:17.369169
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.80), logic_flows/requirements (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo Agent System - Context & Execution Plan

**Entry Point Document for New Agents**

---

## CONTEXT LOAD SEQUENCE

Every agent (Echo, Task Agent, etc) must load in this order:

### 1. GROUNDING (Immutable Foundation)
```
Load from memory: document:* (uploaded docs)
Load from memory: agent:echo:core_values
Load from memory: agent:rules (safety constraints)
```
→ These CANNOT be overridden by new information

### 2. ORGANIZATIONAL CONTEXT  
```
Load: haiberdyn:mission (AI-first business empire)
Load: haiberdyn:vision (5-year roadmap)
Load: business:* (current state)
Load: agent:echo:identity (who you are)
```
→ Orients agent within larger mission

### 3. TASK/WORK CONTEXT
```
Load: tasks:pending (what needs doing)
Load: directive:pending (user priority override)
Load: learning:self_reasoning:* (what worked before)
Load: audit:model_selection:* (which models worked for what)
```
→ Informs current decision-making

### 4. MEMORY (Searchable Knowledge)
```
Search with query expansion for task-relevant info
Return top 5 by relevance with actual content
Use domain keywords (HaiberDyn, Echo, revenue, etc)
```
→ Enriches reasoning with historical context

---

## AGENT ARCHITECTURE

### Echo (Master Orchestrator)
- Runs autonomy loop (60s iterations)
- Checks directives every 5s (non-blocking)
- Spawns TaskAgent on separate thread
- Monitors TaskAgent status (lightweight check)
- If directive: pause TaskAgent, handle directive, resume

### TaskAgent (Execution Worker)
- Runs long-running tasks on background thread
- Can be paused/resumed without losing state
- Stores progress to memory (checkpoint every N steps)
- Reports status to Echo on-demand
- Handles its own model selection

### Future Agents
- DocumentAgent (file analysis)
- RevenueAnalysisAgent (business metrics)
- CodeAgent (project implementation)

---

## EXECUTION PLAN - MAJOR WINS

**Phase 1: Task Agent Foundation**
- TaskAgent class with pause/resume
- State persistence (memory checkpoints)
- Thread-safe queue for directives
- Status reporting to Echo

**Phase 2: Integration**
- Echo spawns TaskAgent on thread
- Echo polls TaskAgent status (5s)
- Directive pause/resume tested

**Phase 3: Multi-Agent Ready**
- Task queue system (queue multiple tasks)
- Agent factory (spawn DocumentAgent, RevenueAgent, etc)
- Coordination layer (agents report up to Echo)

---

## CONTEXT FILES TO REFERENCE

- `/mnt/c/HaiberDyn-Local/github/Echo_Agent/echo.py` - Master loop
- `/mnt/c/HaiberDyn-Local/github/Echo_Agent/model_selector.py` - Model selection
- `/mnt/c/HaiberDyn-Local/github/Echo_Memory/memory/client.py` - Memory operations
- `/mnt/c/Users/cmast/OneDrive/HaiberDyn/Review_and_Merge/*` - Strategic vision
- `/mnt/c/HaiberDyn-Local/github/Echo_Memory/memory_config.json` - HaiberDyn config

---

## AGENT INITIALIZATION TEMPLATE

```python
class AgentBase:
    def __init__(self, agent_id, business_id, role):
        self.agent_id = agent_id
        self.business_id = business_id
        self.role = role
        self.memory = MemoryClient()
        self.ollama = OllamaClient()
        self.model_selector = ModelSelector(self.memory, self.ollama)
        
        # Load grounding
        self.grounding = self._load_grounding()
        self.org_context = self._load_org_context()
        
    def _load_grounding(self):
        """Load immutable foundation"""
        grounding = self.memory.load("document:")  # uploaded docs
        if not grounding or "error" in grounding.lower():
            grounding = ""
        return grounding
    
    def _load_org_context(self):
        """Load organizational context"""
        return {
            "mission": self.memory.load("haiberdyn:mission"),
            "business": self.memory.load(f"{self.business_id}:*"),
            "identity": self.memory.load("agent:echo:identity")
        }
    
    def search_memory(self, query):
        """Search with full context retrieval"""
        return self.memory.search(query, include_content=True, limit=5)
    
    def store_learning(self, key, value):
        """Persist learning"""
        return self.memory.store(key, value)
```

---

## TESTING CHECKLIST

- [ ] Agent loads grounding + org context on init
- [ ] Memory search returns content + relevance
- [ ] Model selector picks correct model for task
- [ ] Agent can checkpoint state to memory
- [ ] Agent can resume from checkpoint
- [ ] Directive queue works (pause/resume)

---

**Status: Ready for implementation**
**Next: Build TaskAgent class**

