<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/agent_task_system/README.md
PROCESSED: 2026-01-17T16:55:23.271244
NOTE: Original source file may no longer exist at this location.
-->

# Agent Task System: Task Execution Engine

> **TAGS**: agent/architecture (1.00), memory/operations (0.60), technical_architecture/implementation (0.40)

> **TYPE**: ambiguous

# Agent Task System: Task Execution Engine

**Status:** ✅ Core Functionality Working  
**Location:** `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/agent_task_system/`  
**Purpose:** Accept, route, and execute work items through agent threads

---

## What Does This Do?

The **Agent Task System** is the core execution engine for Substrate. It:

1. **Accepts work items** - Tasks are created with description, priority, and requirements
2. **Routes to agents** - TaskManager assigns tasks based on agent availability and capability
3. **Manages lifecycle** - Tracks task from QUEUED → IN_PROGRESS → COMPLETED/FAILED
4. **Persists state** - Saves all tasks and status to pluggable storage (memory, YAML, or SQL)
5. **Provides API** - FastAPI endpoints for task creation, status checks, and tool execution
6. **Enables communication** - Message passing between agents and external systems

---

## Architecture

```
FastAPI Layer (api.py)
    ├─ POST /messages        - Receive agent messages
    ├─ POST /messages        - Receive message and route to executor
    ├─ GET  /tasks/{id}      - Get task status
    └─ GET  /tools           - List available tools for agent role
                    ▼
Messaging Layer (messaging.py)
    ├─ AgentMessage          - Standard message format
    └─ MessageConverter      - Convert between formats
                    ▼
TaskManager (task_manager.py)
    ├─ create_task()         - Create new task
    ├─ get_task()            - Retrieve task state
    ├─ update_task()         - Update task status
    └─ list_tasks()          - List all tasks
                    ▼
Storage Backends (storage/)
    ├─ MemoryBackend         - In-memory (fast, not persistent)
    ├─ YAMLBackend           - YAML files (persistent, human-readable)
    └─ [Future] SQLBackend   - SQL database (persistent, queryable)
                    ▼
Observation/Logging (observation/)
    └─ structlog_backend     - Structured logging for audit trail
```

---

## Core Components

### 1. Task Model (`task_model.py`)

Defines the **Task** data structure with:

```python
@dataclass
class Task:
    id: str                           # Unique task ID
    title: str                        # Human-readable name
    description: str                  # What needs to be done
    status: TaskStatus                # Current state (NOT_STARTED → COMPLETED)
    created_at: str                   # When task was created
    started_at: str                   # When execution started
    ended_at: str                     # When execution finished
    duration_minutes: float           # How long it took
    
    # Results
    files_created: int                # Count of files made
    files_modified: int               # Count of files changed
    tests_passed: int                 # Passing tests
    tests_failed: int                 # Failing tests
    code_quality_score: float         # Quality metric (0-100)
    
    # Metadata for orchestration
    execution: Dict                   # Execution parameters
    budgets: Dict                     # Cost/resource budgets
    dependencies: Dict                # Depends on other tasks?
    completion: Dict                  # Completion tracking
    observability: Dict               # Logging/monitoring
    swarm: Dict                       # Multi-agent coordination
    agent_state: Dict                 # Agent-specific context
    quality: Dict                     # Quality metrics
    substrate_integration: Dict       # Integration with Substrate
```

**Task Status Flow:**
```
NOT_STARTED → IN_PROGRESS → COMPLETED
                          ├→ FAILED
                          └→ BLOCKED
```

### 2. TaskManager (`task_manager.py`)

Manages task lifecycle:

```python
class TaskManager:
    def __init__(self, storage_backend: StorageBackend, executor_backend=None, observation_backend=None):
        self.storage = storage_backend           # Where tasks are saved
        self.executor = executor_backend         # How tasks are executed
        self.observation = observation_backend   # How tasks are logged
    
    def create_task(self, task: Task):
        """Create new task and save to storage"""
        self.storage.save_task(task)
        self.tasks[task.id] = task
    
    def get_task(self, task_id: str) -> Task:
        """Retrieve task from storage"""
        return self.tasks.get(task_id)
```

**Current Implementation:** Basic CRUD operations (create, read, update, delete)  
**Next Steps:** Add search, filtering, and batch operations

### 3. Storage Backends (`storage/`)

Pluggable persistence layer:

#### MemoryBackend
```python
# Fast, in-memory storage
# Use for: Development, testing, short-lived tasks
storage = MemoryBackend()
```

#### YAMLBackend
```python
# Persistent, human-readable YAML files
# Use for: Development, small deployments, easy debugging
storage = YAMLBackend(storage_path="./tasks.yaml")
```

#### [Future] SQLBackend
```python
# SQL database (SQLite → PostgreSQL)
# Use for: Production, querying, analytics
storage = SQLBackend(connection_string="postgresql://...")
```

### 4. API Layer (`api.py`)

FastAPI endpoints for task management:

```python
@app.post("/messages")
async def receive_message(message_data: dict):
    """
    Receive agent message and route to appropriate handler
    
    Message types:
    - "tool:tool_name"    → Execute tool
    - "query_memory"      → Search persistent memory
    - "create_task"       → Create new task
    - "get_task_status"   → Check task status
    - "upload_document"   → Save document to memory
    """
```

```python
@app.get("/tasks/{task_id}")
async def get_task(task_id: str):
    """Get current task status"""
    task = task_manager.get_task(task_id)
    return {"id": task.id, "status": task.status.value}
```

```python
@app.get("/tools")
async def list_tools(agent_role: str = "external-agent"):
    """
    List available tools for given agent role
    
    Roles:
    - "external-agent"     → Researcher, Coder, etc.
    - "internal-agent"     → System agents
    - "governance-agent"   → Policy enforcement
    - "system"             → Core system
    """
```

### 5. Messaging (`messaging.py`)

Standard message format for inter-component communication:

```python
@dataclass
class AgentMessage:
    sender_agent_id: str       # Who is sending
    recipient_agent_id: str    # Who receives
    message_type: str          # What kind of message
    payload: Dict              # The actual data
    timestamp: str             # When sent
```

**Example:**
```json
{
    "sender_agent_id": "researcher-1",
    "recipient_agent_id": "substrate",
    "message_type": "tool:web_search",
    "payload": {
        "query": "HaiberDyn architecture",
        "max_results": 5
    },
    "timestamp": "2025-12-22T10:30:00Z"
}
```

### 6. Observation/Logging (`observation/`)

Structured logging for audit trail:

```python
# All task operations logged with:
# - timestamp
# - task_id
# - operation (create, update, execute, complete)
# - status changes
# - any errors or warnings
```

---

## How to Use It

### Installation

```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate
pip install -r agent_task_system/requirements.txt
```

### Create a Task

```python
from agent_task_system import Task, TaskStatus, TaskManager
from agent_task_system.storage.memory import MemoryBackend

# Initialize manager
manager = TaskManager(storage_backend=MemoryBackend())

# Create task
task = Task(
    id="task-001",
    title="Analyze code quality",
    description="Run quality checks on main codebase",
    status=TaskStatus.NOT_STARTED,
    execution={
        "agent_type": "analyst",
        "priority": 2,
        "timeout_minutes": 30
    }
)

# Save task
manager.create_task(task)
```

### Retrieve Task Status

```python
# Get existing task
task = manager.get_task("task-001")
print(f"Task: {task.title}")
print(f"Status: {task.status.value}")
print(f"Quality Score: {task.code_quality_score}")
```

### Send Message to Task System

```python
import httpx
import asyncio

async def execute_tool():
    async with httpx.AsyncClient() as client:
        message = {
            "sender_agent_id": "researcher-1",
            "recipient_agent_id": "substrate",
            "message_type": "tool:web_search",
            "payload": {
                "query": "latest Python best practices",
                "max_results": 5
            },
            "timestamp": "2025-12-22T10:30:00Z"
        }
        
        response = await client.post(
            "http://localhost:8000/messages",
            json=message
        )
        return response.json()

# Run async function
result = asyncio.run(execute_tool())
```

### List Available Tools

```python
import httpx

response = httpx.get(
    "http://localhost:8000/tools",
    params={"agent_role": "external-agent"}
)

tools = response.json()
print(f"Available tools for external agents: {tools['count']}")
for tool in tools['tools']:
    print(f"  - {tool['name']}: {tool['description']}")
```

---

## Testing

Run the test suite:

```bash
# Run all tests
pytest agent_task_system/tests/

# Run specific test
pytest agent_task_system/tests/test_task_system.py::test_create_task

# Run with coverage
pytest --cov=agent_task_system agent_task_system/tests/
```

**Test files:**
- `test_task_system.py` - TaskManager and Task lifecycle tests

---

## Current Limitations 🟡

1. **No distributed execution** - Tasks run on single machine
2. **Basic scheduling** - No priority queue or load balancing yet
3. **Limited error handling** - Need better failure recovery
4. **No task dependencies** - Can't express "task B depends on task A"
5. **No async/await** - Execution is synchronous
6. **Storage backends incomplete** - SQL backend not yet implemented

---

## Implementation Status

| Feature | Status | Notes |
|---------|--------|-------|
| Task creation | ✅ | Full CRUD working |
| Task persistence | ✅ | Memory + YAML backends |
| API endpoints | ✅ | Basic endpoints working |
| Message routing | ✅ | Message types recognized |
| Tool execution | ✅ | Via ToolShed integration |
| Status tracking | ✅ | All status types supported |
| Error handling | 🟡 | Basic, needs improvement |
| Load balancing | ❌ | Not yet implemented |
| Task dependencies | ❌ | Designed, not coded |
| Distributed queue | ❌ | Planned for Phase 4+ |

---

## Integration with Other Components

```
agent_task_system/
    ↓ (creates and manages)
ToolShed/
    ↓ (executes with permission check)
Memory/
    ↓ (stores results and context)
Polaris/
    ↑ (receives external tasks)
```

**Flow:**
1. Polaris receives task from external user
2. Creates Task object via agent_task_system
3. TaskManager routes to appropriate Agent
4. Agent uses ToolShed to access required tools
5. Tools store results in Memory
6. Results returned via Polaris to user

---

## File Structure

```
agent_task_system/
├── README.md                    ← YOU ARE HERE
├── __init__.py                  - Public API (Task, TaskManager, etc.)
├── task_model.py                - Task dataclass and status enum
├── task_manager.py              - TaskManager class (lifecycle)
├── api.py                       - FastAPI endpoints
├── messaging.py                 - AgentMessage and MessageConverter
├── requirements.txt             - Python dependencies
├── Dockerfile                   - Container definition
├── observation/
│   ├── __init__.py
│   └── structlog_backend.py     - Structured logging
├── storage/
│   ├── __init__.py
│   ├── base.py                  - StorageBackend interface
│   ├── memory.py                - In-memory backend
│   └── yaml_backend.py          - YAML file backend
└── tests/
    ├── __init__.py
    └── test_task_system.py      - Task system tests
```

---

## Next Steps

**Immediate (This Sprint):**
- [ ] Test with real agent workloads
- [ ] Add metrics and monitoring
- [ ] Implement task timeout handling
- [ ] Add task priority queue

**Short-term (Sprint 2):**
- [ ] Implement SQL storage backend
- [ ] Add task dependency support
- [ ] Implement async/await properly
- [ ] Add task retry logic

**Medium-term (Sprint 3+):**
- [ ] Distributed task queue (using Redis)
- [ ] Task result caching
- [ ] Advanced scheduling algorithms
- [ ] Jetson-compatible task execution

---

## Related Documentation

- [Parent: Substrate/README.md](../README.md)
- [Sibling: ToolShed/README.md](../ToolShed/README.md) - Tool execution and permissions
- [Sibling: Memory/README.md](../Memory/README.md) - Task result storage
- [Architecture: PHASE_3_ARCHITECTURE_DESIGN.md](../docs/PHASE_3_ARCHITECTURE_DESIGN.md)

---

## Questions?

- **How do I create a task programmatically?** → See "Create a Task" section above
- **What storage backends are available?** → See "Storage Backends" section
- **How are tasks executed?** → Via ToolShed (see related docs)
- **How do I add new message types?** → Add to `message_type` handling in `api.py`
- **What's the roadmap?** → See "Next Steps" section and PHASE_4_IMPLEMENTATION_ROADMAP.md

---

**Last Updated:** December 22, 2025  
**Current Version:** 0.1.0

