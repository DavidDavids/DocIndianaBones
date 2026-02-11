<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/SESSION_KNOWLEDGE_TOOLSHED_ARCHITECTURE.md
PROCESSED: 2026-01-17T16:55:23.831768
NOTE: Original source file may no longer exist at this location.
-->

# Session Knowledge: Architecture Refactor & ToolShed Discovery

> **TAGS**: technical_architecture/architecture (1.00), memory/implementation (0.80), logic_flows/requirements (0.60)

> **TYPE**: ambiguous

# Session Knowledge: Architecture Refactor & ToolShed Discovery
**Date:** December 21, 2025  
**Status:** Active Learning → Implementation  
**Key Discovery:** Substrate Layer 4 (ToolShed) must be independent tool registry with permission gating

---

## CRITICAL ARCHITECTURE PRINCIPLES LEARNED

### 1. Three-Layer Substrate Model (Validated)
```
Layer 1: Polylinguistics (communication)
Layer 2: Memory System (context + graph) 
Layer 3: Agent System (governance)
Layer 4: ToolShed (capabilities) ← NOT YET IMPLEMENTED
Layer 5: Graph Layer (discovery)
```

**Key Insight:** ToolShed is NOT embedded in agents. It's a separate, injectable layer.

### 2. What ToolShed IS
- **Independent registry** of available tools
- **Permission/governance system** that gates access
- **Executor** that runs tools (not the agent itself)
- **Dependency injection pattern** - agents declare needs at startup, ToolShed provides filtered set

### 3. What ToolShed IS NOT
- ❌ Coded directly in agents
- ❌ Same for all agent instances
- ❌ Exposed directly to external callers
- ❌ Part of Polaris (Polaris is thin - just IDE bridge)

---

## CURRENT STATE: SCATTERED TOOLS

**Where tools currently live (WRONG):**
1. `CoreTools/` - stub implementations (simple dict)
2. `HaiberDyn/Polaris/request_router.py` - actual upload_document, search_memory handlers
3. `HaiberDyn/tools/mcp_servers/polaris/` - task routing logic

**Problem:** Tools scattered across 3 locations with no unified governance or permission system.

---

## REFACTORED ARCHITECTURE (THIS SESSION)

### What We Built
1. **Polaris → Thin wrapper**
   - Removed embedded TaskManager, YamlBackend, etc.
   - Now just routes IDE messages to agent-task-router via AgentMessage
   - ~4KB actual code

2. **Messaging Layer**
   - AgentMessage dataclass with msgpack serialization
   - MessageConverter for msgpack ↔ YAML (audit trail)
   - StructlogObservationBackend with async logging

3. **agent-task-system → Core Logic**
   - Restored from git history
   - Houses core task management
   - Will become home of ToolShed

4. **Network Isolation**
   - Public network: Traefik + Polaris only
   - Internal network: agent-task-router + substrate-memory only
   - substrate-memory NO Traefik labels (not exposed)
   - Forces all calls through intended paths

---

## THE TOOLSHED DESIGN (TO BUILD)

### Structure
```
HaiberDyn/Substrate/ToolShed/
├── __init__.py
├── registry.py           # Tool catalog + metadata
├── permissions.py        # Auth gates (role-based)
├── executor.py          # Execute tools safely
└── tools/
    ├── upload_document.py
    ├── search_memory.py
    ├── create_task.py
    └── [others TBD]
```

### Key Concept: Agent Instance Types
**external-agent-router instance:**
- Tools: query_memory, create_task, get_task_status
- Memory access: filtered (can't see internal memories)
- Restrictions: gated by external-agent permission role

**internal-agent-router instance:**
- Tools: ALL available tools
- Memory access: full (internal memories visible)
- Restrictions: none (internal context)

### Dependency Injection Flow
```
Agent boots → requests tools: ["query_memory", "create_task"]
  ↓
ToolShed checks: agent role = "external" ?
  ↓
ToolShed returns: filtered tool set with permission gates built-in
  ↓
Agent instance receives tools ready to execute
  ↓
search_memory filters results: only show non-internal memories
```

### search_memory Permission Example
```python
# ToolShed provides different search_memory implementations

# For external agents:
def search_memory_external(query):
    # Filters: NOT internal, NOT restricted, NOT confidential
    return memory.search(query, filter_func=is_public)

# For internal agents:
def search_memory_internal(query):
    # No filtering - full access
    return memory.search(query)
```

---

## TOOL LOGIC MIGRATION PLAN

### Current Implementation Locations (TO MOVE)
1. **request_router.py** (`_upload_document_to_memory`, `_search_memory_handler`, etc.)
   - Extract to `ToolShed/tools/upload_document.py`
   - Extract to `ToolShed/tools/search_memory.py`

2. **CoreTools/** (stub implementations)
   - Replace with ToolShed tools

3. **mcp_servers/polaris/task_router.py** (task routing logic)
   - Move to ToolShed (task execution tools)

### Key Principle
**Polaris does NOT contain tool logic.** It:
- Routes IDE messages to agent-task-router
- agent-task-router asks ToolShed: "what tools can I execute?"
- ToolShed provides filtered tools with permission gates
- Polaris calls tools via the agent-task-router instance

---

## MESSAGING FLOW (NOW CORRECT)

```
VS Code 
  ↓ (IDE command)
Polaris (thin wrapper) :8000
  ↓ (AgentMessage via HTTP)
agent-task-router :8001
  ↓ (route by message_type)
ToolShed.execute(tool_name, payload, agent_role)
  ↓ (permission check + execution)
substrate-memory :8000 (if needed)
  ↓ (return result)
Polaris
  ↓ (format for IDE)
VS Code
```

---

## PERMISSIONS MODEL (TO IMPLEMENT)

### Role-Based Access
```python
ROLES = {
    "external-agent": {
        "tools": ["query_memory", "create_task", "get_task_status"],
        "memory_access": "public_only",
        "restrictions": ["no_internal_memory", "no_system_info"]
    },
    "internal-agent": {
        "tools": ["*"],  # All tools
        "memory_access": "full",
        "restrictions": []
    }
}
```

### Tool Definition
```python
@dataclass
class Tool:
    name: str
    implementation: Callable
    required_role: str
    description: str
    parameters: Dict[str, str]
    
    def execute(self, payload, agent_role):
        if not has_permission(agent_role, self.required_role):
            raise PermissionDenied(f"{agent_role} cannot execute {self.name}")
        return self.implementation(**payload)
```

---

## WHAT WE NOW KNOW (VALIDATION AGAINST DOCS)

1. ✅ **ToolShed is Layer 4 of Substrate** (from VALIDATION_Q3_PRODUCT_STRUCTURE.md)
2. ✅ **Uses permission gating** (from VALIDATION_Q2_TOOL_FRAMEWORK.md)
3. ✅ **Separate from agents** (architectural principle)
4. ✅ **Injected at runtime** (from this session's architectural analysis)
5. ✅ **Different instances have different tool sets** (external vs internal)

---

## NEXT STEPS (BUILD PHASE)

1. Create `HaiberDyn/Substrate/ToolShed/` module
2. Build registry with role-based permissions
3. Extract tool logic from request_router.py
4. Update agent-task-router to use ToolShed
5. Update Polaris to call router (which calls ToolShed)
6. Wire dependency injection at agent startup
7. Test with external vs internal agent instances

---

## CONTAINER SIZES (FINALIZED)
| Service | Size | Status |
|---------|------|--------|
| substrate-memory | 76.3MB | ✅ Approved |
| agent-task-router | 78.6MB | ✅ Approved |
| polaris-mcp | 76.2MB | ✅ Approved |

---

## CRITICAL SUCCESS FACTORS

- ToolShed must be independent (not embedded in agents)
- Permissions enforced at execution time (not just registry)
- Dependency injection at startup (agent declares needs)
- search_memory filters by agent role (external can't see internal)
- Polaris stays thin (no tool logic)
- All tool calls go through agent-task-router instance

