<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/POLARIS_CONVERTER_INTEGRATION.md
PROCESSED: 2026-01-17T04:30:17.438222
NOTE: Original source file may no longer exist at this location.
-->

# Polaris Task Converter Integration Guide

> **TAGS**: polaris/integration (1.00), technical_architecture/architecture (0.80), operations/implementation (0.20)

> **TYPE**: detail

# Polaris Task Converter Integration Guide

## Current Status

✅ **CONVERTER CODE CREATED**: `polaris_simplifier.py` - Full bidirectional conversion
✅ **MCP TOOLS UPDATED**: Added 3 new simplified format tools to `mcp_task_server.py`
✅ **DOCUMENTATION**: Complete specification and usage guide available

⏳ **PENDING**: Substrate TaskManager integration (to enable full flow)

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│ VS Code Copilot Chat                                         │
│ User: @polaris show me pending tasks                        │
└────────────────────────────┬────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│ MCP Server (mcp_task_server.py)                             │
│ - list_pending_tasks (GitHub issues)                        │
│ - get_task_details (markdown specs)                         │
│ - claim_task (update GitHub labels)                         │
│ - complete_task (post results)                              │
│ ─────────────────────────────────────────────────────────── │
│ NEW SIMPLIFIED FORMAT TOOLS:                                │
│ - list_tasks_simplified ← Returns human-friendly format     │
│ - get_task_simplified ← Individual task in Tasker format    │
│ - create_task_simplified ← Accept task from human           │
└────────────────┬─────────────────────────────┬──────────────┘
                 │                             │
          (GitHub Issues)              (Simplified Format)
                 │                             │
                 ▼                             ▼
┌──────────────────────────┐  ┌──────────────────────────────┐
│ GitHub Task Queue        │  │ Polaris Simplifier           │
│                          │  │ (polaris_simplifier.py)      │
│ - Issues as tasks        │  │                              │
│ - Labels for status      │  │ simplify_task()      ────┐   │
│ - Comments for results   │  │ internalize_task() ──┐   │   │
└──────────────────────────┘  └──────────────────────┼───┼───┘
                                                     │   │
                                   (9-layer ↔ Simplified)
                                                     │   │
                                       PENDING:──────┼───┘
                                                     │
                                       ┌─────────────▼──────────┐
                                       │ Substrate TaskManager  │
                                       │ (BATCH-001)            │
                                       │                        │
                                       │ - Task model (9-layer) │
                                       │ - Storage backends     │
                                       │ - Executor/Observer    │
                                       └────────────────────────┘
```

---

## The Two Tool Sets

### Original Tools (GitHub-Based)

These still work as before, reading from GitHub issues:

1. **`list_pending_tasks`** → Gets GitHub issues with "gpt4o-task" and "pending" labels
2. **`get_task_details`** → Reads `tasks/definitions/TASK-NNN-details.md`
3. **`claim_task`** → Updates GitHub issue: removes "pending", adds "processing"
4. **`complete_task`** → Posts results to GitHub issue, updates labels

**User Experience:**
```
@polaris list tasks
→ Returns: [TASK-001, TASK-002, ...] (GitHub issues)

@polaris work on TASK-001
→ Gets details from tasks/definitions/TASK-001-details.md
→ Executes...
→ Posts results to GitHub issue
```

### New Simplified Tools (For Future Substrate Integration)

These will work with the Substrate TaskManager once integration is complete:

1. **`list_tasks_simplified`** → Query Substrate, return simplified Tasker format
2. **`get_task_simplified`** → Get one task, convert to simplified format
3. **`create_task_simplified`** → Accept simplified task, convert to 9-layer, store

**User Experience (Once Integrated):**
```
@polaris list tasks in simplified format
→ Returns: 
{
  "id": "TASK-001",
  "title": "Review codebase",
  "steps": [...],
  "acceptance_criteria": [...],
  "estimated_minutes": 45,
  "difficulty": "medium"
}

@polaris create a new task
  title: "Security audit"
  steps: ["Scan deps", "Check creds", "Report"]
  estimated_minutes: 120
→ Converts to 9-layer
→ Stores in Substrate
```

---

## Integration Flow: Step-by-Step

### Current State (Works)

```
User Input
  ↓
MCP Tool Call (list_pending_tasks, etc)
  ↓
GitHub Query (issues API)
  ↓
Return to Copilot (GitHub-based format)
```

### What's Needed (Pending)

```
User Input (Simplified Tasker format)
  ↓
MCP Tool Call (list_tasks_simplified, etc)
  ↓
Substrate Query (TaskManager.list_tasks)
  ↓
CONVERTER: simplify_task() ← Use this!
  ↓
Return to Copilot (Simplified format)
```

### Complete Flow (Future)

```
┌─────────────────────────────┐
│ User Query to @polaris      │
│ "Show pending tasks"        │
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────────────────┐
│ MCP call: list_tasks_simplified()       │
└────────────┬────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────┐
│ Substrate TaskManager                   │
│ manager.list_tasks(status="pending")    │
│ Returns: 3 tasks with full 9-layer data │
└────────────┬────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────┐
│ CONVERTER: simplify_tasks(tasks)        │ ← Uses this
│ - Strip observability, swarm, agent_state
│ - Strip substrate_integration, quality  │
│ - Convert budgets.tokens → min estimates
│ - Infer difficulty from tokens          │
│ Returns: 3 tasks in Tasker format       │
└────────────┬────────────────────────────┘
             │
             ▼
┌──────────────────────────────────────────┐
│ Return to Copilot:                       │
│ [                                        │
│   {                                      │
│     "id": "TASK-001",                    │
│     "title": "Code review",              │
│     "steps": [...],                      │
│     "acceptance_criteria": [...],        │
│     "estimated_minutes": 45,             │
│     "difficulty": "medium"               │
│   },                                     │
│   ...                                    │
│ ]                                        │
└──────────────────────────────────────────┘
```

---

## File Locations

### Converter Code

- **Primary**: `/HaiberDyn/tools/mcp_servers/polaris/polaris_simplifier.py` ✅
- **Documentation**: `/HaiberDyn/tools/mcp_servers/polaris/CONVERTER_DOCUMENTATION.md` ✅

### MCP Server Integration

- **Server Code**: `/HaiberDyn/tools/mcp_servers/task_queue/mcp_task_server.py` ✅
- **Tools Updated**: `list_tools()` and `call_tool()` functions
- **New Tool Handlers**: 3 simplified format tool handlers (partially implemented)

### Substrate (For Integration)

- **Core**: `/HaiberDyn_Substrate/agent_task_system/`
- **TaskManager**: `task_manager.py`
- **Task Model**: `task_model.py` (9-layer definition)
- **Storage**: `storage/` directory (YAML backend, etc)

---

## Testing the Converter

### Unit Tests

```python
from polaris_simplifier import simplify_task, internalize_task, roundtrip_test

# Test 1: Simplify a task
internal_task = {
    "id": "TASK-001",
    "title": "Test task",
    "description": "...",
    "execution": {...},
    "budgets": {"tokens": 2500},
    ...
}
simplified = simplify_task(internal_task)
print(simplified)  # Should have id, title, steps, acceptance_criteria, etc.

# Test 2: Internalize a task
user_input = {
    "id": "TASK-002",
    "title": "New task",
    "steps": ["Step 1", "Step 2"],
    "acceptance_criteria": ["Done"],
    "estimated_minutes": 60,
    "difficulty": "medium",
    "status": "not-started"
}
internal = internalize_task(user_input)
print(internal["budgets"]["tokens"])  # Should be ~3000 (60 * 500)

# Test 3: Round-trip
recreated = roundtrip_test(original_internal_task)
assert recreated == original_internal_task  # Should be identical
```

### Integration Tests (After Substrate Integration)

```python
# Test with actual Substrate TaskManager
from HaiberDyn_Substrate.agent_task_system import TaskManager
from polaris_simplifier import simplify_tasks

manager = TaskManager()

# Create test tasks
manager.create_task({...9-layer task...})

# List and simplify
internal_tasks = manager.list_tasks()
simplified_tasks = simplify_tasks(internal_tasks)

# Verify structure
for task in simplified_tasks:
    assert "id" in task
    assert "title" in task
    assert "steps" in task
    assert "estimated_minutes" in task
    assert "difficulty" in task
```

---

## Next Steps: Wiring Substrate Integration

To complete the integration, these steps are needed:

### Step 1: Add Substrate Import to MCP Server

```python
# In mcp_task_server.py, after simplifier import
import sys
from pathlib import Path

# Add Substrate to path
substrate_path = Path(__file__).parent.parent.parent.parent / "HaiberDyn_Substrate"
sys.path.insert(0, str(substrate_path))

try:
    from agent_task_system import TaskManager
    SUBSTRATE_AVAILABLE = True
    task_manager = TaskManager()  # Initialize with appropriate storage backend
except ImportError:
    SUBSTRATE_AVAILABLE = False
    task_manager = None
```

### Step 2: Implement the Simplified Tools

Replace the placeholder implementations in `call_tool()`:

```python
elif name == "list_tasks_simplified" and SUBSTRATE_AVAILABLE:
    status_filter = arguments.get("status")
    
    # Query Substrate
    if status_filter:
        internal_tasks = task_manager.list_tasks(status=status_filter)
    else:
        internal_tasks = task_manager.list_tasks()
    
    # Simplify
    simplified_tasks = simplify_tasks(internal_tasks)
    
    return [TextContent(
        type="text",
        text=json.dumps({
            "count": len(simplified_tasks),
            "tasks": simplified_tasks
        }, indent=2)
    )]
```

### Step 3: Test End-to-End

```
@polaris list tasks in simplified format
→ Uses list_tasks_simplified
→ Queries Substrate TaskManager
→ Converts each task with simplify_task()
→ Returns simplified JSON
→ Copilot displays to user
```

---

## Design Decisions

### Why Bidirectional Conversion?

1. **Humans → Internal**: When user creates/updates tasks, need to build full 9-layer structure
2. **Internal → Humans**: When querying tasks, strip internal complexity for readability

### Why Hidden Layers?

These are strictly internal and hidden from humans:
- **observability**: Checkpoints and metrics (agent tuning data)
- **swarm**: Multi-agent coordination (agent internals)
- **agent_state**: Agent memory and learning (agent internals)
- **quality**: Test coverage and validation rules (infrastructure)
- **substrate_integration**: Meta-optimization signals (infrastructure)

**Principle**: Humans specify WHAT and SUCCESS CRITERIA. System handles HOW and WHERE.

### Why Token Budget → Minutes?

- Tokens are internal (agent resource budgets)
- Minutes are human-understandable (time estimates)
- Heuristic: ~1 minute per 500 tokens
- Conservative (overstimates slightly, safe for planning)

---

## Troubleshooting

### "simplifier not available" warning

**Cause**: `polaris_simplifier.py` not in Python path
**Fix**: Ensure file is at `/HaiberDyn/tools/mcp_servers/polaris/polaris_simplifier.py`
**Verify**: 
```bash
ls -la /HaiberDyn/tools/mcp_servers/polaris/polaris_simplifier.py
```

### Simplified tools not appearing in Copilot

**Cause**: Server needs to be reloaded
**Fix**: 
1. Restart the MCP server
2. Refresh Copilot Chat window
3. Try `@polaris help` to see updated tool list

### "Substrate integration pending" errors

**Cause**: TaskManager not initialized yet
**Fix**: Complete Step 1-3 of the wiring guide above

---

## Summary

The converter is **ready to use**. The infrastructure is in place:

- ✅ `polaris_simplifier.py` - Full implementation (412 lines)
- ✅ MCP Server updated with new tools
- ✅ Documentation complete
- ⏳ Awaits Substrate TaskManager integration

Once Substrate integration is complete, Copilot will have full access to:
- Query tasks in human-friendly format
- Create new tasks using simplified input
- Automatic conversion between formats
- Full 9-layer capability under the hood

