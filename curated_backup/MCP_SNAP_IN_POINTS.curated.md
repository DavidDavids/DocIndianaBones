<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/MCP_SNAP_IN_POINTS.md
PROCESSED: 2026-01-17T04:30:17.501784
NOTE: Original source file may no longer exist at this location.
-->

# Polaris Snap-In Points - Quick Reference

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.70)

> **TYPE**: ambiguous

# Polaris Snap-In Points - Quick Reference
**Status:** Architecture locked, ready for implementation  
**For:** GPT-4o task automation

---

## The 3 Critical Snap-In Points

### 1️⃣ VS CODE CONFIGURATION (Entry Point)

**File:** `.claude/settings.local.json`  
**Location:** `/mnt/c/HaiberDyn-Local/github/.claude/settings.local.json`

**What to add:**
```json
{
  "mcp_servers": {
    "polaris": {
      "command": "python3",
      "args": ["/mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/polaris_server.py"],
      "cwd": "/mnt/c/HaiberDyn-Local/github",
      "env": {
        "PYTHONPATH": "/mnt/c/HaiberDyn-Local/github",
        "POLARIS_DATA_DIR": "/mnt/c/HaiberDyn-Local/github/HaiberDyn/data/polaris"
      },
      "stdio": true,
      "disabled": false
    }
  }
}
```

**Why:** VS Code Copilot reads this to discover MCP servers. Without this, Polaris doesn't exist to Copilot.

---

### 2️⃣ MCP SERVER (Copilot → Tools Bridge)

**File:** `polaris_server.py`  
**Location:** `/mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/polaris_server.py`

**What it does:**
- Listens on stdin/stdout (MCP protocol)
- Exposes 8 tools to Copilot (list_tools → call_tool)
- Routes calls to `master_todo_manager.py`
- Returns results as JSON

**Pattern (from task_queue MCP):**
```python
from mcp.server import Server
from mcp.server.stdio import stdio_server

server = Server("haiberdyn-polaris")

@server.list_tools()
async def list_tools() -> list[Tool]:
    # Return 8 tools with name, description, inputSchema
    
@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    # Route to master_todo_manager methods
    # Return JSON results

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream)
```

**Why:** This is how Copilot actually communicates with your Python code. Stdio + MCP protocol = seamless integration.

---

### 3️⃣ LOCAL STORAGE (Source of Truth)

**File:** `master_todo.json`  
**Location:** `/mnt/c/HaiberDyn-Local/github/HaiberDyn/data/polaris/master_todo.json`

**Structure:**
```json
{
  "portfolios": [...],
  "programs": [...],
  "epics": [...],
  "stories": [...],
  "tasks": [...],
  "metadata": { "version": "1.0", "last_updated": "..." }
}
```

**Why:** This is where ALL data lives locally. Copilot reads/writes here. Cloud sync (confetti) happens async.

---

## Supporting Files (No Config Needed)

| File | Purpose | Interface |
|------|---------|-----------|
| `master_todo_manager.py` | CRUD operations | Python class methods |
| `sync_polaris.py` | Cloud backup (async) | Standalone, non-blocking |
| `confetti-rs/` | Cipher binary | CLI: `confetti split` / `confetti restore` |

---

## Data Flow Diagram

```
VS Code Copilot Chat
    ↓ (Reads settings.local.json)
Discovers "polaris" server
    ↓ (Spawns process)
Starts polaris_server.py
    ↓ (MCP protocol on stdio)
Calls list_tools() → Get 8 tools
    ↓ (User types @polaris query)
Calls call_tool("query_hierarchy", {...})
    ↓ (Routes to manager)
master_todo_manager.py → query_hierarchy()
    ↓ (Reads file)
/HaiberDyn/data/polaris/master_todo.json
    ↓ (Returns results)
Results → Copilot → Display to user
    ↓ (On any write)
Triggers sync_polaris.py (async)
    ↓ (Splits using confetti cipher)
Part A → OneDrive
Part B → Google Drive
```

---

## How to Test Each Snap-In Point

### Test 1: Configuration
```bash
# Check settings.local.json is valid JSON
python3 -m json.tool /mnt/c/HaiberDyn-Local/github/.claude/settings.local.json

# Should output formatted JSON (no errors)
```

### Test 2: MCP Server (Standalone)
```bash
# Start server directly
cd /mnt/c/HaiberDyn-Local/github
python3 HaiberDyn/tools/mcp_servers/polaris/polaris_server.py

# Should start silently (waiting for MCP messages on stdin)
# No errors = good

# (Press Ctrl+C to exit)
```

### Test 3: Data File
```bash
# Check master_todo.json exists and is valid
python3 -m json.tool /mnt/c/HaiberDyn-Local/github/HaiberDyn/data/polaris/master_todo.json

# Should show formatted hierarchy structure
```

### Test 4: Integration (Full)
```bash
# In VS Code Copilot Chat (once everything is set up):
@polaris show me all active tasks

# Should return list of active tasks from master_todo.json
```

---

## 3 Interfaces Copilot Uses to Reach Your Code

### Interface 1: Settings (JSON)
**How:** VS Code reads `.claude/settings.local.json`  
**What it looks for:** `mcp_servers.polaris`  
**What it uses:** `command`, `args`, `cwd`, `env`, `stdio: true`  
**Result:** Knows how to start polaris_server.py

### Interface 2: Stdio (MCP Protocol)
**How:** VS Code spawns process, connects stdin/stdout  
**What it sends:** JSON-RPC messages ({"jsonrpc": "2.0", "method": "tools/call", ...})  
**What it expects:** JSON-RPC responses ({"jsonrpc": "2.0", "result": {...}})  
**Result:** Copilot calls tools, gets results

### Interface 3: File System (JSON)
**How:** master_todo_manager.py reads/writes files  
**What it reads:** `/HaiberDyn/data/polaris/master_todo.json`  
**What it writes:** Updated hierarchy, status changes, task completions  
**Result:** Data persists, syncs to cloud

---

## Critical Implementation Notes

### 1. Settings Must Be Valid JSON
```python
import json
json.load(open(".claude/settings.local.json"))  # Must not raise exception
```

### 2. MCP Server Must Use Stdio Transport
```python
from mcp.server.stdio import stdio_server

# NOT http server, NOT websocket - STDIO ONLY
# This is how Copilot communicates
```

### 3. master_todo.json Must Be Valid JSON
```python
import json
json.load(open("master_todo.json"))  # Must not raise exception
```

### 4. Tool Input/Output Must Be JSON-Serializable
```python
result = {"success": True, "items": [...]}
json.dumps(result)  # Must not raise exception
```

### 5. Cloud Sync Must Be Async/Non-Blocking
```python
# When manager writes to master_todo.json:
self._save_master()  # Write completes
self._trigger_sync()  # This should NOT wait

# Otherwise, Copilot waits for cloud upload to complete
# (Can take seconds or fail) - BAD USER EXPERIENCE
```

---

## Files You Need to Create

### Must Create (Core):
1. ✅ `polaris_server.py` - Main MCP server
2. ✅ `master_todo_manager.py` - CRUD operations
3. ✅ `/HaiberDyn/data/polaris/master_todo.json` - Initial data file

### Should Create (Cloud Backup):
4. ✅ `sync_polaris.py` - OneDrive + Google Drive sync
5. ✅ `confetti-rs/` - Rust cipher binary

### Already Exists:
- ✅ `.claude/settings.local.json` - Just add `mcp_servers.polaris` section

---

## Files Already Created (For Reference)

- ✅ `SPECIFICATION.md` - Full 32KB build spec (all details)
- ✅ `ARCHITECTURE_SUMMARY.md` - Quick reference on security model
- ✅ `MCP_INTEGRATION_GUIDE.md` - Detailed MCP protocol explanation
- ✅ `README.md` - User-facing documentation
- ✅ `README.md` (this file) - Quick snap-in reference

---

## Next Steps (For GPT-4o)

1. **Read:** `MCP_INTEGRATION_GUIDE.md` (full implementation details)
2. **Code:** Create the 3 files above (polaris_server.py, master_todo_manager.py, + support files)
3. **Test:** Each snap-in point independently
4. **Integrate:** Add to settings.local.json
5. **Verify:** Test with `@polaris` in Copilot Chat

---

**Key Insight:**

You're essentially creating a **Python-based API that runs inside VS Code** and exposes tools that Copilot can call. No external servers, no REST endpoints, no networking - just stdio communication between Copilot and your Python process.

This is why it's so fast and reliable for local task management.

---

**Generated:** 2025-01-15  
**Status:** Ready for implementation  
**Audience:** GPT-4o task automation

