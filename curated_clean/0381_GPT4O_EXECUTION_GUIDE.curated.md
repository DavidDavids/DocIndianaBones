<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/GPT4O_EXECUTION_GUIDE.md
PROCESSED: 2026-01-17T16:55:26.355237
NOTE: Original source file may no longer exist at this location.
-->

# Polaris Task System - GPT-4o Execution Guide

> **TAGS**: polaris/implementation (1.00), tools/documentation (0.70), business_vision/philosophy (0.30)

> **TYPE**: detail

# Polaris Task System - GPT-4o Execution Guide
**Status:** Ready for autonomous execution  
**Date:** 2025-12-19  
**Audience:** GPT-4o Agent  

---

## Quick Start: How to Use This Task System

### Rule #1: Never Use GitHub Issues
❌ **DO NOT** create GitHub issues  
❌ **DO NOT** post task status to GitHub  
❌ **DO NOT** reference GitHub in task tracking  

✅ **DO** work through tasks defined in `tasks/definitions/POLARIS-BATCH-001.md` (this local file)  
✅ **DO** update task status locally only  
✅ **DO** use this guide to understand requirements

---

## The Task Batch: POLARIS-BATCH-001

### What It Contains
11 detailed tasks organized into 4 phases:
- **Phase 1E1:** MCP Server (3 tasks) - Core infrastructure
- **Phase 1E2:** Cloud Sync (2 tasks) - Digital confetti cipher
- **Phase 1E3:** VS Code Integration (3 tasks) - Wiring everything
- **Phase 1E4:** Agent Enhancements (3 tasks) - Phase 2 (optional)

### Why Local-Only Tasks?
**Problem:** When using GitHub issues as task source of truth, Copilot gets confused:
- Can't distinguish between Polaris tasks and other GitHub work
- Build loop: Complete task → GitHub marks done → tries to re-execute
- Task context gets lost in issue comments

**Solution:** Tasks live in `/tasks/definitions/` on local drive:
- Clear task requirements
- No GitHub noise
- No build loop confusion
- Copilot executes once per task

---

## Execution Flow for GPT-4o

### Step 1: Read the Batch
```bash
cat /mnt/c/HaiberDyn-Local/github/tasks/definitions/POLARIS-BATCH-001.md
```
This shows all 11 tasks, their requirements, and success criteria.

### Step 2: Start with Phase 1
**Execution Order (Don't skip, don't reorder):**
1. **TASK-POLARIS-001** - Implement MCP Server
2. **TASK-POLARIS-002** - Implement Manager
3. **TASK-POLARIS-003** - Create Schema
4. **TASK-POLARIS-004** - Build Confetti Binary
5. **TASK-POLARIS-005** - Implement Sync Daemon
6. **TASK-POLARIS-006** - Update VS Code Settings
7. **TASK-POLARIS-007** - Create Tests
8. **TASK-POLARIS-008** - End-to-End Validation

### Step 3: For Each Task
1. **Read** the full task requirements
2. **Check** dependencies (what must be done first?)
3. **Implement** the exact requirements
4. **Validate** against success criteria
5. **Move to next task** (don't start Phase 2 yet)

### Step 4: Report Status
When complete, create a summary:
```
POLARIS Implementation Status
=============================

✅ TASK-POLARIS-001: MCP Server - COMPLETE
   - polaris_server.py implemented
   - All 8 tools defined
   - Tested import

✅ TASK-POLARIS-002: Manager - COMPLETE
   - master_todo_manager.py implemented
   - CRUD methods working
   - Tested with sample data

... etc
```

---

## Key Files You'll Create

### Core Implementation
1. **`HaiberDyn/tools/mcp_servers/polaris/polaris_server.py`**
   - Main MCP server (entry point for Copilot)
   - ~200-300 lines

2. **`HaiberDyn/tools/mcp_servers/polaris/master_todo_manager.py`**
   - Business logic for CRUD operations
   - ~300-400 lines

3. **`HaiberDyn/tools/mcp_servers/polaris/sync_polaris.py`**
   - Cloud sync daemon (async, non-blocking)
   - ~150-200 lines

### Configuration & Data
4. **`HaiberDyn/data/polaris/master_todo.json`**
   - Initial schema with examples
   - ~200 lines

5. **`HaiberDyn/tools/mcp_servers/polaris/confetti-rs/`**
   - Rust project (new directory)
   - Compiles to `bin/confetti` binary

### Testing & Integration
6. **`HaiberDyn/tools/mcp_servers/polaris/tests/test_integration.py`**
   - Pytest suite for all components
   - ~300-400 lines

7. **`.claude/settings.local.json` (modify)**
   - Add `mcp_servers.polaris` entry
   - Keep existing `task_queue` entry

---

## Reference Documentation

**For Understanding Architecture:**
- `AGENT_CENTRIC_ARCHITECTURE.md` - Why we design tasks this way
- `MCP_INTEGRATION_GUIDE.md` - How Copilot connects to tools
- `MCP_SNAP_IN_POINTS.md` - Quick reference for integration points
- `SPECIFICATION.md` - Full technical specification

**For Building:**
- Task batch: `POLARIS-BATCH-001.md` (this directory)
- Existing example: `/HaiberDyn/tools/mcp_servers/task_queue/` (reference MCP pattern)

---

## Important Notes for GPT-4o

### 1. Don't Create Subtasks
Each TASK-POLARIS-00X is atomic. Don't break it into smaller tasks. Do it all in one go.

### 2. Follow the Execution Model
Each task includes:
```json
"execution": {
  "strategy": "sequential|parallel|...",
  "required_capabilities": [...],
  "timeout_seconds": 1800
}
```
This tells you HOW to execute, not just WHAT.

### 3. Verify Success Criteria
Each task has success criteria. You MUST verify each one before marking task complete:
```json
"success_criteria": [
  {"type": "file_exists", "path": "..."},
  {"type": "code_contains", "substring": "..."},
  {"type": "test_pass", "command": "..."}
]
```

### 4. Dependencies Matter
Some tasks DEPEND on others. Example:
- TASK-POLARIS-002 depends on TASK-POLARIS-001
- Can't start 002 until 001 is done
- Check "Depends On" field in task

### 5. No Token Budget Infinity
Each task has a token budget:
```json
"budgets": {
  "tokens": 4000,
  "compute_seconds": 600,
  "cost_usd": 2.00
}
```
If your response exceeds this, something's wrong. Replan to stay in budget.

### 6. Test Locally, Not in GitHub
When you implement code:
- Test it locally: `python3 -c "import polaris_server"`
- Don't wait for GitHub CI
- Don't post to GitHub
- Just verify locally and move on

---

## Troubleshooting

### "I'm confused about task requirements"
→ Read `MCP_INTEGRATION_GUIDE.md` Part 3 (shows exact skeleton code)

### "I don't know which tool schema format to use"
→ Look at existing example: `HaiberDyn/tools/mcp_servers/task_queue/mcp_task_server.py` (lines 65+)

### "How do I make sure the manager works?"
→ See TASK-POLARIS-007 - creates test suite that validates it

### "When do I implement agent-centric features?"
→ After Phase 1 (tasks 001-008). Phase 2 (tasks 009-011) is optional, separate.

---

## The Big Picture

### What You're Building
A **task management system for autonomous agents** that:
1. Exposes tools to Copilot/agents via MCP protocol
2. Stores tasks locally (never encrypted at rest)
3. Backs up to cloud securely (confetti cipher splits across OneDrive + Google)
4. Supports agent negotiation (tasks include execution strategy, budgets, dependencies)
5. Learns over time (results feed back to system)

### Why This Matters
Substrate agents can use this to:
- Query what work needs doing
- Negotiate task contracts before executing
- Track their own execution with checkpoints
- Learn specializations based on performance
- Coordinate across multiple agents

### When It's Done
You'll be able to:
1. Open VS Code Copilot
2. Type: `@polaris show me all active tasks`
3. Get back: List of actual tasks from `master_todo.json`
4. Create new tasks, mark them done
5. Have them backed up to OneDrive + Google Drive encrypted

---

## Success Looks Like...

**After TASK-POLARIS-001 (MCP Server):**
```bash
$ python3 HaiberDyn/tools/mcp_servers/polaris/polaris_server.py
# (server waits for MCP input - good!)
```

**After TASK-POLARIS-002 (Manager):**
```bash
$ python3 -c "
from master_todo_manager import MasterTodoManager
m = MasterTodoManager()
print(m.list_active_stories())
"
# (prints active stories - good!)
```

**After TASK-POLARIS-008 (E2E Test):**
```
VS Code Copilot Chat:
> @polaris what's on my plate?

Copilot:
You have 3 active stories and 2 in-progress tasks...
(actual data from master_todo.json)
```

---

**You've got this! Start with TASK-POLARIS-001.**

