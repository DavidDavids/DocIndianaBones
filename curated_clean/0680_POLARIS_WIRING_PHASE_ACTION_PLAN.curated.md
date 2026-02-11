<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/POLARIS_WIRING_PHASE_ACTION_PLAN.md
PROCESSED: 2026-01-17T16:55:29.259062
NOTE: Original source file may no longer exist at this location.
-->

# POLARIS WIRING PHASE - Action Plan & Status

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), state_management/temporal (0.20)

> **TYPE**: detail

# POLARIS WIRING PHASE - Action Plan & Status

**Date:** December 20, 2025  
**Phase:** Integration & Testing (Batch 1 & 2 complete, now wiring into VS Code)  
**Status:** Ready to execute

---

## Current State Assessment

### ✅ What's Complete
- **Substrate (Batch 1):** Full 9-layer task system built and tested
  - Location: `/HaiberDyn_Substrate/agent_task_system/`
  - Exports: `TaskManager`, `Task`, `StorageBackend`, etc.
  - Status: Importable Python package, fully functional
  
- **Polaris MCP (Batch 2):** Interface layer built
  - Location: `/HaiberDyn/tools/mcp_servers/task_queue/`
  - Tools: 4 core tools (list_pending, get_details, claim, complete)
  - Status: MCP server running, integrated with GitHub

- **VS Code Configuration:** Already wired
  - File: `.vscode/settings.json`
  - Config: MCP server registered as `haiberdyn-tasks`
  - Command: `python3 /mnt/c/HaiberDyn-Local/github/mcp_task_server.py`
  - Status: Ready to test

---

## Wiring Phase - 5 Steps

### STEP 1: Wire ACTIVE_WORKFLOW_HIERARCHY into Task System
**Goal:** Make the hierarchical todo list available as tasks via MCP

**What to Do:**
1. Create `hierarchy_adapter.py` that:
   - Reads `ACTIVE_WORKFLOW_HIERARCHY.md`
   - Parses 7-category structure
   - Converts to Task objects (9-layer)
   - Stores in YAML backend (persistent)

2. Add new MCP tool: `load_workflow_hierarchy()`
   - Imports hierarchy from file
   - Populates task system
   - Returns: Task count, status summary

**File:** Create `/HaiberDyn/tools/mcp_servers/task_queue/hierarchy_adapter.py`

**Integration Point:** Call in `mcp_task_server.py` on startup

---

### STEP 2: Add Hierarchy Query Tools to MCP
**Goal:** Let Copilot query and update the hierarchy through MCP

**Tools to Add:**
1. `query_hierarchy()`
   - Query: "What's the current task status?"
   - Returns: ACTIVE_WORKFLOW_HIERARCHY formatted for reading

2. `get_task_from_hierarchy(task_id or task_name)`
   - Query: "What's Task 5 status?"
   - Returns: Full task details + dependencies

3. `update_task_status(task_id, new_status, notes)`
   - Action: "Mark Task 5 as in-progress"
   - Updates: Hierarchy file + task system
   - Persists: Auto-saves to disk

4. `show_current_position()`
   - Query: "Where are we in the workflow?"
   - Returns: Current position + blocking items + next steps

**File:** Add to `/HaiberDyn/tools/mcp_servers/task_queue/mcp_task_server.py`

---

### STEP 3: Test MCP Integration with Copilot
**Goal:** Verify Copilot can see and use Polaris tools

**Testing Checklist:**
- [ ] Start Copilot Chat in VS Code
- [ ] Type: `@polaris` (should show available tools)
- [ ] Ask: "List the current workflow hierarchy"
- [ ] Ask: "What's the status of Task 5?"
- [ ] Ask: "Mark Task 5 as in-progress"
- [ ] Verify: ACTIVE_WORKFLOW_HIERARCHY.md updates
- [ ] Verify: Changes persist after restart

**Success Criteria:**
- All 4 hierarchy tools appear in Copilot Chat
- Queries return accurate data
- Status updates work bidirectionally

---

### STEP 4: Integrate with Substrate Task System
**Goal:** Make hierarchy tasks executable through TaskManager

**What to Do:**
1. Map hierarchy items to 9-layer Tasks:
   - **Layer 1 (execution):** Strategy = sequential, timeout = per category
   - **Layer 2 (budgets):** Token budgets for each category review
   - **Layer 3 (dependencies):** Block relationships (Task 5 blocks 6, 7, etc.)
   - **Layer 4 (completion):** Criteria = all inner loops complete
   - **Layer 5 (observability):** Track category progress
   - **Layer 6 (swarm):** Which agent owns task?
   - **Layer 7 (agent_state):** Learning about document structure
   - **Layer 8 (quality):** Validation gates between categories
   - **Layer 9 (substrate_integration):** Meta-optimization for document review speed

2. Create `hierarchy_to_substrate.py`:
   - Converter: Hierarchy → Task objects
   - Preserves: All metadata, dependencies, structure
   - Stores: In YAML backend (queryable)

**File:** Create `/HaiberDyn/tools/mcp_servers/task_queue/hierarchy_to_substrate.py`

---

### STEP 5: End-to-End Test
**Goal:** Verify full workflow: Copilot → MCP → Substrate → Hierarchy

**Test Scenario:**
1. Start Copilot Chat
2. Ask: "What work needs to be done next?"
3. Copilot queries `show_current_position()` via MCP
4. Task system returns: "Task 5 (PROCESS category) is current"
5. Copilot gets task details via `get_task_from_hierarchy()`
6. Copilot works on task (e.g., annotate PROCESS section)
7. Copilot marks complete via `update_task_status()`
8. Hierarchy file updates automatically
9. Next task becomes current
10. Rinse and repeat for all remaining categories

**Success Criteria:**
- Entire workflow chain works without manual steps
- Hierarchy file stays in sync with task system
- Agent can work through multiple categories autonomously

---

## Files to Create/Modify

### NEW FILES
- [ ] `/HaiberDyn/tools/mcp_servers/task_queue/hierarchy_adapter.py` (YAML ↔ Hierarchy)
- [ ] `/HaiberDyn/tools/mcp_servers/task_queue/hierarchy_to_substrate.py` (Hierarchy → Tasks)
- [ ] `/HaiberDyn/tools/mcp_servers/task_queue/hierarchy_tools.py` (Query/update tools)

### MODIFIED FILES
- [ ] `/HaiberDyn/tools/mcp_servers/task_queue/mcp_task_server.py` (Add 4 new tools)
- [ ] `/HaiberDyn_Substrate/agent_task_system/__init__.py` (If exporting hierarchy tools)

---

## Expected Outcome

**When complete:**
- ✅ Copilot can see all workflow tasks via `@polaris`
- ✅ Copilot can query current position and status
- ✅ Copilot can update task progress automatically
- ✅ ACTIVE_WORKFLOW_HIERARCHY stays in sync with task system
- ✅ Agent can work autonomously through categories without manual tracking
- ✅ Full audit trail of all changes (via structlog)

**Result:** Freed-up agent to do actual Substrate work instead of bouncing between documents and hierarchy files.

---

## Execution Order

1. **Step 1:** Wire hierarchy into task system (30 min)
2. **Step 2:** Add query tools (30 min)
3. **Step 3:** Manual testing with Copilot (15 min)
4. **Step 4:** Integrate with Substrate 9-layer model (30 min)
5. **Step 5:** End-to-end test (15 min)

**Total:** ~2 hours to full integration

---

## Notes

- No changes to existing task_queue code structure needed
- Pure Python additions (no containers, no external services)
- Hierarchy file remains YAML + markdown (human-readable)
- All changes backward compatible with existing MCP tools
- Can be done incrementally (each step adds value)


