<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/README.md
PROCESSED: 2026-01-17T16:55:23.254513
NOTE: Original source file may no longer exist at this location.
-->

# Substrate: Agent Task Execution System

> **TAGS**: agent/architecture (1.00), technical_architecture/integration (0.30), operations/implementation (0.20)

> **TYPE**: ambiguous

# Substrate: Agent Task Execution System

**Version:** 0.1.0 (Phase 4: Code Documentation)  
**Status:** ✅ Core System Operational (with limitations)  
**Last Updated:** December 22, 2025

---

## What is Substrate?

Substrate is the **core execution engine** for HaiberDyn's agent-based task system. It manages:

1. **Task Execution** - Accepting, routing, and executing work through agent threads
2. **Agent Management** - Spawning, coordinating, and monitoring multiple specialized agents
3. **Tool Access Control** - Fine-grained permission system based on agent type and capability tags
4. **Memory Management** - Multi-tier persistence (working → persistent → archive)
5. **Event-Driven Architecture** - Audit trail and inter-component communication

Think of Substrate as the **operating system** for agent work: it handles scheduling, permissions, memory, and communication so agents can focus on doing useful work.

---

## Architecture at a Glance

```
┌──────────────────────────────────────────────────────────────────┐
│                      USER INTERFACES                            │
│  Polaris (MCP)  │  Discord Bot  │  Web Dashboard  │  REST API   │
└──────────────────────────────────────────────────────────────────┘
                            ▼
┌──────────────────────────────────────────────────────────────────┐
│               TASK EXECUTION (agent_task_system/)               │
│  ✅ Task Queue  │  ✅ Routing  │  ✅ Validation  │  ✅ Telemetry │
└──────────────────────────────────────────────────────────────────┘
                            ▼
┌──────────────────────────────────────────────────────────────────┐
│                AGENT FRAMEWORK (ToolShed/)                      │
│  ✅ Agent Types  │  ✅ Tool Registry  │  ✅ Capabilities  │      │
│  🟡 Orchestration (partial)  │  🟡 Sessions (basic)            │
└──────────────────────────────────────────────────────────────────┘
                            ▼
┌──────────────────────────────────────────────────────────────────┐
│               MEMORY SYSTEM (Memory/)                            │
│  ✅ Multi-tier  │  ✅ FastAPI  │  🟡 Tiering  │  ⏳ Archive (S3) │
└──────────────────────────────────────────────────────────────────┘
                            ▼
┌──────────────────────────────────────────────────────────────────┐
│              PERSISTENCE & INFRASTRUCTURE                        │
│  SQLite  │  Redis  │  Filesystem  │  Event System  │  Logging   │
└──────────────────────────────────────────────────────────────────┘
```

---

## Core Components

### 1. **agent_task_system/** - Task Execution Engine
**Status:** ✅ Working  
**Purpose:** Accept, route, and execute work items

- `TaskManager` - Manages task lifecycle (create, get, update, delete)
- `TaskModel` - Task data structure with status tracking
- `StorageBackend` - Pluggable persistence (memory, YAML, eventually SQL)
- `API` - HTTP layer for task operations
- `Messaging` - Inter-component communication

**Quick Start:**
```python
from agent_task_system import TaskManager, MemoryBackend, Task

# Create manager with storage backend
manager = TaskManager(storage_backend=MemoryBackend())

# Create a task
task = Task(id="task-1", name="Analyze code", priority=1)
manager.create_task(task)

# Retrieve and update
task = manager.get_task("task-1")
```

**[Read detailed docs →](./agent_task_system/README.md)**

---

### 2. **ToolShed/** - Tool Access Control & Agent Framework
**Status:** ✅ Complete (50+ modules)  
**Purpose:** Capability-based permission system for agent tools

- **Agent Hierarchy** - 4 roles (EXTERNAL, INTERNAL, GOVERNANCE, SYSTEM)
- **Agent Types** - 8 specialized agents (RESEARCHER, CODER, PLANNER, PSYCHOLOGIST, CONSENSUS, IRIS, ECHO, TASK)
- **Tool Registry** - 50+ tools with capability-based access control
- **Capability Tags** - 60+ tags controlling what each agent can do
- **Permission Engine** - Evaluates tool execution against agent capabilities

**Quick Start:**
```python
from ToolShed import AgentType, CapabilityTags, Tool

# Get tools available to researcher agent
researcher = registry.get_agent_instance("agent-1", AgentType.RESEARCHER)
available_tools = registry.get_available_tools(researcher)

# Tool execution includes automatic permission check
result = await tool.execute(payload, researcher)
```

**Key Capabilities:**
- `SAFE` / `UNSAFE` - Safety classification
- `WEB_ACCESS` - External HTTP requests
- `CODE_EXECUTION` - Run code/bash
- `FILE_WRITE` - Modify filesystem
- `ADMIN_ACCESS` - System administration
- `MEMORY` - Access persistent memory
- `ELEVATED` - Requires approval

**[Read detailed docs →](./ToolShed/README.md)**

---

### 3. **Memory/** - Multi-Tier Persistence
**Status:** 🟡 Operational (tiering in progress)  
**Purpose:** Fast + durable + scalable memory for agent context

- **Working Memory** - Fast, in-process or Redis (seconds to hours)
- **Persistent Memory** - Durable, SQLite/PostgreSQL (days to months)
- **Archive Memory** - Long-term, S3 (months to years)

**API Endpoints:**
```
GET  /api/v1/health              - Health check
GET  /api/v1/ready               - Readiness probe
POST /api/v1/memory/write        - Save to memory
GET  /api/v1/memory/read         - Retrieve from memory
POST /api/v1/memory/tier         - Move between tiers
```

**Configuration:**
```
MEMORY_STORAGE_PATH    = /data/memory.json
MEMORY_INDEX_DIR       = /data/index
MEMORY_ARCHIVE_BUCKET  = s3://haiberdyn-archive
```

**[Read detailed docs →](./Memory/README.md)**

---

### 4. **UI/** - Admin Dashboard
**Status:** 🟡 In Development  
**Purpose:** Web-based management and monitoring

- React TypeScript frontend
- Real-time monitoring
- Agent management
- Task queue inspection
- Resource usage tracking

**[Read detailed docs →](./UI/README.md)**

---

## Current Implementation Status

| Component | What Works ✅ | What's Partial 🟡 | What's Planned ⏳ |
|---|---|---|---|
| **Task System** | Full CRUD, validation, routing, telemetry | - | Distributed queue |
| **ToolShed** | All tools, permissions, agent types | Multi-agent workflows | Advanced orchestration |
| **Memory** | Working & persistent tiers, API | Automatic tiering | Archive (S3) |
| **Admin UI** | Component structure, styling | Backend integration | Full feature set |
| **Polaris** | MCP server, task routing | - | Jetson bridge |
| **Policy System** | Design spec | - | Implementation |
| **Governance** | Structure | - | RBAC, audit logging |

---

## How to Use Substrate

### Run the Task System Locally

```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate

# Install dependencies
pip install -r agent_task_system/requirements.txt

# Run tests
pytest agent_task_system/tests/

# Use in code
python -c "from agent_task_system import TaskManager; print('Ready!')"
```

### Run Memory Service

```bash
cd Memory

# Build Docker image
docker build -t substrate-memory .

# Run container
docker run -p 8000:8000 \
  -e MEMORY_STORAGE_PATH=/data/memory.json \
  substrate-memory

# Test API
curl http://localhost:8000/api/v1/health
```

### Run Admin Dashboard (Development)

```bash
cd UI

# Install dependencies
npm install

# Start dev server
npm run dev

# Run E2E tests
npm run test:e2e
```

### Run Polaris (MCP Server)

```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Polaris

# Install dependencies
pip install -r requirements.txt

# Run service
python polaris_service.py
```

---

## Project Structure

```
Substrate/
├── README.md                          ← YOU ARE HERE
├── IMPLEMENTATION_PLAN.md             ← Phase 4 execution plan
├── ARCHITECTURE.md                    ← Coming: Integration patterns
│
├── agent_task_system/                 ✅ Task execution engine
│   ├── README.md                      (Component docs)
│   ├── task_manager.py                - Task lifecycle
│   ├── task_model.py                  - Task data model
│   ├── api.py                         - HTTP interface
│   ├── messaging.py                   - Inter-component communication
│   ├── storage/                       - Persistence backends
│   │   ├── base.py                    (Interface)
│   │   ├── memory.py                  (In-memory)
│   │   └── yaml_backend.py            (YAML files)
│   └── observation/                   - Logging & observability
│       └── structlog_backend.py       (Structured logging)
│
├── ToolShed/                          ✅ Tool registry & permissions
│   ├── README.md                      (Component docs)
│   ├── __init__.py                    - Agent types, capabilities, tool definition
│   ├── [50+ tool implementation files]
│   └── tests/
│
├── Memory/                            🟡 Multi-tier memory
│   ├── README.md                      (Component docs)
│   ├── app/
│   │   ├── main.py                    - FastAPI application
│   │   └── __init__.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── UI/                                🟡 Admin dashboard
│   ├── README.md                      (Component docs)
│   ├── AdminDashboard.tsx             - React component
│   ├── AdminDashboard.css             - Styling
│   └── admin.e2e.ts                   - End-to-end tests
│
└── docs/
    ├── PHASE_3_ARCHITECTURE_DESIGN.md - Design specification
    ├── PHASE_4_IMPLEMENTATION_ROADMAP.md - Sprint planning
    └── [11 focused reference documents by component]
```

---

## What Works Right Now ✅

- **Create and execute tasks** - Submit work, get assigned to agent
- **Agent tool execution** - Agents can use 50+ tools with capability-based safety
- **Task validation** - Route to correct model based on complexity
- **Event logging** - Audit trail of all operations
- **Multi-agent awareness** - System knows about agents and can coordinate them
- **Basic memory** - Store and retrieve context

---

## Known Limitations 🟡

- **No policy enforcement** - Policy rules designed but not evaluated
- **Single-machine only** - Distributed deployment not yet implemented
- **Basic tiering** - Memory tiers exist but automatic promotion is manual
- **Limited orchestration** - Multi-agent workflows work for simple cases
- **No Jetson bridge** - Polaris designed for Jetson but not connected yet
- **Admin UI incomplete** - Frontend needs backend integration

---

## What's Coming Next 📋

**Sprint 1-2 (Weeks 1-2):** Task execution to production  
- Deploy task queue + Discord bot
- Stability testing with real workloads

**Sprint 3-4 (Weeks 3-4):** Memory optimization  
- PostgreSQL migration
- Automatic tiering implementation

**Sprint 5-6 (Weeks 5-6):** Policy system  
- Policy evaluator engine
- Built-in policy implementation

**Sprint 7-8 (Weeks 7-8):** Governance  
- RBAC enforcement
- Comprehensive audit logging

**Sprint 9+ (Weeks 9+):** Scaling  
- Distributed architecture
- Kubernetes deployment

---

## Getting Help

- **Architecture questions?** → Read [PHASE_3_ARCHITECTURE_DESIGN.md](./docs/PHASE_3_ARCHITECTURE_DESIGN.md)
- **Component not working?** → Check component's README.md
- **Adding new tools?** → See [ToolShed/README.md](./ToolShed/README.md)
- **Memory issues?** → See [Memory/README.md](./Memory/README.md)
- **Need high-level overview?** → Read this file again, then docs/README.md

---

## Quick Reference: Common Tasks

### Add a New Tool
```python
# In ToolShed/__init__.py
my_tool = Tool(
    name="analyze_sentiment",
    implementation=analyze_sentiment_impl,
    description="Analyze text sentiment",
    parameters={"text": "str"},
    base_tags={CapabilityTags.SAFE},
    elevation_tags={CapabilityTags.WEB_ACCESS}
)
registry.register_tool(my_tool)
```

### Create a Task
```python
from agent_task_system import Task, TaskStatus, TaskManager

task = Task(
    id="task-123",
    name="Analyze code quality",
    priority=2,
    assigned_to="researcher-1",
    status=TaskStatus.QUEUED
)
manager.create_task(task)
```

### Store Data in Memory
```python
import httpx

async with httpx.AsyncClient() as client:
    response = await client.post(
        "http://localhost:8000/api/v1/memory/write",
        json={"key": "analysis-123", "value": {...}}
    )
```

### Check System Health
```bash
# Task system
curl http://localhost:8000/health

# Memory service
curl http://localhost:8000/api/v1/health

# Polaris
python polaris_service.py  # Logs startup status
```

---

## File Organization & Cleanup

This repository has gone through several phases of documentation and consolidation:

- `/docs/post_review_waste/` - 266 reference files from phase 2 consolidation (kept for research)
- `/docs/Old_Sources/` - Original documentation before consolidation
- `/docs/` - Consolidated reference documentation (11 focused docs)
- **These** component README files - Code-based documentation reflecting actual implementation

**Why the waste folder?** During phase 2, we consolidated 277 files into 11 focused documents, keeping 266 as reference material. We're now working backwards from code to ensure documentation accuracy.



<!-- BLOCK_SEPARATOR -->

# File Organization & Cleanup

> **TAGS**: technical_architecture/implementation (1.00), tools/integration (0.80), logic_flows/requirements (0.20)

> **TYPE**: detail

---

## Current Version

- **Release:** 0.1.0
- **Last Status Update:** December 22, 2025
- **Build Status:** ✅ Operational
- **Next Milestone:** Phase 4 (Weeks 1-8)

---

## Contact & Questions

For issues or questions about Substrate:
1. Check the relevant component README.md
2. Review docs/PHASE_3_ARCHITECTURE_DESIGN.md
3. Look at actual code implementation in `/agent_task_system`, `/ToolShed`, etc.
4. Check test files for usage examples

---

**Last Page Update:** December 22, 2025  
**Next Review:** January 5, 2026

