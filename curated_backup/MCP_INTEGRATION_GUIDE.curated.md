<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/MCP_INTEGRATION_GUIDE.md
PROCESSED: 2026-01-17T04:30:17.501560
NOTE: Original source file may no longer exist at this location.
-->

# Polaris MCP Integration Guide

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.80), security/architecture (0.20)

> **TYPE**: detail

# Polaris MCP Integration Guide
**Version:** 1.0  
**Purpose:** Wiring Polaris as MCP server for VS Code Copilot + GPT-4o  
**Status:** Architecture locked, ready for implementation

---

## Overview

This guide documents the exact integration points needed to wire Polaris as a Model Context Protocol (MCP) server that VS Code Copilot and GPT-4o can access.

**Key Architecture:**
- **Local Source of Truth:** `/HaiberDyn/data/polaris/master_todo.json` (plaintext, never encrypted locally)
- **MCP Server Entry Point:** `polaris_server.py` (Python 3.10+, uses `mcp` library 1.22.0+)
- **Integration Method:** VS Code Copilot discovers via settings, connects via stdio, calls 8 tools
- **Data Flow:** Copilot → MCP tools → Python manager → master_todo.json (local) + sync daemon → cloud storage

---

## Part 1: MCP Server Architecture (How Copilot Discovers Tools)

### MCP Protocol Flow

```
┌─────────────────────────────────┐
│  VS Code Copilot (Copilot Chat) │
│  - User types prompt            │
│  - @references MCP tools        │
└────────────────┬────────────────┘
                 │
                 ▼ (stdio)
┌──────────────────────────────────┐
│  polaris_server.py               │
│  - Async MCP server              │
│  - Listens on stdin/stdout       │
│  - Exposes 8 tools               │
└────────────┬─────────────────────┘
             │
             ▼ (function calls)
┌──────────────────────────────────┐
│  master_todo_manager.py          │
│  - CRUD operations               │
│  - Hierarchy management          │
│  - Visibility rules              │
└────────────┬─────────────────────┘
             │
             ▼
┌──────────────────────────────────────────┐
│  /HaiberDyn/data/polaris/master_todo.json│
│  - Single source of truth (local)        │
│  - Plain JSON (never encrypted at rest)  │
└──────────────────────────────────────────┘
             │
             ▼ (async trigger)
┌──────────────────────────────────────────┐
│  sync_polaris.py (background daemon)     │
│  - Watches for changes                   │
│  - Calls Part A/B split operation        │
│  - Uploads to OneDrive + Google Drive    │
└──────────────────────────────────────────┘
```

---

## Part 2: MCP Server Registration (Snap-In Points)

### 2.1 Settings Configuration File

**Location:** `.claude/settings.local.json`

VS Code Copilot reads this file to discover MCP servers. Add a section like this (JSON structure):

```json
{
  "mcp_servers": {
    "polaris": {
      "command": "python3",
      "args": ["/mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/polaris_server.py"],
      "cwd": "/mnt/c/HaiberDyn-Local/github",
      "env": {
        "PYTHONPATH": "/mnt/c/HaiberDyn-Local/github",
        "POLARIS_DATA_DIR": "/mnt/c/HaiberDyn-Local/github/HaiberDyn/data/polaris",
        "POLARIS_SYNC_ENABLED": "true"
      },
      "stdio": true,
      "disabled": false
    },
    "task_queue": {
      "command": "python3",
      "args": ["/mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/task_queue/mcp_task_server.py"],
      "cwd": "/mnt/c/HaiberDyn-Local/github",
      "stdio": true,
      "disabled": false
    }
  }
}
```

**Key Fields:**
- `command`: Python 3 executable (system must have `mcp` library installed)
- `args`: Path to `polaris_server.py`
- `cwd`: Working directory (where `master_todo.json` is relative to)
- `env`: Environment variables for server configuration
- `stdio`: **CRITICAL** - Must be `true` (VS Code uses stdin/stdout to communicate with MCP server)
- `disabled`: Set to `false` to enable

### 2.2 Environment Variables

The `env` section configures the Polaris server at runtime:

| Variable | Purpose | Default |
|----------|---------|---------|
| `PYTHONPATH` | Python import path | System default |
| `POLARIS_DATA_DIR` | Path to master_todo.json | `./HaiberDyn/data/polaris` |
| `POLARIS_SYNC_ENABLED` | Enable cloud sync daemon | `true` |
| `POLARIS_MASTER_PASSPHRASE` | Encryption key passphrase | (from environment, not file) |
| `POLARIS_DRY_RUN` | Test mode (no writes) | `false` |

---

## Part 3: MCP Server Implementation

### 3.1 Server Entry Point: `polaris_server.py`

This is the main MCP server that must:
1. Accept stdio input from VS Code Copilot
2. Parse MCP protocol messages
3. Route calls to 8 tools
4. Return results in MCP format

**Skeleton Structure:**

```python
#!/usr/bin/env python3
"""
Polaris MCP Server (mcp 1.22.0+)

Allows VS Code Copilot to access todo hierarchy via MCP tools.
MCP protocol: Communicates via stdin/stdout.

Usage:
  python3 polaris_server.py
  (Called by VS Code Copilot - not run directly)
"""

import json
import asyncio
from pathlib import Path
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# Import manager
from master_todo_manager import MasterTodoManager

# Initialize manager
manager = MasterTodoManager()

# Initialize MCP server
server = Server("haiberdyn-polaris")

@server.list_tools()
async def list_tools() -> list[Tool]:
    """List all 8 MCP tools available to Copilot."""
    return [
        Tool(
            name="query_hierarchy",
            description="Query work items by portfolio, program, epic, story, or task",
            inputSchema={
                "type": "object",
                "properties": {
                    "level": {
                        "type": "string",
                        "enum": ["portfolio", "program", "epic", "story", "task"],
                        "description": "Hierarchical level to query"
                    },
                    "parent_id": {
                        "type": "string",
                        "description": "Parent work item ID (for filtering by parent)"
                    },
                    "status": {
                        "type": "string",
                        "enum": ["backlog", "ready", "in-progress", "completed"],
                        "description": "Filter by status"
                    }
                },
                "required": ["level"]
            }
        ),
        Tool(
            name="get_current_context",
            description="Get all active stories and tasks (what's being worked on now)",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="create_work_item",
            description="Create new portfolio, program, epic, story, or task",
            inputSchema={
                "type": "object",
                "properties": {
                    "level": {
                        "type": "string",
                        "enum": ["portfolio", "program", "epic", "story", "task"]
                    },
                    "title": {"type": "string"},
                    "parent_id": {"type": "string"},
                    "description": {"type": "string"}
                },
                "required": ["level", "title", "parent_id"]
            }
        ),
        Tool(
            name="update_status",
            description="Update work item status (backlog → ready → in-progress → completed)",
            inputSchema={
                "type": "object",
                "properties": {
                    "work_item_id": {"type": "string"},
                    "status": {
                        "type": "string",
                        "enum": ["backlog", "ready", "in-progress", "completed"]
                    }
                },
                "required": ["work_item_id", "status"]
            }
        ),
        Tool(
            name="complete_task",
            description="Mark task complete and add results summary",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {"type": "string"},
                    "results": {"type": "string"}
                },
                "required": ["task_id", "results"]
            }
        ),
        Tool(
            name="list_active_stories",
            description="Get all stories currently in-progress or ready to start",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="show_path_to_root",
            description="Show complete path from work item to portfolio (hierarchy chain)",
            inputSchema={
                "type": "object",
                "properties": {
                    "work_item_id": {"type": "string"}
                },
                "required": ["work_item_id"]
            }
        ),
        Tool(
            name="search_by_title",
            description="Search work items by title substring",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string"}
                },
                "required": ["query"]
            }
        )
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """Handle MCP tool calls from Copilot."""
    
    if name == "query_hierarchy":
        result = manager.query_hierarchy(
            arguments["level"],
            arguments.get("parent_id"),
            arguments.get("status")
        )
    elif name == "get_current_context":
        result = manager.get_active_items()
    elif name == "create_work_item":
        result = manager.create_work_item(
            arguments["level"],
            arguments["title"],
            arguments["parent_id"],
            arguments.get("description", "")
        )
    elif name == "update_status":
        result = manager.update_status(
            arguments["work_item_id"],
            arguments["status"]
        )
    elif name == "complete_task":
        result = manager.complete_task(
            arguments["task_id"],
            arguments["results"]
        )
    elif name == "list_active_stories":
        result = manager.list_active_stories()
    elif name == "show_path_to_root":
        result = manager.show_path_to_root(arguments["work_item_id"])
    elif name == "search_by_title":
        result = manager.search_by_title(arguments["query"])
    else:
        result = {"error": f"Unknown tool: {name}"}
    
    return [TextContent(type="text", text=json.dumps(result, indent=2))]

async def main():
    """Run MCP server with stdio transport."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream)

if __name__ == "__main__":
    asyncio.run(main())
```

### 3.2 Manager: `master_todo_manager.py`

Handles all CRUD operations on `master_todo.json`:

```python
import json
from pathlib import Path
from typing import Optional, List, Dict, Any
import uuid
from datetime import datetime

class MasterTodoManager:
    def __init__(self):
        self.data_dir = Path(os.getenv("POLARIS_DATA_DIR", "./HaiberDyn/data/polaris"))
        self.master_file = self.data_dir / "master_todo.json"
        self._ensure_data_dir()
        self._load_master()
    
    def _ensure_data_dir(self):
        self.data_dir.mkdir(parents=True, exist_ok=True)
    
    def _load_master(self):
        """Load master_todo.json from disk."""
        if self.master_file.exists():
            with open(self.master_file) as f:
                self.data = json.load(f)
        else:
            self.data = {
                "portfolios": [],
                "programs": [],
                "epics": [],
                "stories": [],
                "tasks": [],
                "metadata": {
                    "version": "1.0",
                    "last_updated": datetime.now().isoformat()
                }
            }
    
    def _save_master(self):
        """Save master_todo.json to disk and trigger sync."""
        self.data["metadata"]["last_updated"] = datetime.now().isoformat()
        with open(self.master_file, 'w') as f:
            json.dump(self.data, f, indent=2)
        self._trigger_sync()
    
    def _trigger_sync(self):
        """Trigger cloud backup (async, non-blocking)."""
        # Import sync daemon
        from sync_polaris import trigger_sync
        trigger_sync()  # Non-blocking
    
    def query_hierarchy(self, level: str, parent_id: Optional[str] = None, status: Optional[str] = None) -> Dict[str, Any]:
        """Query work items by level and optional filters."""
        results = self.data.get(f"{level}s", [])
        
        if parent_id:
            results = [r for r in results if r.get("parent_id") == parent_id]
        
        if status:
            results = [r for r in results if r.get("status") == status]
        
        return {
            "level": level,
            "count": len(results),
            "items": results
        }
    
    def get_active_items(self) -> Dict[str, Any]:
        """Get all active work items (in-progress or ready)."""
        active_stories = [s for s in self.data["stories"] if s["status"] in ["in-progress", "ready"]]
        active_tasks = [t for t in self.data["tasks"] if t["status"] in ["in-progress", "ready"]]
        
        return {
            "active_stories": active_stories,
            "active_tasks": active_tasks
        }
    
    def create_work_item(self, level: str, title: str, parent_id: str, description: str = "") -> Dict[str, Any]:
        """Create new work item."""
        item_id = f"{level.upper()}-{uuid.uuid4().hex[:8]}"
        
        item = {
            "id": item_id,
            "title": title,
            "description": description,
            "parent_id": parent_id,
            "status": "backlog",
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        
        self.data[f"{level}s"].append(item)
        self._save_master()
        
        return {
            "success": True,
            "item": item
        }
    
    def update_status(self, work_item_id: str, status: str) -> Dict[str, Any]:
        """Update work item status."""
        for level in ["portfolio", "program", "epic", "story", "task"]:
            items = self.data[f"{level}s"]
            for item in items:
                if item["id"] == work_item_id:
                    item["status"] = status
                    item["updated_at"] = datetime.now().isoformat()
                    self._save_master()
                    return {"success": True, "item": item}
        
        return {"success": False, "error": f"Work item not found: {work_item_id}"}
    
    def complete_task(self, task_id: str, results: str) -> Dict[str, Any]:
        """Mark task complete with results."""
        for task in self.data["tasks"]:
            if task["id"] == task_id:
                task["status"] = "completed"
                task["results"] = results
                task["completed_at"] = datetime.now().isoformat()
                task["updated_at"] = datetime.now().isoformat()
                self._save_master()
                return {"success": True, "task": task}
        
        return {"success": False, "error": f"Task not found: {task_id}"}
    
    def list_active_stories(self) -> Dict[str, Any]:
        """Get all stories currently active."""
        active = [s for s in self.data["stories"] if s["status"] in ["ready", "in-progress"]]
        return {
            "count": len(active),
            "stories": active
        }
    
    def show_path_to_root(self, work_item_id: str) -> Dict[str, Any]:
        """Show hierarchy path from item to portfolio."""
        path = []
        current_id = work_item_id
        
        for _ in range(10):  # Prevent infinite loops
            # Find item
            item = None
            for level in ["task", "story", "epic", "program", "portfolio"]:
                for i in self.data[f"{level}s"]:
                    if i["id"] == current_id:
                        item = i
                        break
            
            if not item:
                break
            
            path.insert(0, item)
            
            if not item.get("parent_id"):
                break
            
            current_id = item["parent_id"]
        
        return {
            "path": path,
            "depth": len(path)
        }
    
    def search_by_title(self, query: str) -> Dict[str, Any]:
        """Search work items by title."""
        results = []
        query_lower = query.lower()
        
        for level in ["portfolio", "program", "epic", "story", "task"]:
            for item in self.data[f"{level}s"]:
                if query_lower in item["title"].lower():
                    results.append({**item, "level": level})
        
        return {
            "query": query,
            "count": len(results),
            "results": results
        }


<!-- BLOCK_SEPARATOR -->

# 3.2 Manager: `master_todo_manager.py`

> **TAGS**: polaris/implementation (1.00), logic_flows/architecture (0.70), tools/integration (0.30)

> **TYPE**: detail

```

### 3.3 Sync Daemon: `sync_polaris.py`

Non-blocking cloud sync (runs independently):

```python
import asyncio
import os
from pathlib import Path
import json
from datetime import datetime

# Cloud SDKs
from onedrive_client import OneDriveClient
from google_drive_client import GoogleDriveClient
from confetti import split_data, verify_parts

class PolarisSync:
    def __init__(self):
        self.data_dir = Path(os.getenv("POLARIS_DATA_DIR", "./HaiberDyn/data/polaris"))
        self.master_file = self.data_dir / "master_todo.json"
        self.onedrive = OneDriveClient()
        self.google_drive = GoogleDriveClient()
    
    async def sync_to_cloud(self):
        """Sync master_todo.json to OneDrive + Google Drive (digital confetti)."""
        # Load master_todo.json
        with open(self.master_file) as f:
            data = json.load(f)
        
        # Serialize to JSON string
        data_json = json.dumps(data)
        data_bytes = data_json.encode('utf-8')
        
        # Split using confetti cipher
        part_a, part_b = split_data(data_bytes)
        
        # Upload Part A to OneDrive
        onedrive_path = f"Polaris/part_a_{datetime.now().isoformat()}.bin"
        self.onedrive.upload_file(onedrive_path, part_a)
        
        # Upload Part B to Google Drive
        gdrive_path = f"Polaris/part_b_{datetime.now().isoformat()}.bin"
        self.google_drive.upload_file(gdrive_path, part_b)
        
        # Verify integrity
        restored = part_a ^ part_b  # XOR to restore original
        if restored != data_bytes:
            raise RuntimeError("Cloud sync verification failed: restored data mismatch")
        
        return {
            "success": True,
            "onedrive_path": onedrive_path,
            "gdrive_path": gdrive_path,
            "timestamp": datetime.now().isoformat()
        }

async def trigger_sync():
    """Non-blocking trigger for cloud sync."""
    try:
        syncer = PolarisSync()
        result = await syncer.sync_to_cloud()
        print(f"Polaris sync complete: {result}")
    except Exception as e:
        print(f"Polaris sync failed: {e}")
```

---

## Part 4: Data Model (master_todo.json)

### 4.1 File Location

```
/HaiberDyn/data/polaris/master_todo.json
```

**Critical:** Never encrypted at rest. Encryption happens during cloud sync (digital confetti).

### 4.2 JSON Schema

```json
{
  "portfolios": [
    {
      "id": "PORTFOLIO-001",
      "title": "AI Innovation Factory",
      "description": "Strategic initiative to build autonomous AI systems",
      "status": "in-progress",
      "created_at": "2025-01-15T10:00:00Z",
      "updated_at": "2025-01-15T10:00:00Z"
    }
  ],
  "programs": [
    {
      "id": "PROGRAM-001",
      "title": "Polaris Work Management",
      "parent_id": "PORTFOLIO-001",
      "description": "Build distributed todo system with cloud backup",
      "status": "in-progress",
      "created_at": "2025-01-15T10:00:00Z",
      "updated_at": "2025-01-15T10:00:00Z"
    }
  ],
  "epics": [
    {
      "id": "EPIC-001",
      "title": "Phase 1: Core Architecture",
      "parent_id": "PROGRAM-001",
      "description": "Design 4-part security model",
      "status": "completed",
      "created_at": "2025-01-15T10:00:00Z",
      "updated_at": "2025-01-15T10:00:00Z"
    }
  ],
  "stories": [
    {
      "id": "STORY-001",
      "title": "Design Digital Confetti Cipher",
      "parent_id": "EPIC-001",
      "description": "Create bit-level interleaving cipher for data splitting",
      "status": "completed",
      "created_at": "2025-01-15T10:00:00Z",
      "updated_at": "2025-01-15T10:00:00Z"
    }
  ],
  "tasks": [
    {
      "id": "TASK-001",
      "title": "Implement confetti-rs binary",
      "parent_id": "STORY-001",
      "description": "Build Rust project for bit-interleaving cipher",
      "status": "in-progress",
      "created_at": "2025-01-15T10:00:00Z",
      "updated_at": "2025-01-15T10:00:00Z",
      "results": null,
      "completed_at": null
    }
  ],
  "metadata": {
    "version": "1.0",
    "last_updated": "2025-01-15T10:00:00Z"
  }
}
```

---

## Part 5: How Copilot Uses Polaris Tools

### 5.1 User Interaction Pattern

**User in Copilot Chat:**
```
@polaris What tasks are currently active?

or

I'm starting work on the confetti cipher. Can you mark STORY-001 as in-progress?

or

List all tasks in EPIC-001 that are ready to start
```

### 5.2 What Happens Behind the Scenes

1. **Copilot receives message** → Recognizes `@polaris` reference
2. **Copilot loads MCP server** → Calls `/mnt/c/HaiberDyn-Local/github/.claude/settings.local.json`
3. **Discovers polaris server** → Executes `python3 polaris_server.py`
4. **Server starts** → `polaris_server.py` runs, opens stdin/stdout for communication
5. **Copilot calls `list_tools()`** → Gets all 8 available tools
6. **Copilot parses user message** → Determines which tools are relevant
7. **Copilot calls appropriate tools** → Via MCP protocol (stdin/stdout)
8. **Tools execute** → Call methods in `master_todo_manager.py`
9. **Manager reads/writes** → Operates on `/HaiberDyn/data/polaris/master_todo.json`
10. **Sync triggers** → On any write, `sync_polaris.py` runs async
11. **Results returned** → Via MCP protocol back to Copilot
12. **Copilot displays results** → Shows response to user in chat

### 5.3 Tool Behavior Examples

#### Example 1: Query What's Active
```
User: @polaris show me all active work

Tool: list_active_stories()
Output: 
{
  "active_stories": [
    {"id": "STORY-001", "title": "Design Digital Confetti Cipher", "status": "in-progress"},
    {"id": "STORY-002", "title": "Implement MCP Integration", "status": "ready"}
  ],
  "active_tasks": [
    {"id": "TASK-001", "title": "Implement confetti-rs binary", "status": "in-progress"}
  ]
}

Copilot responds: "You have 2 active stories and 1 active task..."
```

#### Example 2: Create New Task
```
User: Add a new task to STORY-001 called "Write unit tests for confetti"

Tool: create_work_item(
  level="task",
  title="Write unit tests for confetti",
  parent_id="STORY-001",
  description=""
)

Output:
{
  "success": true,
  "item": {
    "id": "TASK-042",
    "title": "Write unit tests for confetti",
    "parent_id": "STORY-001",
    "status": "backlog",
    "created_at": "2025-01-15T14:32:00Z"
  }
}

Sync automatically uploads updated master_todo.json to OneDrive + Google Drive
```

#### Example 3: Complete Task
```
User: Mark TASK-001 as complete - I implemented the cipher algorithm

Tool: complete_task(
  task_id="TASK-001",
  results="Implemented bit-interleaving cipher in confetti-rs. All unit tests pass. Ready for integration testing."
)

Output:
{
  "success": true,
  "task": {
    "id": "TASK-001",
    "status": "completed",
    "results": "Implemented bit-interleaving cipher in confetti-rs. All unit tests pass. Ready for integration testing.",
    "completed_at": "2025-01-15T14:35:00Z"
  }
}

Sync automatically uploads updated master_todo.json to OneDrive + Google Drive
```

---

## Part 6: VS Code / Copilot Chat Integration

### 6.1 VS Code Discovery Process

1. **VS Code starts** → Reads `.claude/settings.local.json`
2. **Finds `mcp_servers.polaris`** → Sees it's a Python stdio server
3. **Validates configuration** → Checks command exists (`python3`)
4. **On first use in Copilot Chat**:
   - User types `@polaris` or Copilot recognizes tool reference
   - VS Code spawns subprocess: `python3 /path/to/polaris_server.py`
   - Server starts listening on stdio
   - VS Code connects stdin/stdout
5. **Tool calls flow through MCP protocol**:
   - Copilot sends JSON-RPC request on stdin
   - Server processes, calls tools
   - Server sends JSON-RPC response on stdout
6. **Server lifecycle**:
   - Starts when first tool is used
   - Stays running until Copilot Chat is closed
   - Stdio communication continues for all tool calls

### 6.2 Key Integration Points

| Component | File | Purpose | Interface |
|-----------|------|---------|-----------|
| **Settings** | `.claude/settings.local.json` | MCP server discovery | JSON config |
| **Server** | `polaris_server.py` | MCP protocol handler | stdio (JSON-RPC) |
| **Manager** | `master_todo_manager.py` | Business logic | Python methods |
| **Storage** | `/HaiberDyn/data/polaris/master_todo.json` | Source of truth | JSON file |
| **Sync** | `sync_polaris.py` | Cloud backup | Async background |
| **Cipher** | `confetti-rs` | Data splitting | Binary executable |

### 6.3 How Copilot Calls Tools (MCP Protocol Example)

**Request (from Copilot → Server, via stdin):**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "list_active_stories",
    "arguments": {}
  }
}
```

**Response (from Server → Copilot, via stdout):**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "content": [
      {
        "type": "text",
        "text": "{\"count\": 2, \"stories\": [{\"id\": \"STORY-001\", \"title\": \"...\"}]}"
      }
    ]
  }
}
```

---

## Part 7: Implementation Checklist

### Phase 1: Core MCP Server
- [ ] Create `polaris_server.py` with MCP protocol handler
- [ ] Implement 8 tools (list_tools, call_tool)
- [ ] Test server starts without errors
- [ ] Verify stdio communication works

### Phase 2: Manager & Storage
- [ ] Create `master_todo_manager.py` with CRUD methods
- [ ] Create `/HaiberDyn/data/polaris/master_todo.json` template
- [ ] Test read/write operations on master_todo.json
- [ ] Test hierarchy navigation

### Phase 3: Cloud Sync
- [ ] Create `sync_polaris.py` with cloud upload logic
- [ ] Integrate OneDrive SDK
- [ ] Integrate Google Drive SDK
- [ ] Test Part A/B upload and verification

### Phase 4: Cipher Integration
- [ ] Build `confetti-rs` binary
- [ ] Create Python wrapper for confetti CLI
- [ ] Test bit-interleaving with sample data
- [ ] Verify restoration accuracy

### Phase 5: VS Code Registration
- [ ] Add polaris entry to `.claude/settings.local.json`
- [ ] Verify VS Code recognizes server
- [ ] Test @polaris in Copilot Chat
- [ ] Verify tool calls work end-to-end

### Phase 6: Testing & Deployment
- [ ] Unit tests for each tool
- [ ] Integration tests (tool → manager → file)
- [ ] End-to-end test with Copilot Chat
- [ ] Stress test with large master_todo.json
- [ ] Verify sync reliability

---

## Part 8: Debugging & Troubleshooting

### Common Issues

**Issue: "Server failed to start"**
- Check: `python3 --version` (must be 3.10+)
- Check: `pip list | grep mcp` (must have `mcp` library 1.22.0+)
- Check: PYTHONPATH includes correct directories
- Solution: `pip install mcp==1.22.0`

**Issue: "Tools not showing in Copilot"**
- Check: `@polaris` tag works (some clients use different syntax)
- Check: `.claude/settings.local.json` is valid JSON
- Check: Server is actually running (check VS Code Output panel)
- Solution: Restart VS Code after settings.local.json changes

**Issue: "Data not syncing to cloud"**
- Check: `sync_polaris.py` has OneDrive/Google Drive credentials
- Check: Network connectivity to cloud providers
- Check: Confetti split/restore is working (test separately)
- Solution: Enable debug logging in sync_polaris.py

**Issue: "Restored data doesn't match original"**
- Check: Confetti split/restore algorithm (bit-interleaving is correct)
- Check: Part A and Part B both uploaded successfully
- Check: Network didn't corrupt data during transfer
- Solution: Use checksums (SHA256) to verify integrity

---

## Part 9: Security Considerations

### 4-Part Recovery Model Recap

- **Part A (OneDrive):** 50% signal + 50% noise
- **Part B (Google Drive):** 50% signal + 50% noise  
- **Cipher Key (Bitwarden):** Encrypted locally, SSH format disguise
- **Algorithm (GitHub private):** Rust binary only (source geocached)

**Attack Surface Analysis:**

| Attacker | Access | Exposure |
|----------|--------|----------|
| Compromises OneDrive | Part A only | Noise, unusable alone |
| Compromises Google Drive | Part B only | Noise, unusable alone |
| Compromises GitHub | Rust binary | Reversible but impractical |
| Compromises Bitwarden | Cipher key | Encrypted with master passphrase |
| All 4 + Has passphrase | Full compromise | Requires 5 pieces + master password |

**Local Security:**
- master_todo.json is **never encrypted** at rest (speed for Copilot)
- Only encrypted during cloud sync (confetti cipher)
- Passphrase needed to decrypt cipher key from Bitwarden

---

## Part 10: References

- **MCP Specification:** [Model Context Protocol - Anthropic](https://modelcontextprotocol.io/)
- **MCP Python Library:** `mcp` package on PyPI (v1.22.0+)
- **Task Queue Example:** [HaiberDyn task_queue MCP server](./../../task_queue/)
- **Polaris Specification:** [SPECIFICATION.md](./SPECIFICATION.md)
- **Architecture Summary:** [ARCHITECTURE_SUMMARY.md](./ARCHITECTURE_SUMMARY.md)

---

**Generated:** 2025-01-15  
**Version:** 1.0  
**Status:** Ready for GPT-4o Implementation

