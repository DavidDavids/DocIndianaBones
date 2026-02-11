<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/SUBSTRATE-BATCH-001.md
PROCESSED: 2026-01-17T16:55:25.619827
NOTE: Original source file may no longer exist at this location.
-->

# SUBSTRATE CORE ARCHITECTURE - TASK BATCH 001

> **TAGS**: technical_architecture/architecture (1.00), agent/implementation (0.30), polaris/integration (0.20)

> **TYPE**: ambiguous

# SUBSTRATE CORE ARCHITECTURE - TASK BATCH 001
**Date Created:** 2025-12-19  
**Status:** Ready for GPT-4o Execution  
**Target:** Foundation layer for all agent task systems  
**Storage:** `/HaiberDyn_Substrate/agent_task_system/` (pure Python package)  
**Output:** Reusable library imported by Polaris, agents, factory chain  
**Total Estimate:** 14.5 hours  
**Performance Tracking:** See PERFORMANCE_TRACKING_SPEC.md

---

## Portfolio: Substrate Foundational Systems
**Strategic Goal:** Build rock-solid task architecture that HaiberDyn agents, Polaris, and external systems can all use

## Program: Phase 1 - Core Task Execution Engine
**Delivery Target:** Python package with 9-layer task model + abstract backends

---

## EPIC: P1E1 - Agent Task System Foundation
**Description:** Build the 9-layer task model and core execution engine that all other systems depend on

---

### STORY: P1S1 - Task Model & Core Manager
**Parent:** P1E1  
**Objective:** Define task structure and manager that handles all operations

---

#### TASK-SUB-001: Design & Implement 9-Layer Task Model (`task_model.py`)

**Type:** Code Implementation  
**Status:** Ready  
**Parent Story:** P1S1  
**Priority:** CRITICAL (Blocks everything)  
**Estimate:** 1.5 hours

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["python3.10+", "pydantic or dataclasses"],
  "timeout_seconds": 1200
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
Define the core Task data model with all 9 layers of agent-execution metadata. This is THE foundation that everything else builds on.

**Requirements:**
1. Create `task_model.py` with Python dataclass/pydantic model:
   - **Layer 1:** execution (strategy, capabilities, timeout, retry_policy)
   - **Layer 2:** budgets (tokens, compute_seconds, cost_usd)
   - **Layer 3:** dependencies (blocked_by, blocks, data_flow, parallel)
   - **Layer 4:** completion (criteria, validation, quality_gate)
   - **Layer 5:** observability (checkpoints, metrics, decision_log_enabled)
   - **Layer 6:** swarm (requires_agents, coordination_signals)
   - **Layer 7:** agent_state (memory, specialization, learning_data)
   - **Layer 8:** quality (validation_rules, confidence_threshold)
   - **Layer 9:** substrate_integration (meta_optimization, signals)
   
2. Base fields (apply to all tasks):
   - id, title, description, status, created_at, started_at, completed_at
   - parent_portfolio, parent_program, parent_epic, parent_story
   - all_9_layers

3. Validation:
   - All required fields present
   - Timestamps in ISO 8601 UTC
   - IDs follow naming convention (TASK-XXX, STORY-YYY, etc.)
   - No circular dependencies

4. Helper methods:
   - `to_dict()` - Convert to JSON-serializable dict
   - `from_dict()` - Reconstruct from dict
   - `validate()` - Check all constraints
   - `to_simplified()` - Convert to simplified Tasker format (for humans)

5. Version field: `schema_version: "9.0"` (for future migrations)

**Success Criteria:**
```json
{
  "criteria": [
    {
      "type": "output_exists",
      "key": "task_model.py"
    },
    {
      "type": "code_contains",
      "substring": "class Task"
    },
    {
      "type": "code_contains",
      "substring": "execution"
    },
    {
      "type": "code_contains",
      "substring": "budgets"
    },
    {
      "type": "test_pass",
      "description": "Can create, serialize, deserialize Task objects"
    }
  ]
}
```

**Acceptance Criteria:**
- All 9 layers present as fields/properties
- Can serialize to JSON without errors
- Can deserialize from JSON without data loss
- Validates all constraints
- Has helper methods for conversion

**Deliverables:**
1. `task_model.py` - Task dataclass/pydantic model
2. Docstrings explaining each layer
3. Example Task JSON in comments

---

#### TASK-SUB-002: Implement TaskManager Core (`task_manager.py`)

**Type:** Code Implementation  
**Status:** Ready  
**Parent Story:** P1S1  
**Depends On:** TASK-SUB-001 (needs Task model)  
**Priority:** CRITICAL  
**Estimate:** 2 hours

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["python3.10+", "json", "typing"],
  "timeout_seconds": 1200
}
```

**Resource Budgets:**
```json
{
  "tokens": 2500,
  "compute_seconds": 350,
  "cost_usd": 1.25
}
```

**Description:**
Core manager that handles task CRUD, hierarchy queries, and orchestration. This is independent of storage/execution backends (uses abstract interfaces).

**Requirements:**
1. Class `TaskManager` with dependency injection:
   ```python
   def __init__(
       self, 
       storage_backend: StorageBackend,
       executor_backend: ExecutorBackend,
       observation_backend: ObservationBackend,
   ):
   ```

2. Core methods (storage-independent):
   - `create_task(task: Task) -> Task` - Add new task
   - `get_task(task_id: str) -> Task` - Retrieve by ID
   - `update_task(task_id: str, updates: dict) -> Task` - Update fields
   - `delete_task(task_id: str) -> bool` - Remove task
   - `query_tasks(filters: dict) -> List[Task]` - Query with filters
   - `get_hierarchy() -> dict` - Return portfolio/program/epic/story/task tree

3. Task state management:
   - `start_task(task_id: str) -> Task` - Mark in-progress, record start time
   - `complete_task(task_id: str, results: dict) -> Task` - Mark done, record completion
   - `fail_task(task_id: str, reason: str) -> Task` - Mark failed with reason
   - `block_task(task_id: str, reason: str) -> Task` - Mark blocked with reason
   - `unblock_task(task_id: str) -> Task` - Resume blocked task

4. Dependency resolution:
   - `get_blocking_tasks(task_id: str) -> List[Task]` - What must complete first
   - `get_blocked_tasks(task_id: str) -> List[Task]` - What's waiting on this
   - `is_ready(task_id: str) -> bool` - All dependencies complete?
   - `get_ready_tasks() -> List[Task]` - All tasks ready to start

5. Private methods:
   - `_validate_task(task: Task) -> bool` - Run constraints
   - `_update_hierarchy_path(task: Task)` - Set parent chain
   - `_trigger_callbacks(event: str, task: Task)` - Hooks for observers

6. **Critical:** NO storage implementation here (abstract only)
   - All persistence delegated to `storage_backend`
   - All execution delegated to `executor_backend`
   - All observation delegated to `observation_backend`

**Success Criteria:**
```json
{
  "criteria": [
    {
      "type": "output_exists",
      "key": "task_manager.py"
    },
    {
      "type": "code_contains",
      "substring": "def __init__(self, storage_backend"
    },
    {
      "type": "code_contains",
      "substring": "def create_task"
    },
    {
      "type": "code_contains",
      "substring": "def is_ready"
    }
  ]
}
```

**Acceptance Criteria:**
- Manager accepts abstract backends in constructor
- All CRUD operations work (create, read, update, delete)
- Hierarchy queries return proper tree structure
- State transitions work (not-started → in-progress → completed)
- Dependency resolution works
- No storage/execution logic in manager (all delegated)

**Deliverables:**
1. `task_manager.py` - TaskManager class
2. Docstrings for all public methods
3. Example usage in comments

---

### STORY: P1S2 - Abstract Backend Interfaces
**Parent:** P1E1  
**Objective:** Define interfaces that storage, execution, and observation backends must implement

---

#### TASK-SUB-003: Define Abstract Backend Interfaces (`storage/base.py`, `executor/base.py`, `observation/base.py`)

**Type:** Code Implementation  
**Status:** Ready  
**Parent Story:** P1S2  
**Depends On:** TASK-SUB-001 (needs Task model)  
**Priority:** CRITICAL  
**Estimate:** 2 hours

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["python3.10+", "abc (abstract base classes)"],
  "timeout_seconds": 900
}
```

**Resource Budgets:**
```json
{
  "tokens": 1800,
  "compute_seconds": 250,
  "cost_usd": 0.9
}
```

**Description:**
Define three abstract base classes that backends must implement. This enables swapping backends without changing TaskManager or other code.

**Requirements:**

**File 1: `storage/base.py` - StorageBackend**
```python
from abc import ABC, abstractmethod

class StorageBackend(ABC):
    """Abstract storage backend for persisting tasks."""
    
    @abstractmethod
    def load_tasks(self) -> List[Task]:
        """Load all tasks from storage."""
        pass
    
    @abstractmethod
    def save_task(self, task: Task) -> Task:
        """Persist a single task."""
        pass
    
    @abstractmethod
    def delete_task(self, task_id: str) -> bool:
        """Remove task from storage."""
        pass
    
    @abstractmethod
    def query_tasks(self, filters: dict) -> List[Task]:
        """Query tasks with filters."""
        pass
    
    @abstractmethod
    def checkpoint(self, checkpoint_id: str) -> dict:
        """Save checkpoint (for disaster recovery)."""
        pass
    
    @abstractmethod
    def restore_checkpoint(self, checkpoint_id: str) -> None:
        """Restore from checkpoint."""
        pass
```

**File 2: `executor/base.py` - ExecutorBackend**
```python
from abc import ABC, abstractmethod

class ExecutorBackend(ABC):
    """Abstract execution backend for running tasks."""
    
    @abstractmethod
    def execute_task(self, task: Task) -> dict:
        """Execute task, return results."""
        pass
    
    @abstractmethod
    def get_status(self, task_id: str) -> str:
        """Get execution status (running|completed|failed)."""
        pass
    
    @abstractmethod
    def cancel_task(self, task_id: str) -> bool:
        """Cancel running task."""
        pass
    
    @abstractmethod
    def can_execute(self, task: Task) -> bool:
        """Check if executor can handle task capabilities."""
        pass
```

**File 3: `observation/base.py` - ObservationBackend**
```python
from abc import ABC, abstractmethod

class ObservationBackend(ABC):
    """Abstract observation backend for tracing task execution."""
    
    @abstractmethod
    def get_trace(self, task_id: str) -> dict:
        """Get full execution trace (checkpoints, decisions, timings)."""
        pass
    
    @abstractmethod
    def get_decision_log(self, task_id: str) -> List[dict]:
        """Get all decisions made during execution."""
        pass
    
    @abstractmethod
    def log_event(self, task_id: str, event: str, metadata: dict) -> None:
        """Log an event (structured)."""
        pass
    
    @abstractmethod
    def query_logs(self, query: str) -> List[dict]:
        """Query logs (e.g., all failures, all decisions)."""
        pass
```

**Requirements:**
1. Create three files under `storage/`, `executor/`, `observation/`
2. Each file defines ONE abstract base class (ABC)
3. Include docstrings for each abstract method
4. Include type hints (List, Dict, Optional, etc.)
5. NO implementation (all methods raise NotImplementedError or pass)
6. Include example usage comment at bottom of each file

**Success Criteria:**
- Three files created with abstract classes
- All methods have @abstractmethod decorator
- All methods have docstrings
- Type hints present
- Concrete backends can subclass and implement

**Deliverables:**
1. `storage/base.py` - StorageBackend ABC
2. `executor/base.py` - ExecutorBackend ABC
3. `observation/base.py` - ObservationBackend ABC

---

#### TASK-SUB-004: Implement Memory Backends (Testing) (`storage/memory.py`, etc.)

**Type:** Code Implementation  
**Status:** Ready  
**Parent Story:** P1S2  
**Depends On:** TASK-SUB-003 (needs abstract base)  
**Priority:** HIGH  
**Estimate:** 1.5 hours

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["python3.10+"],
  "timeout_seconds": 900
}
```

**Resource Budgets:**
```json
{
  "tokens": 1500,
  "compute_seconds": 200,
  "cost_usd": 0.75
}
```

**Description:**
Implement in-memory backends for testing and development. These don't persist to disk/cloud but are fast for unit tests.

**Requirements:**

**File 1: `storage/memory.py`**
```python
class MemoryStorageBackend(StorageBackend):
    """In-memory storage for testing."""
    
    def __init__(self):
        self.tasks = {}  # task_id -> Task
        self.checkpoints = {}  # checkpoint_id -> Task dict
```

**File 2: `executor/sync_executor.py`**
```python
class SyncExecutorBackend(ExecutorBackend):
    """Synchronous executor (just validates, doesn't execute)."""
    
    def execute_task(self, task: Task) -> dict:
        """Validate and return mock result."""
        return {"status": "completed", "result": "mock"}
```

**File 3: `observation/memory_logger.py`**
```python
class MemoryObservationBackend(ObservationBackend):
    """In-memory logging for testing."""
    
    def __init__(self):
        self.events = {}  # task_id -> [events]
```

**Acceptance Criteria:**
- All abstract methods implemented
- No persistence (all in-memory)
- Fast enough for unit tests
- Can create, query, delete tasks
- Can log and retrieve traces

**Deliverables:**
1. `storage/memory.py` - MemoryStorageBackend
2. `executor/sync_executor.py` - SyncExecutorBackend
3. `observation/memory_logger.py` - MemoryObservationBackend

---

#### TASK-SUB-005: Implement YAML Backend (`storage/yaml_backend.py`)

**Type:** Code Implementation  
**Status:** Ready  
**Parent Story:** P1S2  
**Depends On:** TASK-SUB-003 (needs abstract base)  
**Priority:** HIGH  
**Estimate:** 1.5 hours

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["python3.10+", "pyyaml"],
  "timeout_seconds": 900
}
```

**Resource Budgets:**
```json
{
  "tokens": 1800,
  "compute_seconds": 300,
  "cost_usd": 0.9
}
```

**Description:**
Implement YAML file-based storage backend. This is the "Polaris temporary backend" that will be replaced by Substrate storage later.

**Requirements:**
1. Class `YamlStorageBackend(StorageBackend)`:
   - Load/save to YAML files
   - Default location: `$POLARIS_DATA_DIR/master_todo.yaml`
   - Can override with constructor arg
   
2. Implement all abstract methods:
   - `load_tasks()` - Read YAML, deserialize to Task objects
   - `save_task(task)` - Update single task in YAML
   - `delete_task(task_id)` - Remove from YAML
   - `query_tasks(filters)` - Filter in-memory, return results
   - `checkpoint(id)` - Save full state to checkpoint file
   - `restore_checkpoint(id)` - Load from checkpoint

3. File format:
   ```yaml
   version: "9.0"
   created_at: "2025-12-19T00:00:00Z"
   tasks:
     TASK-001:
       title: "Review codebase"
       description: "..."
       execution:
         strategy: "sequential"
         capabilities: ["python"]
       budgets:
         tokens: 5000
       # ... all 9 layers
   ```

4. Validation:
   - YAML syntax correct
   - Can deserialize all Task objects
   - No corruption

**Acceptance Criteria:**
- Loads YAML file successfully
- Saves tasks without errors
- Query filters work
- Checkpoint/restore cycle works
- ~40% smaller than JSON (YAML compression)

**Deliverables:**
1. `storage/yaml_backend.py` - YamlStorageBackend



<!-- BLOCK_SEPARATOR -->

# TASK-SUB-005: Implement YAML Backend (`storage/yaml_backend.py`)

> **TAGS**: operations/testing (1.00), technical_architecture/implementation (0.80), memory/requirements (0.20)

> **TYPE**: detail

---

### STORY: P1S3 - Structured Logging Integration
**Parent:** P1E1  
**Objective:** Add observability through structured logging

---

#### TASK-SUB-006: Integrate Structlog for Observability (`observation/structlog_backend.py`)

**Type:** Code Implementation  
**Status:** Ready  
**Parent Story:** P1S3  
**Depends On:** TASK-SUB-003 (needs abstract base)  
**Priority:** HIGH  
**Estimate:** 1.5 hours

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["python3.10+", "structlog"],
  "timeout_seconds": 900
}
```

**Resource Budgets:**
```json
{
  "tokens": 1800,
  "compute_seconds": 250,
  "cost_usd": 0.9
}
```

**Description:**
Implement ObservationBackend using structlog for structured logging. All events logged to JSONL files for querying and learning loops.

**Requirements:**
1. Class `StructlogObservationBackend(ObservationBackend)`:
   - Initialize structlog at startup
   - Output to `/HaiberDyn/data/polaris/logs/substrate-{YYYY-MM-DD}.jsonl`
   
2. Implement all abstract methods:
   - `log_event(task_id, event, metadata)` - Write to JSONL
   - `get_trace(task_id)` - Query all events for task
   - `get_decision_log(task_id)` - Query only decision events
   - `query_logs(query)` - Flexible query (e.g., "task_failed")

3. Event types (locked):
   - `task_started`, `task_completed`, `task_failed`
   - `decision_point`, `checkpoint_saved`
   - All include timestamp_utc

4. File rotation:
   - Daily files (midnight UTC)
   - Keep 30 days
   - Auto-delete older

**Acceptance Criteria:**
- Structured logging initialized
- Events written to JSONL (not plain text)
- Can query by task_id
- File rotation works
- Performance: < 5ms per log event

**Deliverables:**
1. `observation/structlog_backend.py` - StructlogObservationBackend

---

### STORY: P1S4 - Unit Tests & Validation
**Parent:** P1E1  
**Objective:** Comprehensive test suite for Substrate core

---

#### TASK-SUB-007: Unit Tests for Substrate Core (`tests/test_*.py`)

**Type:** Testing  
**Status:** Ready  
**Parent Story:** P1S4  
**Depends On:** All above tasks  
**Priority:** CRITICAL  
**Estimate:** 4.5 hours

**Execution Model:**
```json
{
  "strategy": "sequential",
  "required_capabilities": ["pytest", "python3.10+"],
  "timeout_seconds": 1200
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
Create comprehensive test suite that validates all Substrate core functionality.

**Requirements:**
1. Test files:
   - `tests/test_task_model.py` - Task creation, serialization, validation
   - `tests/test_task_manager.py` - CRUD operations, hierarchy, dependencies
   - `tests/test_backends.py` - Each backend implementation
   - `tests/test_integration.py` - Full system (manager + backends)

2. Test coverage:
   - Task model: serialization, deserialization, validation
   - TaskManager: create, read, update, delete, query, state transitions
   - StorageBackend: load, save, query, checkpoint, restore
   - ExecutorBackend: execute, status, cancel, can_execute
   - ObservationBackend: trace, decision_log, log_event, query
   - Integration: manager using all three backends together

3. Test count: Minimum 50+ tests

4. All tests use in-memory backends (no file I/O)

**Success Criteria:**
```json
{
  "criteria": [
    {
      "type": "test_pass",
      "description": "pytest runs 50+ tests, all pass"
    },
    {
      "type": "code_coverage",
      "target": 85
    }
  ]
}
```

**Acceptance Criteria:**
- All tests pass
- Coverage > 85%
- No flaky tests
- Tests run in < 10 seconds

**Deliverables:**
1. `tests/test_task_model.py`
2. `tests/test_task_manager.py`
3. `tests/test_backends.py`
4. `tests/test_integration.py`
5. `tests/conftest.py` - Fixtures

---

## Summary: Substrate Batch Status

| Task | Status | Blocking | Effort |
|------|--------|----------|--------|
| **TASK-SUB-001** | Ready | - | 2 hrs |
| **TASK-SUB-002** | Ready | 001 | 2.5 hrs |
| **TASK-SUB-003** | Ready | 001 | 1.5 hrs |
| **TASK-SUB-004** | Ready | 003 | 1.5 hrs |
| **TASK-SUB-005** | Ready | 003 | 2 hrs |
| **TASK-SUB-006** | Ready | 003 | 2 hrs |
| **TASK-SUB-007** | Ready | 001-006 | 3 hrs |

**Total Estimated Effort:** ~14.5 hours

**Recommended Execution Order:**
1. TASK-SUB-001 (Task Model - foundation)
2. TASK-SUB-002 (TaskManager - core logic)
3. TASK-SUB-003 (Abstract Backends - interfaces)
4. TASK-SUB-004 (Memory Backends - testing tools)
5. TASK-SUB-005 (YAML Backend - persistence)
6. TASK-SUB-006 (Structlog Integration - observability)
7. TASK-SUB-007 (Unit Tests - validation)

**Output:**
- `/HaiberDyn_Substrate/agent_task_system/` - Pure Python package
- All 9 layers defined and implemented
- Abstract backends ready for specialization
- 3 concrete backends (memory, YAML, structlog)
- Comprehensive test coverage
- **Ready to be imported by Polaris and other systems**

---

## How Polaris Will Use This

```python
# In Polaris:
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent / "HaiberDyn_Substrate"))

from agent_task_system import TaskManager
from agent_task_system.storage import YamlStorageBackend
from agent_task_system.executor import SyncExecutorBackend
from agent_task_system.observation import StructlogObservationBackend

# Polaris creates manager using Substrate core
storage = YamlStorageBackend(data_dir="/HaiberDyn/data/polaris")
executor = SyncExecutorBackend()
observation = StructlogObservationBackend()

manager = TaskManager(
    storage_backend=storage,
    executor_backend=executor,
    observation_backend=observation,
)

# Now Polaris MCP tools use this manager
# No reinvention, pure reuse of Substrate foundation
```

---

**Created:** 2025-12-19  
**Audience:** GPT-4o Autonomous Execution  
**Storage:** `/mnt/c/HaiberDyn-Local/github/tasks/definitions/SUBSTRATE-BATCH-001.md`  
**Next Batch:** POLARIS-BATCH-002 (will import from this)

