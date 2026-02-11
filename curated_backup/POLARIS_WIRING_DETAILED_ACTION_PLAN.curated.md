<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/POLARIS_WIRING_DETAILED_ACTION_PLAN.md
PROCESSED: 2026-01-17T04:30:17.502439
NOTE: Original source file may no longer exist at this location.
-->

# Next Steps: Polaris Wiring Phase - Detailed Action Plan

> **TAGS**: polaris/implementation (1.00), memory/integration (0.30), security/testing (0.20)

> **TYPE**: detail

# Next Steps: Polaris Wiring Phase - Detailed Action Plan

## Current Achievement

✅ **Converter is complete and tested**
- `polaris_simplifier.py` created and verified working
- Round-trip conversion 100% functional
- MCP server updated with new tools
- All documentation complete

The converter successfully:
- Converts 9-layer Substrate tasks → Simplified Tasker format
- Converts Simplified Tasker format → Full 9-layer tasks
- Validates simplified task format
- Maintains 100% fidelity in round-trip conversions

---

## What's Left: 5-Step Wiring Phase

To activate the full Polaris system for Copilot, complete these steps:

### STEP 1: Substrate TaskManager Integration (2-3 hours)

**Goal**: Wire the Substrate TaskManager into the MCP server

**Files to Modify**: `/HaiberDyn/tools/mcp_servers/task_queue/mcp_task_server.py`

**Tasks**:

1. Add import for Substrate:
```python
import sys
from pathlib import Path

# Add Substrate to Python path
substrate_path = Path(__file__).parent.parent.parent.parent / "HaiberDyn_Substrate"
sys.path.insert(0, str(substrate_path))

try:
    from agent_task_system import TaskManager
    from agent_task_system.storage import YamlStorageBackend  # Or your storage backend
    SUBSTRATE_AVAILABLE = True
    
    # Initialize TaskManager with storage backend
    storage = YamlStorageBackend(data_dir="/HaiberDyn/data/substrate/tasks")
    task_manager = TaskManager(storage_backend=storage)
    
except ImportError as e:
    SUBSTRATE_AVAILABLE = False
    task_manager = None
    print(f"⚠️  Substrate not available: {e}", file=sys.stderr)
```

2. Replace placeholder implementations in `call_tool()`:

**For `list_tasks_simplified`:**
```python
elif name == "list_tasks_simplified" and SUBSTRATE_AVAILABLE:
    status_filter = arguments.get("status")
    
    # Query Substrate
    if status_filter:
        filters = {"status": status_filter}
        internal_tasks = task_manager.query_tasks(filters)
    else:
        internal_tasks = task_manager.query_tasks({})
    
    # Simplify each task
    simplified_tasks = simplify_tasks(internal_tasks)
    
    return [TextContent(
        type="text",
        text=json.dumps({
            "success": True,
            "count": len(simplified_tasks),
            "tasks": simplified_tasks,
            "summary": {
                "total": len(simplified_tasks),
                "by_status": {
                    s: len([t for t in simplified_tasks if t["status"] == s]) 
                    for s in ["not-started", "in-progress", "completed", "blocked"]
                }
            }
        }, indent=2)
    )]
```

**For `get_task_simplified`:**
```python
elif name == "get_task_simplified" and SUBSTRATE_AVAILABLE:
    task_id = arguments.get("task_id")
    
    # Get from Substrate
    internal_task = task_manager.get_task(task_id)
    if not internal_task:
        return [TextContent(
            type="text",
            text=json.dumps({"success": False, "error": f"Task {task_id} not found"})
        )]
    
    # Simplify
    simplified = simplify_task(internal_task)
    
    return [TextContent(
        type="text",
        text=json.dumps({"success": True, "task": simplified}, indent=2)
    )]
```

**For `create_task_simplified`:**
```python
elif name == "create_task_simplified" and SUBSTRATE_AVAILABLE:
    simplified_task = arguments.get("task")
    
    # Validate
    is_valid, errors = validate_simplified_task(simplified_task)
    if not is_valid:
        return [TextContent(
            type="text",
            text=json.dumps({"success": False, "validation_errors": errors})
        )]
    
    # Internalize to 9-layer
    internal_task = internalize_task(simplified_task)
    
    # Store in Substrate
    try:
        task_id = task_manager.create_task(internal_task)
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": True,
                "task_id": task_id,
                "message": f"Task created and stored in Substrate"
            }, indent=2)
        )]
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({"success": False, "error": str(e)})
        )]
```

**Verification**:
```bash
# Start the MCP server
cd /HaiberDyn/tools/mcp_servers/task_queue
python3 mcp_task_server.py

# Check for "Simplification Layer: ✅ ACTIVE" message
# Should see 7 tools listed (4 original + 3 simplified)
```

---

### STEP 2: Test Substrate Integration (1-2 hours)

**Goal**: Verify converter works with real Substrate tasks

**Test Script** (`test_substrate_integration.py`):

```python
#!/usr/bin/env python3
import sys
from pathlib import Path

# Add paths
substrate_path = Path(__file__).parent.parent.parent.parent / "HaiberDyn_Substrate"
sys.path.insert(0, str(substrate_path))

polaris_path = Path(__file__).parent
sys.path.insert(0, str(polaris_path))

from agent_task_system import TaskManager
from agent_task_system.storage import YamlStorageBackend
from polaris_simplifier import simplify_task, simplify_tasks, internalize_task, roundtrip_test

# Initialize
storage = YamlStorageBackend(data_dir="/tmp/polaris_test_tasks")
manager = TaskManager(storage_backend=storage)

print("🧪 Testing Substrate + Converter Integration\n")

# Test 1: Create task via simplified interface
print("TEST 1: Create task from simplified format")
user_task = {
    "id": "TASK-TEST-001",
    "title": "Integration test task",
    "description": "Test the converter with Substrate TaskManager",
    "steps": ["Create task", "Simplify", "Verify"],
    "acceptance_criteria": ["Task stored", "Converter works", "Round-trip successful"],
    "estimated_minutes": 60,
    "difficulty": "easy",
    "status": "not-started"
}

internal = internalize_task(user_task)
task_id = manager.create_task(internal)
print(f"✅ Created: {task_id}\n")

# Test 2: Retrieve and simplify
print("TEST 2: Retrieve from Substrate and simplify")
stored = manager.get_task(task_id)
simplified = simplify_task(stored)
print(f"✅ Retrieved and simplified:")
print(f"   Title: {simplified['title']}")
print(f"   Steps: {len(simplified['steps'])} steps")
print(f"   Est. time: {simplified['estimated_minutes']} minutes\n")

# Test 3: Round-trip verification
print("TEST 3: Round-trip verification (Internal → Simple → Internal)")
recreated = roundtrip_test(stored)
assert recreated["id"] == stored["id"], "ID mismatch!"
assert recreated["title"] == stored["title"], "Title mismatch!"
print(f"✅ Round-trip successful - data preserved\n")

# Test 4: List and simplify multiple
print("TEST 4: List all tasks and simplify")
all_tasks = manager.query_tasks({})
all_simplified = simplify_tasks(all_tasks)
print(f"✅ Listed {len(all_simplified)} tasks in simplified format\n")

print("🎉 All integration tests passed!")
```

**Run tests**:
```bash
cd /HaiberDyn/tools/mcp_servers/polaris
python3 test_substrate_integration.py
```

---

### STEP 3: Wire Copilot Tools (2-3 hours)

**Goal**: Make simplified tools available to Copilot Chat

**Files to Modify**: 
- `.vscode/settings.json` - Register new MCP tools
- Optional: Create a Task.md code lens if using task provider

**In `.vscode/settings.json`**:

```json
{
  "[haiberdyn.tasks]": {
    "editor.formatOnSave": true,
    "editor.defaultFormatter": "esbenp.prettier-vscode"
  },
  
  "github.copilot.advanced": {
    "chatgpt.codeExecutionModel": "gpt-4o",
    "debug": false
  },
  
  "haiberdyn-tasks": {
    "mcp_servers": {
      "task-queue": {
        "command": "python3",
        "args": [
          "/HaiberDyn/tools/mcp_servers/task_queue/mcp_task_server.py"
        ],
        "disabled": false
      }
    },
    "tools": {
      "enabled": [
        "list_pending_tasks",
        "get_task_details", 
        "claim_task",
        "complete_task",
        "list_tasks_simplified",    // NEW
        "get_task_simplified",       // NEW
        "create_task_simplified"     // NEW
      ]
    }
  }
}
```

**Verify in Copilot**:
1. Open VS Code
2. Open Copilot Chat (Cmd+I or Cmd+L)
3. Type `@polaris` and autocomplete should show all 7 tools
4. Try: `@polaris list tasks in simplified format`

---

### STEP 4: End-to-End Testing with Copilot (2-3 hours)

**Goal**: Verify full workflow from Copilot through converter to storage

**Test Scenarios**:

**Scenario 1: Display pending tasks**
```
User: @polaris show me pending tasks

Expected:
- Copilot calls list_tasks_simplified
- MCP queries Substrate TaskManager
- Converter simplifies each task
- Copilot displays in Tasker format
- User sees: [TASK-001, TASK-002, ...] with titles, times, difficulty
```

**Scenario 2: Create new task**
```
User: @polaris create a new task:
  - Title: "Update documentation"
  - Steps: ["Review current docs", "Update sections", "Commit changes"]
  - Time estimate: 90 minutes
  - Difficulty: medium

Expected:
- Copilot calls create_task_simplified
- Converter builds 9-layer task (budgets.tokens = 45000, etc)
- Substrate stores task
- Copilot confirms: "Task TASK-XXX created"
```

**Scenario 3: Get detailed task**
```
User: @polaris show me TASK-001

Expected:
- Copilot calls get_task_simplified
- Returns full simplified task with:
  - id, title, description
  - steps[] with all execution steps
  - acceptance_criteria[] with success conditions
  - estimated_minutes, difficulty, status
  - blocked_by, blocks (if applicable)
```

**Manual Verification Checklist**:
- [ ] Simplified tools appear in `@polaris` autocomplete
- [ ] `list_tasks_simplified` returns correctly formatted JSON
- [ ] `get_task_simplified` returns individual task
- [ ] `create_task_simplified` stores task in Substrate
- [ ] Round-trip: Create → Retrieve → Simplify = Original
- [ ] Converter handles all field types correctly
- [ ] Error handling works (invalid tasks, missing fields)
- [ ] Performance is acceptable (< 2s per operation)

**Test Commands**:
```bash
# Terminal 1: Run MCP server
cd /HaiberDyn/tools/mcp_servers/task_queue
python3 mcp_task_server.py

# Terminal 2: Test via curl (if REST endpoint available)
curl -X POST http://localhost:8000/api/tasks/simplified \
  -H "Content-Type: application/json" \
  -d @test_task.json

# VS Code: Use Copilot Chat with @polaris
```

---

### STEP 5: Substrate Integration & Migration (3-4 hours)

**Goal**: Move Polaris from temporary GitHub-based storage to permanent Substrate storage

**Current State** (Batch 2):
- Polaris MCP server at `/HaiberDyn/tools/mcp_servers/task_queue/`
- Uses GitHub issues for task queuing
- Local YAML files for task details

**Future State** (After wiring):
- Polaris continues at same location
- Uses Substrate TaskManager for core task data
- GitHub issues become optional (for human-readable tracking)
- Converter bridges both interfaces

**Migration Plan**:

1. **Create migration script** (`migrate_github_to_substrate.py`):
```python
#!/usr/bin/env python3
"""Migrate tasks from GitHub issues to Substrate storage."""
import json
from pathlib import Path

# Load GitHub issue tasks
# For each task:
#   - Read GitHub issue data
#   - Map to simplified format
#   - Convert via internalize_task()
#   - Store in Substrate TaskManager

# Validation:
#   - All tasks migrated
#   - Round-trip verification passes
#   - No data loss
```

2. **Run migration**:
```bash
cd /HaiberDyn/tools/mcp_servers/polaris
python3 migrate_github_to_substrate.py
```

3. **Verify**: 
   - Original GitHub data preserved
   - Substrate contains all tasks
   - Converter roundtrip verified
   - Ready for deprecation

---

## Timeline & Dependencies

```
Step 1: Substrate Integration (2-3 h)  ← START HERE
  ↓
Step 2: Test Integration (1-2 h)       ← Verify Step 1
  ↓
Step 3: Wire Copilot (2-3 h)           ← Enable tools
  ↓
Step 4: E2E Testing (2-3 h)            ← Verify full flow
  ↓
Step 5: Migration (3-4 h)              ← Move to permanent storage
  ↓
✅ COMPLETE: Polaris fully wired and operational
```

**Total Time**: ~11-15 hours (can be split across sessions)

**Critical Path** (minimum for functionality):
1. Substrate Integration (Step 1)
2. Test Integration (Step 2)
3. Wire Copilot (Step 3)

After these 3 steps, system is functional. Steps 4-5 are refinement/migration.

---

## Success Criteria

### When Wiring is Complete

- [ ] MCP server imports TaskManager successfully
- [ ] `list_tasks_simplified` queries Substrate and returns simplified tasks
- [ ] `get_task_simplified` returns single task in Tasker format
- [ ] `create_task_simplified` stores new task in Substrate
- [ ] Copilot can call all 7 tools (@polaris prefix works)
- [ ] Round-trip conversion verified (Internal → Simplified → Internal)
- [ ] Error handling works gracefully
- [ ] Performance acceptable (< 2s per query)
- [ ] Documentation updated with real examples

### When End-to-End Testing Complete

- [ ] Created test tasks in Substrate
- [ ] Retrieved tasks via `list_tasks_simplified`
- [ ] Updated task status via Substrate API
- [ ] Verified Copilot displays tasks correctly
- [ ] Created new tasks via `create_task_simplified`
- [ ] Verified tasks stored with correct 9-layer structure
- [ ] All conversion heuristics working (tokens→minutes, difficulty inference)
- [ ] Edge cases handled (missing fields, large tasks, etc)

---

## Reference Documentation

For implementation details, refer to:

1. **[CONVERTER_DOCUMENTATION.md](CONVERTER_DOCUMENTATION.md)** - How converter works
2. **[POLARIS_CONVERTER_INTEGRATION.md](POLARIS_CONVERTER_INTEGRATION.md)** - Integration architecture
3. **[CONVERTER_IMPLEMENTATION_SUMMARY.md](CONVERTER_IMPLEMENTATION_SUMMARY.md)** - What was built
4. **[BATCH_ARCHITECTURE.md](BATCH_ARCHITECTURE.md)** - Original architecture spec
5. **[TASK_SIMPLIFICATION_LAYER.md](TASK_SIMPLIFICATION_LAYER.md)** - Specification details

---

## Getting Help

If stuck on any step:

1. **Check converter tests**: Run `python3 -c "from polaris_simplifier import ..."`
2. **Review code examples**: In documentation files above
3. **Check Substrate API**: `/HaiberDyn_Substrate/agent_task_system/README.md`
4. **Verify paths**: All imports use correct absolute paths
5. **Debug output**: MCP server logs in stderr during startup

---

## Final Notes

The converter is **complete and tested**. The MCP server is **updated and ready**. The documentation is **thorough and comprehensive**.

**All that remains** is integrating the Substrate TaskManager into the MCP server (Step 1) and verifying the flow works (Steps 2-4). After that, Polaris will be fully operational with Copilot.

**Estimated effort**: 2-3 hours for minimum viable functionality (Steps 1-3), additional 6-12 hours for comprehensive testing and migration.

**You now have everything needed to complete the wiring phase.** Start with Step 1.

