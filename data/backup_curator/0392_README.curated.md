<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/task_queue/README.md
PROCESSED: 2026-01-17T16:55:26.465703
NOTE: Original source file may no longer exist at this location.
-->

# MCP Task Queue Server

> **TAGS**: tools/architecture (1.00), memory/operations (0.30), state_management/implementation (0.20)

> **TYPE**: ambiguous

# MCP Task Queue Server
**Version:** Latest (mcp 1.22.0)  
**Purpose:** Autonomous task execution for GPT-4o/Copilot  
**Location:** `/HaiberDyn/tools/mcp_servers/task_queue/`

## Overview

The MCP Task Queue Server allows Claude/Copilot to autonomously work through tasks **without manual intervention**, running all night if needed.

### Key Features

✅ **Zero Manual Intervention** - GPT-4o picks up and executes tasks autonomously  
✅ **GitHub Integration** - Tasks stored as GitHub issues with `gpt4o-task` and `pending` labels  
✅ **Priority-Based Execution** - Works through tasks by priority  
✅ **State Management** - Claim → Execute → Complete workflow  
✅ **REST API + MCP** - Both HTTP API and MCP protocol support

## Files

- `mcp_task_server.py` - MCP server (latest protocol)
- `mcp_task_api.py` - REST API wrapper for direct HTTP calls

## Running the Server

### MCP Mode (Recommended for VS Code Copilot)
```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/task_queue
python3 mcp_task_server.py
```

### REST API Mode (Standalone HTTP)
```bash
python3 mcp_task_api.py
# Listens on http://localhost:8000
```

## Available Operations

### MCP Tools (via Copilot)
1. **list_pending_tasks()** - Get all pending tasks from GitHub
2. **get_task_details(task_id)** - Full spec for a specific task
3. **claim_task(task_id, issue_number)** - Mark task as in-progress
4. **complete_task(task_id, issue_number, results)** - Submit results to GitHub

### REST Endpoints (via HTTP)
- `GET /list_pending_tasks` - List all pending tasks
- `POST /get_task_details?task_id=TASK-001` - Get task details
- `POST /claim_task?task_id=TASK-001&issue_number=3` - Claim a task
- `POST /complete_task?task_id=TASK-001&issue_number=3&results=...` - Complete task

## Task Workflow

```
1. Server starts (MCP or REST)
2. Copilot calls list_pending_tasks()
3. Copilot picks highest priority task
4. Copilot claims task (marks in-progress)
5. Copilot executes task code/analysis
6. Copilot completes task (posts results to GitHub)
7. Loop → next pending task
```

## Configuration

- Tasks directory: `tasks/definitions/` (relative to execution path)
- GitHub labels: `gpt4o-task` + `pending`
- API port: `8000` (REST mode)

## Related Documentation

- Task definitions: [tasks/definitions/](../../../../tasks/)
- Substrate reference: [HaiberDyn_Substrate/task_system/](../../../HaiberDyn_Substrate/task_system/)
- GitHub issues: Look for issues labeled `gpt4o-task` and `pending`

## Integration Points

**VS Code Copilot:** Configure in `.claude/settings.json` to use MCP server endpoint  
**GPT-4o Tasking:** Use REST API at `http://localhost:8000/` for remote execution  
**GitHub Actions:** Can be triggered via workflow to start server on demand

