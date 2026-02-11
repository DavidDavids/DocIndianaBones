<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/BATCH_ARCHITECTURE.md
PROCESSED: 2026-01-17T04:30:17.377269
NOTE: Original source file may no longer exist at this location.
-->

# Python Package Architecture: Substrate → Polaris

> **TAGS**: technical_architecture/implementation (1.00), operations/integration (0.70), ai_compatibility/testing (0.30)

> **TYPE**: detail

# Python Package Architecture: Substrate → Polaris

**Purpose:** Show exactly how Python packages are organized and imported across the two-batch system.

---

## Directory Structure (Final)

```
/mnt/c/HaiberDyn-Local/github/
├── HaiberDyn_Substrate/
│   └── agent_task_system/              ← BATCH 1 OUTPUT (Pure Python package)
│       ├── __init__.py
│       ├── task_model.py               (9-layer Task definition)
│       ├── task_manager.py             (Core orchestration, delegates to backends)
│       ├── storage/
│       │   ├── __init__.py
│       │   ├── base.py                 (abstract StorageBackend)
│       │   ├── memory.py               (in-memory for testing)
│       │   └── yaml_backend.py         (file-based YAML storage)
│       ├── executor/
│       │   ├── __init__.py
│       │   ├── base.py                 (abstract ExecutorBackend)
│       │   └── sync_executor.py        (simple synchronous executor)
│       ├── observation/
│       │   ├── __init__.py
│       │   ├── base.py                 (abstract ObservationBackend)
│       │   └── structlog_backend.py    (structured logging)
│       ├── tests/
│       │   ├── __init__.py
│       │   ├── test_task_model.py
│       │   ├── test_task_manager.py
│       │   ├── test_backends.py
│       │   ├── test_integration.py
│       │   └── conftest.py             (pytest fixtures)
│       └── README.md                   (Substrate core documentation)
│
└── HaiberDyn/
    └── tools/
        └── mcp_servers/
            └── polaris/                 ← BATCH 2 OUTPUT (MCP server)
                ├── __init__.py
                ├── polaris_server.py    (MCP server main - imports Substrate)
                ├── polaris_tools.py     (8 tool implementations)
                ├── polaris_simplifier.py (Simplification layer)
                ├── storage_drivers/
                │   ├── __init__.py
                │   ├── yaml_driver.py   (Temporary, uses Substrate YAML backend)
                │   └── confetti_driver.py (Encryption + cloud upload)
                ├── sync_daemon.py       (Background cloud sync)
                ├── tests/
                │   ├── __init__.py
                │   ├── test_integration.py
                │   └── fixtures.py
                ├── requirements.txt     (Python dependencies)
                └── README.md            (Polaris user documentation)
```

---

## How Python Packages Work (Concepts)

### 1. Package = Directory with `__init__.py`

```python
# /HaiberDyn_Substrate/agent_task_system/__init__.py

# This makes the directory a package
# When someone imports from this, Python knows where to look
```

### 2. Relative Imports (Within Package)

```python
# In /HaiberDyn_Substrate/agent_task_system/task_manager.py
from .task_model import Task          # Import from same package
from .storage import StorageBackend   # Import from subpackage
```

### 3. Absolute Imports (From Other Packages)

```python
# In /HaiberDyn/tools/mcp_servers/polaris/polaris_server.py
import sys
from pathlib import Path

# Add Substrate to Python path
substrate_path = Path(__file__).parent.parent.parent.parent / "HaiberDyn_Substrate"
sys.path.insert(0, str(substrate_path))

# Now can import
from agent_task_system import TaskManager, Task
from agent_task_system.storage import StorageBackend
```

---

## BATCH 1: Substrate Core (Foundation)

### Creating the Package

```python
# /HaiberDyn_Substrate/agent_task_system/__init__.py

"""Substrate Core: 9-layer task model and manager."""

from .task_model import Task, TaskStatus
from .task_manager import TaskManager
from .storage import StorageBackend
from .executor import ExecutorBackend
from .observation import ObservationBackend

# Expose at package level
__all__ = [
    "Task",
    "TaskStatus", 
    "TaskManager",
    "StorageBackend",
    "ExecutorBackend",
    "ObservationBackend",
]
```

### Task Model Definition

```python
# /HaiberDyn_Substrate/agent_task_system/task_model.py

from dataclasses import dataclass, field
from typing import List, Dict, Optional
from enum import Enum

class TaskStatus(Enum):
    NOT_STARTED = "not-started"
    IN_PROGRESS = "in-progress"
    COMPLETED = "completed"
    BLOCKED = "blocked"
    FAILED = "failed"

@dataclass
class Task:
    """9-layer task model."""
    
    # Basic fields
    id: str
    title: str
    description: str = ""
    status: TaskStatus = TaskStatus.NOT_STARTED
    created_at: str = None  # ISO 8601 UTC
    started_at: Optional[str] = None
    completed_at: Optional[str] = None
    
    # Hierarchy
    parent_portfolio: Optional[str] = None
    parent_program: Optional[str] = None
    parent_epic: Optional[str] = None
    parent_story: Optional[str] = None
    
    # Layer 1: Execution Model
    execution: Dict = field(default_factory=dict)  # strategy, capabilities, timeout
    
    # Layer 2: Budgets
    budgets: Dict = field(default_factory=dict)  # tokens, compute_seconds, cost_usd
    
    # Layer 3: Dependencies
    dependencies: Dict = field(default_factory=dict)  # blocked_by, blocks, data_flow
    
    # Layer 4: Completion
    completion: Dict = field(default_factory=dict)  # criteria, validation, quality_gate
    
    # Layer 5: Observability
    observability: Dict = field(default_factory=dict)  # checkpoints, metrics, decision_log
    
    # Layer 6: Swarm
    swarm: Dict = field(default_factory=dict)  # coordination, requires_agents
    
    # Layer 7: Agent State
    agent_state: Dict = field(default_factory=dict)  # memory, specialization, learning
    
    # Layer 8: Quality
    quality: Dict = field(default_factory=dict)  # validation_rules, confidence_threshold
    
    # Layer 9: Substrate Integration
    substrate_integration: Dict = field(default_factory=dict)  # meta_optimization, signals
    
    def to_dict(self) -> dict:
        """Convert to JSON-serializable dict."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status.value,
            "execution": self.execution,
            "budgets": self.budgets,
            # ... all 9 layers
        }
```

### TaskManager Implementation

```python
# /HaiberDyn_Substrate/agent_task_system/task_manager.py

from typing import List, Dict, Optional
from .task_model import Task, TaskStatus
from .storage import StorageBackend
from .executor import ExecutorBackend
from .observation import ObservationBackend

class TaskManager:
    """Core task manager using abstract backends."""
    
    def __init__(
        self,
        storage_backend: StorageBackend,
        executor_backend: ExecutorBackend,
        observation_backend: ObservationBackend,
    ):
        """Initialize with dependency injection."""
        self.storage = storage_backend
        self.executor = executor_backend
        self.observation = observation_backend
        self.tasks = {}
    
    def create_task(self, task: Task) -> Task:
        """Create new task."""
        # Validate
        if not self._validate_task(task):
            raise ValueError(f"Invalid task: {task.id}")
        
        # Store (delegated to backend)
        self.storage.save_task(task)
        self.tasks[task.id] = task
        
        # Observe (delegated to backend)
        self.observation.log_event(
            task.id,
            "task_created",
            {"title": task.title},
        )
        
        return task
    
    def get_task(self, task_id: str) -> Optional[Task]:
        """Get task by ID."""
        return self.tasks.get(task_id)
    
    def is_ready(self, task_id: str) -> bool:
        """Check if task's dependencies are satisfied."""
        task = self.get_task(task_id)
        if not task:
            return False
        
        blocked_by = task.dependencies.get("blocked_by", [])
        for dep_id in blocked_by:
            dep_task = self.get_task(dep_id)
            if not dep_task or dep_task.status != TaskStatus.COMPLETED:
                return False
        
        return True
```

### Abstract Backend Interfaces

```python
# /HaiberDyn_Substrate/agent_task_system/storage/base.py

from abc import ABC, abstractmethod
from typing import List
from ..task_model import Task

class StorageBackend(ABC):
    """Abstract storage backend."""
    
    @abstractmethod
    def load_tasks(self) -> List[Task]:
        """Load all tasks from storage."""
        pass
    
    @abstractmethod
    def save_task(self, task: Task) -> Task:
        """Persist a task."""
        pass
    
    @abstractmethod
    def delete_task(self, task_id: str) -> bool:
        """Remove a task."""
        pass
    
    @abstractmethod
    def checkpoint(self, checkpoint_id: str) -> dict:
        """Save full state."""
        pass
    
    @abstractmethod
    def restore_checkpoint(self, checkpoint_id: str) -> None:
        """Restore from checkpoint."""
        pass
```

### Concrete Implementations

```python
# /HaiberDyn_Substrate/agent_task_system/storage/yaml_backend.py

import yaml
from pathlib import Path
from typing import List
from ..task_model import Task
from .base import StorageBackend

class YamlStorageBackend(StorageBackend):
    """YAML file-based storage."""
    
    def __init__(self, data_dir: str = None):
        self.data_dir = Path(data_dir or "/HaiberDyn/data/polaris")
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.tasks_file = self.data_dir / "master_todo.yaml"
    
    def load_tasks(self) -> List[Task]:
        """Load from YAML file."""
        if not self.tasks_file.exists():
            return []
        
        with open(self.tasks_file) as f:
            data = yaml.safe_load(f) or {}
        
        tasks = []
        for task_id, task_dict in data.get("tasks", {}).items():
            tasks.append(Task(**task_dict))
        
        return tasks
    
    def save_task(self, task: Task) -> Task:
        """Save single task to YAML."""
        # Load all tasks
        all_tasks = self.load_tasks()
        task_dict = {t.id: t.to_dict() for t in all_tasks}
        
        # Update/add this task
        task_dict[task.id] = task.to_dict()
        
        # Write back
        with open(self.tasks_file, "w") as f:
            yaml.dump({"tasks": task_dict}, f)
        
        return task
```

---

## BATCH 2: Polaris Interface (Uses Substrate)

### MCP Server (Imports Substrate)

```python
# /HaiberDyn/tools/mcp_servers/polaris/polaris_server.py

import sys
from pathlib import Path
import asyncio
from mcp.server import Server

# ===== CRITICAL: Add Substrate to Python path =====
substrate_path = Path(__file__).parent.parent.parent.parent / "HaiberDyn_Substrate"
sys.path.insert(0, str(substrate_path))

# Now can import from Substrate
from agent_task_system import TaskManager
from agent_task_system.storage import YamlStorageBackend
from agent_task_system.executor import SyncExecutorBackend
from agent_task_system.observation import StructlogObservationBackend

# ===== Import Polaris-specific code =====
from .polaris_tools import (
    tool_query_hierarchy,
    tool_get_current_context,
    tool_get_simplified_tasks,
)

class PolarisServer:
    """MCP server that uses Substrate core."""
    
    def __init__(self):
        # Initialize Substrate backends
        storage = YamlStorageBackend(data_dir="/HaiberDyn/data/polaris")
        executor = SyncExecutorBackend()
        observation = StructlogObservationBackend()
        
        # Create manager using dependency injection
        self.manager = TaskManager(
            storage_backend=storage,
            executor_backend=executor,
            observation_backend=observation,
        )
        
        # Create MCP server
        self.server = Server("polaris")
    
    async def run(self):
        """Run the MCP server."""
        # Register tools (they use self.manager)
        self.server.set_handler(self._handle_tool_call)
        
        # Start server
        await self.server.run()
    
    async def _handle_tool_call(self, tool_name: str, arguments: dict):
        """Route tool calls."""
        if tool_name == "query_hierarchy":
            return tool_query_hierarchy(self.manager, **arguments)
        elif tool_name == "get_simplified_tasks":
            return tool_get_simplified_tasks(self.manager, **arguments)
        # ... handle other tools
```

### Tool Implementation (Uses Manager)

```python
# /HaiberDyn/tools/mcp_servers/polaris/polaris_tools.py

def tool_query_hierarchy(manager, portfolio_id=None):
    """Query task hierarchy - delegates to Substrate manager."""
    # Manager was initialized in PolarisServer.__init__
    # Just call it
    hierarchy = manager.get_hierarchy()
    
    # Format as JSON for MCP
    return {
        "success": True,
        "data": hierarchy,
    }

def tool_get_current_context(manager):
    """Get current active context - uses manager methods."""
    active_tasks = manager.query_tasks({"status": "in-progress"})
    
    if not active_tasks:
        return {"success": True, "context": "No active tasks"}
    
    current = active_tasks[0]  # First in-progress task
    
    return {
        "success": True,
        "context": f"Working on: {current.title}",
        "task_id": current.id,
    }
```

### Simplification Layer (Converts Format)

```python
# /HaiberDyn/tools/mcp_servers/polaris/polaris_simplifier.py

def simplify_task(internal_task) -> dict:
    """Convert 9-layer Substrate task to simplified Tasker format."""
    
    # Extract execution steps
    steps = internal_task.execution.get("substeps", [])
    
    # Convert tokens to minutes (1 min ≈ 500 tokens)
    tokens = internal_task.budgets.get("tokens", 2500)
    estimated_minutes = max(15, int(tokens / 500))
    
    # Infer difficulty
    if tokens < 1000:
        difficulty = "easy"
    elif tokens < 3000:
        difficulty = "medium"
    else:
        difficulty = "hard"
    
    return {
        "id": internal_task.id,
        "title": internal_task.title,
        "description": internal_task.description,
        "steps": steps,
        "acceptance_criteria": [
            c.get("description", str(c))
            for c in internal_task.completion.get("criteria", [])
        ],
        "blocked_by": internal_task.dependencies.get("blocked_by", []),
        "blocks": internal_task.dependencies.get("blocks", []),
        "estimated_minutes": estimated_minutes,
        "difficulty": difficulty,
        "status": internal_task.status.value,
    }

def tool_get_simplified_tasks(manager, status=None, query=None):
    """Get tasks in human-friendly format."""
    
    # Query manager (Substrate)
    filters = {}
    if status:
        filters["status"] = status
    internal_tasks = manager.query_tasks(filters)
    
    # Simplify each
    simplified = [simplify_task(t) for t in internal_tasks]
    
    return {
        "success": True,
        "tasks": simplified,
        "summary": {
            "total": len(simplified),
            "by_status": {s: len([t for t in simplified if t["status"] == s]) for s in ["not-started", "in-progress", "completed"]},
        }
    }


<!-- BLOCK_SEPARATOR -->

# Simplification Layer (Converts Format)

> **TAGS**: technical_architecture/architecture (1.00), state_management/implementation (0.30), operations/deployment (0.40)

> **TYPE**: ambiguous

```

### Storage Driver (Wraps Substrate)

```python
# /HaiberDyn/tools/mcp_servers/polaris/storage_drivers/yaml_driver.py

import sys
from pathlib import Path

# Import Substrate backend
substrate_path = Path(__file__).parent.parent.parent.parent.parent / "HaiberDyn_Substrate"
sys.path.insert(0, str(substrate_path))
from agent_task_system.storage import YamlStorageBackend

class PolariYamlDriver:
    """Polaris-specific wrapper around Substrate YAML backend."""
    
    def __init__(self, data_dir="/HaiberDyn/data/polaris"):
        # Just wraps Substrate's backend
        self.backend = YamlStorageBackend(data_dir=data_dir)
    
    def sync_to_cloud(self):
        """Trigger cloud backup (for future use)."""
        # Will be replaced when Substrate has official cloud storage
        pass
```

---

## Import Flow Diagram

```
Polaris User Input (Copilot)
  ↓
MCP Server (polaris_server.py)
  │
  ├─ imports TaskManager from Substrate
  ├─ imports storage/executor/observation backends
  └─ creates manager with dependency injection
  
Manager receives tool call
  ↓
Polaris Tools (polaris_tools.py)
  │
  ├─ calls manager.query_tasks()
  ├─ calls manager.create_task()
  └─ delegates all logic to manager
  
TaskManager (Substrate Core)
  │
  ├─ calls storage_backend.load_tasks()  ← YAML backend
  ├─ calls executor_backend.execute()    ← Sync executor
  └─ calls observation_backend.log_event() ← Structlog
  
Results flow back
  ↓
Simplification Layer (polaris_simplifier.py)
  │
  └─ converts internal 9-layer → simplified Tasker format
  
Response to Copilot
  ↓
User sees: {"title": "Review codebase", "steps": [...], ...}
```

---

## Key Import Pattern (DO THIS IN BATCH 2)

Every Polaris file that needs Substrate must do this at the top:

```python
import sys
from pathlib import Path

# Calculate path to Substrate
substrate_path = Path(__file__).parent.parent.parent.parent / "HaiberDyn_Substrate"

# Add to Python path
sys.path.insert(0, str(substrate_path))

# Now import normally
from agent_task_system import TaskManager
```

**Why this works:**
1. `Path(__file__)` = current file's directory
2. `.parent.parent.parent.parent` = go up to repo root
3. `/ "HaiberDyn_Substrate"` = navigate to Substrate
4. `sys.path.insert(0, ...)` = add to Python's import search path
5. `from agent_task_system import ...` = Python finds it in that directory

---

## No Containers Needed

**Why:**
- Both Substrate and Polaris are pure Python packages
- They live in the same git repo
- Polaris imports Substrate as a library
- No compilation, no containers, no pip install needed (yet)

**If Later You Want Containers:**
- Substrate becomes a pip package
- Polaris becomes a Docker image that `pip install substrate`
- But that's future work

---

## Testing the Import (Quick Check)

```bash
# In Python shell, verify Substrate is importable
python3 -c "
import sys
from pathlib import Path
substrate_path = Path.cwd() / 'HaiberDyn_Substrate'
sys.path.insert(0, str(substrate_path))

from agent_task_system import TaskManager
print('✅ Substrate imports successfully')
"
```

---

## Summary: Two Packages, One System

| Aspect | Substrate | Polaris |
|--------|-----------|---------|
| **Location** | `/HaiberDyn_Substrate/agent_task_system/` | `/HaiberDyn/tools/mcp_servers/polaris/` |
| **Purpose** | Core task model + manager | MCP interface + tools |
| **Language** | Pure Python package | Python + MCP protocol |
| **Dependencies** | On abstract backends | On Substrate |
| **Containers** | No | No (yet) |
| **Deployment** | Library (import) | MCP server (runs in VS Code) |
| **Reusability** | Substrate agents will import | One-way: Polaris imports Substrate |

**Polaris depends on Substrate, not the reverse.**

If Substrate changes its core logic, Polaris automatically gets the improvements.
If Polaris changes its UI, Substrate is unaffected.

Clean separation of concerns! 🎯

