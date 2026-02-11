<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/POLARIS-BATCH-001.md
PROCESSED: 2026-01-17T04:30:17.437271
NOTE: Original source file may no longer exist at this location.
-->

# ⚠️ DEPRECATED: POLARIS IMPLEMENTATION - TASK BATCH 001 (OLD)

> **TAGS**: tools/documentation (1.00), logic_flows/architecture (0.50), state_management/implementation (0.30)

> **TYPE**: ambiguous

# ⚠️ DEPRECATED: POLARIS IMPLEMENTATION - TASK BATCH 001 (OLD)

**Status:** SUPERSEDED - Use SUBSTRATE-BATCH-001 + POLARIS-BATCH-002 instead  
**Reason:** Redesigned for foundation-first architecture (Substrate core separately)  
**Created:** 2025-12-19  
**Storage:** Local only (tasks/definitions/) - NOT in GitHub issues  

---

## ⚠️ DEPRECATION NOTICE

This batch has been **superseded** by a two-batch approach:

1. **[SUBSTRATE-BATCH-001.md](SUBSTRATE-BATCH-001.md)** (NEW) - Foundation layer (14.5 hrs)
   - Pure Python package with 9-layer task model
   - Abstract backends (Storage, Executor, Observation)
   - Unit tests

2. **[POLARIS-BATCH-002.md](POLARIS-BATCH-002.md)** (NEW) - Interface layer (15.5 hrs)
   - MCP server that imports Substrate
   - 9 MCP tools
   - Simplified task interface
   - Cloud sync

### Why the Change?

**Old approach (POLARIS-BATCH-001):**
- ❌ Monolithic batch (everything together)
- ❌ No separation of concerns
- ❌ Hard to reuse foundation
- ❌ Unclear container/packaging strategy

**New approach (Substrate + Polaris):**
- ✅ Foundation first (Substrate core)
- ✅ Interface second (Polaris uses Substrate)
- ✅ Reusable library (future agents can import Substrate)
- ✅ Clear Python package architecture (no containers needed)
- ✅ Better testing (Substrate tested separately)

---

## What Changed?

### **Substrate Core Now Separate**
Tasks that were in POLARIS-BATCH-001 now in **SUBSTRATE-BATCH-001**:
- Task model definition
- TaskManager core
- Abstract backend interfaces
- Concrete backends (Memory, YAML, Structlog)
- Unit tests

**Location:** `/HaiberDyn_Substrate/agent_task_system/`

### **Polaris Now Focused on Interface**
Tasks that remain in **POLARIS-BATCH-002**:
- MCP server (imports Substrate)
- 9 MCP tools
- Simplification layer
- Storage drivers (temporary)
- Cloud sync daemon
- Tests

**Location:** `/HaiberDyn/tools/mcp_servers/polaris/`

### **Python Architecture Document**
New guide: **[BATCH_ARCHITECTURE.md](../HaiberDyn/tools/mcp_servers/polaris/BATCH_ARCHITECTURE.md)**
- Shows how packages are organized
- Import patterns explained
- No containers needed

---

## If You Already Read This Document

**You don't need to:**
1. ~~Review POLARIS-BATCH-001 tasks~~ (superseded)
2. ~~Plan ~30 hour monolithic build~~ (now split better)

**Instead:**
1. ✅ Review SUBSTRATE-BATCH-001 (foundation, 14.5 hrs)
2. ✅ Review POLARIS-BATCH-002 (interface, 15.5 hrs)
3. ✅ Review BATCH_ARCHITECTURE (how they connect)
4. ✅ Approve execution order

**Total effort:** Same (~30 hrs), but better organized

---

## Migration Path

| Item | Old (v1) | New (v2) |
|------|----------|----------|
| Foundation | Mixed in Polaris | Separate Substrate package |
| Interface | Mixed in Polaris | Focused Polaris layer |
| Reusability | Low | High (Substrate is library) |
| Organization | Monolithic | Modular (Batch 1 + Batch 2) |
| Batches | 1 (30 hrs) | 2 (14.5 + 15.5 hrs) |
| Containers | Unclear | Pure Python (no containers) |

---

## For Reference Only

This document is kept for historical reference:
- Shows what was originally planned
- Documents the architectural evolution
- Useful for understanding design decisions

**But DO NOT execute these tasks.** Instead, execute:
1. **[SUBSTRATE-BATCH-001.md](SUBSTRATE-BATCH-001.md)** ← Execute this first
2. **[POLARIS-BATCH-002.md](POLARIS-BATCH-002.md)** ← Execute this second

---

## Archive Note

**Date Superseded:** 2025-12-19  
**Reason:** Better architectural separation (foundation-first)  
**Status:** DEPRECATED - Do not execute  
**Keep For:** Historical reference only


<!-- BLOCK_SEPARATOR -->

# ORIGINAL CONTENT (Below) - DEPRECATED

This is the original POLARIS-BATCH-001 content. **DO NOT USE.**

Instead, use SUBSTRATE-BATCH-001 + POLARIS-BATCH-002.


<!-- BLOCK_SEPARATOR -->

# POLARIS IMPLEMENTATION - TASK BATCH 001
**Date Created:** 2025-12-19  
**Status:** DEPRECATED - Use SUBSTRATE-BATCH-001 + POLARIS-BATCH-002 instead  
**Storage:** Local only (tasks/definitions/) - NOT in GitHub issues  
**Reason:** Keep build loop clean, avoid Copilot confusion

---

## Portfolio: Polaris Work Management System
**Strategic Goal:** Build distributed todo system with cloud backup and autonomous agent support

## Program: Phase 1 - Core Architecture
**Delivery Target:** Complete MCP server + manager + cloud sync

---

## EPIC: P1E1 - MCP Server & Agent Execution Foundation
**Description:** Build foundational MCP server infrastructure that agents can negotiate and execute against

---

### STORY: P1S1 - MCP Server Implementation
**Parent:** P1E1  
**Objective:** Create MCP server that exposes 8 tools to Copilot/agents

---

#### TASK-POLARIS-001: Implement MCP Server Core (`polaris_server.py`)

**Type:** Code Implementation  
**Status:** Ready  
**Parent Story:** P1S1  
**Priority:** CRITICAL (Blocks all others)  

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["python3.10+", "mcp-library", "asyncio"],
  "timeout_seconds": 1800,
  "retry_policy": {
    "max_attempts": 3,
    "backoff": "exponential",
    "fallback": "manual_review"
  }
}
```

**Resource Budgets:**
```json
{
  "tokens": 4000,
  "compute_seconds": 600,
  "cost_usd": 2.00
}
```

**Description:**
Implement the main MCP server that VS Code Copilot communicates with via stdio. This is the entry point that routes all tool calls to the manager.

**Requirements:**
1. Accept stdio input from VS Code Copilot (MCP protocol, JSON-RPC)
2. Implement `@server.list_tools()` returning 8 tools with proper schemas:
   - `query_hierarchy` - Search work items by level/status
   - `get_current_context` - Get active stories + tasks
   - `create_work_item` - Create new work items
   - `update_status` - Change status (backlog→ready→in-progress→completed)
   - `complete_task` - Mark task done with results
   - `list_active_stories` - Get stories in progress
   - `show_path_to_root` - Show hierarchy chain to portfolio
   - `search_by_title` - Full-text search by title
3. Implement `@server.call_tool()` handler that routes to `master_todo_manager` methods
4. Return results as JSON-serializable Python objects
5. Use `async with stdio_server() as (read_stream, write_stream): await server.run()`
6. No external HTTP server, stdio only

**Success Criteria:**
```json
{
  "criteria": [
    {
      "type": "output_exists",
      "key": "polaris_server.py",
      "path": "HaiberDyn/tools/mcp_servers/polaris/"
    },
    {
      "type": "code_contains",
      "substring": "from mcp.server.stdio import stdio_server"
    },
    {
      "type": "code_contains",
      "substring": "@server.list_tools()"
    },
    {
      "type": "code_contains",
      "substring": "@server.call_tool()"
    },
    {
      "type": "test_pass",
      "command": "python3 -c 'import HaiberDyn.tools.mcp_servers.polaris.polaris_server'"
    }
  ]
}
```

**Acceptance Criteria:**
- Code follows MCP 1.22.0 specification
- All 8 tools defined with correct input schemas
- Async/await used throughout
- No HTTP server code, stdio only
- Proper error handling for missing tools
- Module imports cleanly without errors

**Deliverables:**
1. `polaris_server.py` - Fully implemented MCP server
2. Inline documentation with MCP protocol notes
3. Tool specification comments describing each tool

**Related Documentation:**
- See `MCP_INTEGRATION_GUIDE.md` Part 3.1 for full skeleton
- MCP Spec: https://modelcontextprotocol.io/

---

#### TASK-POLARIS-002: Implement Master Todo Manager (`master_todo_manager.py`)

**Type:** Code Implementation  
**Status:** Ready  
**Parent Story:** P1S1  
**Depends On:** TASK-POLARIS-001 (needs compatible manager)  
**Priority:** CRITICAL

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["python3.10+", "json", "pathlib"],
  "timeout_seconds": 1800
}
```

**Resource Budgets:**
```json
{
  "tokens": 3500,
  "compute_seconds": 500,
  "cost_usd": 1.75
}
```

**Description:**
Implement the manager class that handles all CRUD operations on `master_todo.json`. This is the business logic layer between the MCP server and local file storage.

**Requirements:**
1. Class `MasterTodoManager` with constructor that:
   - Reads `POLARIS_DATA_DIR` from environment
   - Loads `master_todo.json` from disk
   - Creates if doesn't exist
   - Initializes structured logger (structlog) at startup
2. Implement 8 methods matching MCP tools:
   - `query_hierarchy(level, parent_id=None, status=None)` - Returns filtered items
   - `get_active_items()` - Returns active stories + tasks
   - `create_work_item(level, title, parent_id, description)` - Adds new item
   - `update_status(work_item_id, status)` - Updates status
   - `complete_task(task_id, results)` - Mark complete with results
   - `list_active_stories()` - Get stories in ready/in-progress
   - `show_path_to_root(work_item_id)` - Trace to portfolio
   - `search_by_title(query)` - Search all items
3. Private methods:
   - `_load_master()` - Read from disk
   - `_save_master()` - Write to disk + trigger sync
   - `_trigger_sync()` - Call sync daemon (non-blocking)
4. Generate unique IDs for new items (format: `PORTFOLIO-xyz`, `TASK-xyz`)
5. Use `datetime.now().isoformat()` for timestamps
6. Return results as dicts with "success" field
7. **LOCKED:** All operations must log to structured logger (structlog):
   - `task_created`, `task_updated`, `task_completed` events
   - Include task_id, status, elapsed_time, operation_type
   - Logs written to `/HaiberDyn/data/polaris/logs/polaris-{YYYY-MM-DD}.jsonl`

**Success Criteria:**
```json
{
  "criteria": [
    {
      "type": "output_exists",
      "key": "master_todo_manager.py"
    },
    {
      "type": "test_pass",
      "command": "python3 -c 'from master_todo_manager import MasterTodoManager; m = MasterTodoManager(); print(m)'"
    },
    {
      "type": "code_contains",
      "substring": "def create_work_item"
    },
    {
      "type": "code_contains",
      "substring": "def _save_master"
    },
    {
      "type": "code_contains",
      "substring": "structlog"
    },
    {
      "type": "code_contains",
      "substring": "logger.msg"
    }
  ]
}
```

**Acceptance Criteria:**
- All 8 public methods implemented
- Manager loads/saves JSON correctly
- IDs generated consistently
- Results include success/failure fields
- Timestamps in ISO format
- Sync trigger is non-blocking (doesn't await)
- Structured logging initialized at startup
- All task operations logged with structlog (no plain-text logs)
- Logs written to JSONL file (not .log files)

**Deliverables:**
1. `master_todo_manager.py` - Manager class
2. Docstrings for each method
3. Example usage in comments

---

#### TASK-POLARIS-002.5: Implement Task Simplification Layer (`task_simplifier.py`)

**Type:** Code Implementation  
**Status:** Ready  
**Parent Story:** P1S1  
**Depends On:** TASK-POLARIS-002 (needs manager)  
**Priority:** CRITICAL (needed for human/LLM interface)

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["python3.10+", "json"],
  "timeout_seconds": 900
}
```

**Resource Budgets:**
```json
{
  "tokens": 2000,
  "compute_seconds": 300,
  "cost_usd": 1.0
}
```

**Description:**
Implement bidirectional translation between internal 9-layer agent architecture and simplified Tasker format. This is critical for humans/LLMs/GPT-4o to work with Polaris without understanding complex agent metadata.

**Requirements:**
1. Create `task_simplifier.py` module with two main functions:
   - `simplify_task(internal_task: dict) -> dict` - Convert 9-layer to simplified
   - `internalize_task(simplified_task: dict) -> dict` - Convert simplified to 9-layer
   
2. `simplify_task` must:
   - Extract execution.substeps → steps[]
   - Convert budgets.tokens → estimated_minutes (rule: 1 min ≈ 500 tokens)
   - Pass through dependencies (blocked_by, blocks)
   - Extract completion.criteria → acceptance_criteria[]
   - Infer difficulty from token budget (easy:<1000, medium:1000-3000, hard:>3000)
   - Return simplified format (see TASK_SIMPLIFICATION_LAYER.md section 3)
   
3. `internalize_task` must:
   - Create empty 9-layer structure
   - Populate execution.substeps from steps[]
   - Calculate budgets from estimated_minutes
   - Set dependencies from blocked_by/blocks
   - Create completion criteria from acceptance_criteria[]
   - Ensure round-trip fidelity: simplify(internalize(simplified)) == simplified

4. Implement MCP tool: `get_simplified_tasks(status=None, query=None)`
   - Returns array of simplified tasks
   - Supports filters: status, "blocked", "next"
   - Includes summary metadata (counts by status, recommended next)

5. **LOCKED REQUIREMENT:** See [TASK_SIMPLIFICATION_LAYER.md](TASK_SIMPLIFICATION_LAYER.md) for exact mapping and format

**Success Criteria:**
```json
{
  "criteria": [
    {
      "type": "output_exists",
      "key": "task_simplifier.py"
    },
    {
      "type": "code_contains",
      "substring": "def simplify_task"
    },
    {
      "type": "code_contains",
      "substring": "def internalize_task"
    },
    {
      "type": "code_contains",
      "substring": "estimated_minutes"
    },
    {
      "type": "test_pass",
      "description": "Round-trip: internal → simplified → internal yields identical result"
    }
  ]
}
```

**Acceptance Criteria:**
- Both functions implemented and tested
- Round-trip fidelity verified (100% match after convert → convert)
- `get_simplified_tasks()` MCP tool callable
- Simplified format matches Tasker structure exactly
- All 9-layer data preserved internally (nothing lost in simplification)
- No data loss for edge cases (null fields, empty arrays, etc.)
- Difficulty inference accurate based on token budgets

**Deliverables:**
1. `task_simplifier.py` - Simplification module
2. Integration test: `test_task_simplification.py`
3. Documentation: How to use for humans/LLMs
4. Example round-trip test cases

**Implementation Notes:**
- Reference: See [TASK_SIMPLIFICATION_LAYER.md](TASK_SIMPLIFICATION_LAYER.md) for exact format
- Simplified tasks use same Tasker JSON format (familiar to humans)
- Internal tasks remain 9-layer (for agent coordination)
- This enables Tasker → Polaris migration path (future task)

---

#### TASK-POLARIS-003: Create Initial `master_todo.json` Schema

**Type:** Configuration  
**Status:** Ready  
**Parent Story:** P1S1  
**Priority:** CRITICAL

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["json-schema", "understanding"],
  "timeout_seconds": 300
}
```

**Description:**
Create the initial `master_todo.json` file with proper structure, schema validation, and example entries for Portfolio → Program → Epic → Story → Task hierarchy.

**Requirements:**
1. Create directory: `/HaiberDyn/data/polaris/` (if doesn't exist)
2. Create file: `/HaiberDyn/data/polaris/master_todo.json`
3. Structure with 5 arrays:
   - `portfolios[]` - Top-level business initiatives
   - `programs[]` - Strategic umbrellas within portfolios
   - `epics[]` - Releases or phases within programs
   - `stories[]` - Tactical goals within epics
   - `tasks[]` - Operational work within stories
4. Metadata section:
   - `version`: "1.0"
   - `last_updated`: ISO timestamp
5. Each item must have:
   - `id`: Unique identifier (PORTFOLIO-001, TASK-042, etc.)
   - `title`: Human-readable name
   - `description`: Purpose/detail
   - `parent_id`: Link to parent (null for portfolio)
   - `status`: "backlog|ready|in-progress|completed"
   - `created_at`: ISO timestamp
   - `updated_at`: ISO timestamp
6. Tasks can optionally have:
   - `results`: Summary of completion
   - `completed_at`: ISO timestamp
7. Include example entries showing:
   - Portfolio: "AI Innovation Factory"
   - Program: "Polaris Work Management"
   - Epic: "Phase 1: Core Architecture"
   - Story: "Design Digital Confetti Cipher"
   - Task: "Implement confetti-rs binary"

**Success Criteria:**


<!-- BLOCK_SEPARATOR -->

# TASK-POLARIS-003: Create Initial `master_todo.json` Schema

> **TAGS**: operations/implementation (1.00), tools/deployment (0.70), polaris/requirements (0.30)

> **TYPE**: detail

```json
{
  "criteria": [
    {
      "type": "file_exists",
      "path": "/HaiberDyn/data/polaris/master_todo.json"
    },
    {
      "type": "valid_json",
      "path": "/HaiberDyn/data/polaris/master_todo.json"
    },
    {
      "type": "contains_keys",
      "path": "/HaiberDyn/data/polaris/master_todo.json",
      "keys": ["portfolios", "programs", "epics", "stories", "tasks", "metadata"]
    }
  ]
}
```

**Acceptance Criteria:**
- File is valid JSON (can parse without error)
- All 5 arrays present
- Metadata section present with version + last_updated
- Example entries show full hierarchy
- All items have required fields
- No syntax errors
- File is readable by manager

**Deliverables:**
1. `/HaiberDyn/data/polaris/master_todo.json` - Initialized with examples
2. Schema documentation (inline JSON comments if supported)

---

---

## EPIC: P1E2 - Cloud Sync & Security Layer
**Description:** Implement digital confetti cipher + cloud backup to OneDrive & Google Drive

---

### STORY: P1S2 - Confetti Cipher Implementation
**Parent:** P1E2  
**Objective:** Build Rust binary for bit-level data splitting

---

#### TASK-POLARIS-004: Design & Implement Confetti Cipher (`confetti-rs`)

**Type:** Rust Implementation  
**Status:** Ready  
**Parent Story:** P1S2  
**Priority:** HIGH

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["rust", "cryptography"],
  "timeout_seconds": 3600
}
```

**Resource Budgets:**
```json
{
  "tokens": 5000,
  "compute_seconds": 900,
  "cost_usd": 2.50
}
```

**Description:**
Build Rust binary that implements bit-level interleaving cipher. Takes binary data, splits into Part A (50% signal + 50% noise) and Part B (50% signal + 50% noise). Only together do they restore original.

**Requirements:**
1. Create Cargo.toml project structure in `/HaiberDyn/tools/mcp_servers/polaris/confetti-rs/`
2. Implement core algorithm:
   - Function `split_data(data: &[u8]) -> (Vec<u8>, Vec<u8>)` - XOR-based interleaving
   - Function `restore_data(part_a: &[u8], part_b: &[u8]) -> Vec<u8>` - XOR to restore
   - Both parts should be same size as original (no expansion)
3. CLI tool with commands:
   - `confetti split <input_file> <output_a> <output_b>` - Split file
   - `confetti restore <part_a> <part_b> <output_file>` - Restore
   - `confetti verify <part_a> <part_b> <original_file>` - Verify integrity
4. Include tests:
   - Test split/restore symmetry (A XOR B = original)
   - Test with various file sizes (1KB, 1MB, 1GB)
   - Test entropy of Part A and Part B (should be random-like)
5. Build as release binary (optimized)
6. Compile to: `/HaiberDyn/tools/mcp_servers/polaris/bin/confetti` (no source visible)

**Success Criteria:**
```json
{
  "criteria": [
    {
      "type": "file_exists",
      "path": "bin/confetti"
    },
    {
      "type": "executable",
      "path": "bin/confetti"
    },
    {
      "type": "command_works",
      "command": "./bin/confetti --help"
    },
    {
      "type": "test_pass",
      "command": "cargo test --release",
      "cwd": "confetti-rs"
    }
  ]
}
```

**Acceptance Criteria:**
- Binary compiles without warnings
- All 3 CLI commands work
- Split/restore symmetry proven
- Encryption is deterministic (same input = same split every time)
- Source code should be archived separately (not in runtime directory)
- Binary only (no .rs files in polaris directory)

**Deliverables:**
1. `/HaiberDyn/tools/mcp_servers/polaris/confetti-rs/` - Rust project
2. `/HaiberDyn/tools/mcp_servers/polaris/bin/confetti` - Compiled binary
3. `confetti-rs/tests/` - Test suite
4. Inline documentation with algorithm explanation

---

### STORY: P1S3 - Cloud Sync Implementation
**Parent:** P1E2  
**Objective:** Implement async sync to OneDrive + Google Drive

---

#### TASK-POLARIS-005: Implement Cloud Sync Daemon (`sync_polaris.py`)

**Type:** Code Implementation  
**Status:** Ready  
**Parent Story:** P1S3  
**Depends On:** TASK-POLARIS-004 (needs confetti binary)  
**Priority:** HIGH

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["python3.10+", "onedrive-sdk", "google-drive-sdk"],
  "timeout_seconds": 2400,
  "retry_policy": {
    "max_attempts": 2,
    "backoff": "exponential"
  }
}
```

**Resource Budgets:**
```json
{
  "tokens": 3000,
  "compute_seconds": 600,
  "cost_usd": 1.50
}
```

**Description:**
Implement async sync daemon that monitors `master_todo.json`, splits using confetti cipher, and uploads Part A to OneDrive and Part B to Google Drive. Must be non-blocking (called by manager but doesn't wait for completion).

**Requirements:**
1. Class `PolarisSync` with:
   - Constructor: Initialize OneDrive + Google Drive clients
   - `async def sync_to_cloud()` - Main sync logic
   - `async def verify_parts()` - Verify both parts can restore
2. Sync logic:
   - Read `master_todo.json` from disk
   - Serialize to JSON bytes
   - Call confetti binary: `confetti split data.bin part_a.bin part_b.bin`
   - Upload Part A to OneDrive at path: `Polaris/part_a_{timestamp}.bin`
   - Upload Part B to Google Drive at path: `Polaris/part_b_{timestamp}.bin`
   - Verify: Can XOR them together? Do they match original?
   - Log success with timestamp and file paths
3. Non-blocking trigger function:
   - `trigger_sync()` - Spawns async task, returns immediately
   - Use `asyncio.create_task()` or background thread
4. Error handling:
   - Network failure? Log and retry later
   - Confetti failure? Escalate to human
   - Verification failure? Roll back and alert
5. Configuration from environment:
   - `ONEDRIVE_CLIENT_ID`, `ONEDRIVE_CLIENT_SECRET`
   - `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`
   - `POLARIS_SYNC_ENABLED` (can disable)

**Success Criteria:**
```json
{
  "criteria": [
    {
      "type": "file_exists",
      "key": "sync_polaris.py"
    },
    {
      "type": "code_contains",
      "substring": "async def sync_to_cloud"
    },
    {
      "type": "code_contains",
      "substring": "def trigger_sync"
    },
    {
      "type": "code_contains",
      "substring": "asyncio"
    }
  ]
}
```

**Acceptance Criteria:**
- Sync is async (non-blocking)
- Confetti binary called correctly
- OneDrive upload tested
- Google Drive upload tested
- Verification logic works
- Environment variables read correctly
- Error handling includes retry logic
- Logging captures all operations

**Deliverables:**
1. `sync_polaris.py` - Sync daemon
2. Setup instructions for OneDrive + Google Drive API credentials
3. Test script to verify uploads

---

---

## EPIC: P1E3 - VS Code Integration & Testing
**Description:** Wire into VS Code settings and validate full integration

---

### STORY: P1S4 - VS Code Settings Integration
**Parent:** P1E3  
**Objective:** Register Polaris as MCP server in `.claude/settings.local.json`

---

#### TASK-POLARIS-006: Update `.claude/settings.local.json` with Polaris MCP Registration

**Type:** Configuration  
**Status:** Ready  
**Parent Story:** P1S4  
**Priority:** HIGH

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["json-editing"],
  "timeout_seconds": 300
}
```

**Description:**
Add Polaris MCP server entry to VS Code settings so Copilot discovers and loads the server.

**Requirements:**
1. File: `.claude/settings.local.json`
2. Add/merge section: `"mcp_servers"` with `"polaris"` entry
3. Configuration must include:
   ```json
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
   }
   ```
4. Preserve existing `task_queue` server entry
5. Validate JSON syntax after editing

**Success Criteria:**
```json
{
  "criteria": [
    {
      "type": "file_exists",
      "path": ".claude/settings.local.json"
    },
    {
      "type": "valid_json",
      "path": ".claude/settings.local.json"
    },
    {
      "type": "contains_key",
      "path": ".claude/settings.local.json",
      "key": "mcp_servers.polaris"
    },
    {
      "type": "contains_value",
      "path": ".claude/settings.local.json",
      "path": "mcp_servers.polaris.stdio",
      "value": true
    }
  ]
}
```

**Acceptance Criteria:**
- JSON is valid (can parse without error)
- Both `polaris` and `task_queue` servers present
- All environment variables set correctly
- Paths are absolute (not relative)
- `stdio: true` is set
- `disabled: false`

**Deliverables:**
1. Updated `.claude/settings.local.json`

---

#### TASK-POLARIS-007: Create Integration Test Suite

**Type:** Testing  
**Status:** Ready  
**Parent Story:** P1S4  
**Priority:** HIGH

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["pytest", "python3.10+"],
  "timeout_seconds": 1800
}
```

**Resource Budgets:**
```json
{
  "tokens": 2500,
  "compute_seconds": 400,
  "cost_usd": 1.25
}
```

**Description:**
Create comprehensive test suite that validates each component works end-to-end.

**Requirements:**
1. Test file: `HaiberDyn/tools/mcp_servers/polaris/tests/test_integration.py`
2. Tests must cover:
   - **Unit Tests:**
     - MasterTodoManager initializes correctly
     - Can create work items of each type
     - Can query hierarchy
     - Can update status
     - Can complete task with results
     - Can search by title
   - **Integration Tests:**
     - Manager can read/write `master_todo.json`
     - Manager loads existing file correctly
     - IDs are unique across items
     - Timestamps are ISO format
   - **MCP Server Tests:**
     - Server imports without error
     - list_tools() returns 8 tools
     - Each tool has correct schema
   - **Confetti Tests:**
     - Binary exists and is executable
     - Split/restore symmetry works
     - Verification detects corruption
   - **Sync Tests:**
     - PolarisSync class initializes
     - trigger_sync() is non-blocking
3. Use pytest framework
4. Include fixtures for test data
5. Use mock for cloud APIs (don't actually upload)

**Success Criteria:**
```json
{
  "criteria": [
    {
      "type": "file_exists",
      "path": "tests/test_integration.py"
    },
    {
      "type": "test_pass",
      "command": "pytest tests/ -v"
    },
    {
      "type": "coverage_threshold",
      "minimum": 0.85
    }
  ]
}
```

**Acceptance Criteria:**
- All tests pass
- Coverage >= 85%
- No mocked dependencies fail
- Tests run in < 30 seconds
- Clear test names explaining what's tested
- Cloud API calls are mocked (no real uploads during testing)

**Deliverables:**
1. `tests/test_integration.py` - Full test suite
2. `tests/fixtures.py` - Test data + utilities
3. `pytest.ini` - Pytest configuration
4. Test results showing all pass

---

#### TASK-POLARIS-008: End-to-End Validation (Copilot Chat Test)

**Type:** Manual Testing + Automation  
**Status:** Ready  
**Parent Story:** P1S4  
**Priority:** CRITICAL

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["manual-testing", "debugging"],
  "timeout_seconds": 1800
}
```

**Description:**
Test that Copilot Chat can actually call Polaris tools end-to-end.

**Requirements:**
1. Prepare test environment:
   - All 5 code files implemented
   - `master_todo.json` initialized with examples
   - `.claude/settings.local.json` updated with Polaris entry
2. Manual test sequence:
   - Open VS Code
   - Open Copilot Chat
   - Type: `@polaris list active tasks`
   - Verify: Copilot shows active tasks from master_todo.json
3. Test each of 8 tools:
   - `query_hierarchy` - List all stories
   - `get_current_context` - Show active work
   - `create_work_item` - Add new task
   - `update_status` - Change status
   - `complete_task` - Mark done
   - `list_active_stories` - Show stories
   - `show_path_to_root` - Show hierarchy chain
   - `search_by_title` - Search for "test"
4. Capture evidence:
   - Screenshots of working tool calls
   - Chat history showing responses
5. Troubleshoot issues:
   - If server doesn't start, check PYTHONPATH
   - If tools don't appear, restart VS Code
   - If calls fail, check error logs
6. Document any bugs found

**Success Criteria:**
```json
{
  "criteria": [
    {
      "type": "copilot_tool_callable",
      "tool": "list_active_stories"
    },
    {
      "type": "copilot_tool_callable",
      "tool": "create_work_item"
    },
    {
      "type": "copilot_tool_callable",
      "tool": "complete_task"
    },
    {
      "type": "manual_verification",
      "description": "All 8 tools work in Copilot Chat"
    }
  ]
}
```

**Acceptance Criteria:**
- All 8 tools callable from Copilot Chat
- Tool calls complete without errors
- Results are readable and correct
- @polaris reference works in chat
- Can create, query, and update items
- System handles missing prerequisites gracefully

**Deliverables:**
1. Screenshots of successful tool calls
2. Test summary document
3. Any bugs discovered + fixes needed

---

---

## EPIC: P1E4 - Agent-Centric Task Enhancement (Phase 2)
**Description:** Add layers 1-3 of agent execution model (execution strategy, budgets, dependencies)

---

### STORY: P1S5 - Extend Task Schema for Agent Execution
**Parent:** P1E4  
**Objective:** Add execution, budgets, and dependencies layers to task schema

---

#### TASK-POLARIS-009: Extend `master_todo.json` Schema with Agent Metadata

**Type:** Schema Evolution  
**Status:** Ready  
**Parent Story:** P1S5  
**Priority:** MEDIUM

**Description:**
Extend task structure to include execution model, resource budgets, and dependency graphs. These are optional at first (can be null) but enable agent-centric features.

**Requirements:**
1. Update MasterTodoManager to handle new fields
2. For each task, add optional sections:
   - `execution` - Strategy, capabilities, retry policy
   - `budgets` - Token, compute, cost limits
   - `dependencies` - Blocking, data flow, parallel
   - `completion` - Success criteria
3. Backward compatible - old tasks without these fields still load
4. Update example tasks to show new schema
5. Migration helper: `migrate_task_schema(task)` - Adds empty sections to old tasks

**Success Criteria:**
- Tasks load correctly with/without new fields
- Old tasks don't break
- New fields are optional (can be null)
- Manager handles both formats

**Deliverables:**
1. Updated schema in SPECIFICATION.md
2. Migration helper code
3. Updated example master_todo.json with new fields

---

#### TASK-POLARIS-010: Implement Execution Strategy Routing

**Type:** Code Implementation  
**Status:** Ready  
**Parent Story:** P1S5  
**Priority:** MEDIUM

**Description:**
Add logic to MCP tools to respect execution strategy (sequential, parallel, distributed, pipeline).

**Requirements:**
1. Add method to MasterTodoManager: `get_execution_strategy(work_item_id) -> dict`
2. Update `create_work_item` to accept optional `execution` param
3. Add validation: Check required capabilities, timeout, retry policy
4. When agent calls tool, provide execution context

**Deliverables:**
1. Updated master_todo_manager.py
2. Tool call context documentation



<!-- BLOCK_SEPARATOR -->

# TASK-POLARIS-010: Implement Execution Strategy Routing

> **TAGS**: technical_architecture/implementation (1.00), operations/integration (0.80), logic_flows/requirements (0.20)

> **TYPE**: detail

---

#### TASK-POLARIS-011: Implement Dependency Resolution

**Type:** Code Implementation  
**Status:** Ready  
**Parent Story:** P1S5  
**Priority:** MEDIUM

**Description:**
Add dependency resolver so agents know what must complete first.

**Requirements:**
1. Add method: `get_dependencies(work_item_id) -> dict` - Returns blocking, data_flow, parallel
2. Add method: `is_ready(work_item_id) -> bool` - Checks if all blocking deps complete
3. Visualize dependencies: Generate dependency graph
4. Tool: `list_dependencies` - Show all deps for work item

**Deliverables:**
1. Dependency resolver in manager
2. New MCP tool for querying dependencies

---

---

## Summary: Task Batch Status

| Task | Status | Blocking | Effort |
|------|--------|----------|--------|
| **TASK-POLARIS-001** | Ready | - | 2 hrs |
| **TASK-POLARIS-002** | Ready | 001 | 1.5 hrs |
| **TASK-POLARIS-002.5** | Ready | 002 | 1.5 hrs |
| **TASK-POLARIS-003** | Ready | 002.5 | 0.5 hrs |
| **TASK-POLARIS-004** | Ready | - | 4 hrs |
| **TASK-POLARIS-005** | Ready | 004 | 2 hrs |
| **TASK-POLARIS-006** | Ready | 001-005 | 0.5 hrs |
| **TASK-POLARIS-007** | Ready | 001-005 | 3 hrs |
| **TASK-POLARIS-008** | Ready | 001-007 | 2 hrs |
| **TASK-POLARIS-009** | Ready | 002.5 | 1 hr |
| **TASK-POLARIS-010** | Ready | 009 | 1 hr |
| **TASK-POLARIS-011** | Ready | 009 | 1 hr |

**Total Estimated Effort:** ~20 hours

**Recommended Execution Order:**
1. TASK-POLARIS-001 (MCP Server)
2. TASK-POLARIS-002 (Manager)
3. TASK-POLARIS-002.5 (Task Simplification - **CRITICAL for human interface**)
4. TASK-POLARIS-003 (Schema)
5. TASK-POLARIS-004 (Confetti Binary)
6. TASK-POLARIS-005 (Cloud Sync)
7. TASK-POLARIS-006 (Settings)
8. TASK-POLARIS-007 (Tests)
9. TASK-POLARIS-008 (E2E Validation)
10. TASK-POLARIS-009+ (Phase 2 enhancements)

---

**Created:** 2025-12-19  
**Audience:** GPT-4o Autonomous Execution  
**Storage:** `/mnt/c/HaiberDyn-Local/github/tasks/definitions/POLARIS-BATCH-001.md`  
**Note:** NOT in GitHub issues - local only to avoid build loop confusion

