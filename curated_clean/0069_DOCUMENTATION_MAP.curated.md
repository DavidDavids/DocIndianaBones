<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/DOCUMENTATION_MAP.md
PROCESSED: 2026-01-17T16:55:23.231056
NOTE: Original source file may no longer exist at this location.
-->

# Substrate Documentation Map

> **TAGS**: technical_architecture/implementation (1.00), operations/architecture (0.70), ai_compatibility/requirements (0.30)

> **TYPE**: detail

# Substrate Documentation Map

**Quick Reference Guide** - Find the docs you need

---

## 🎯 Start Here

**First Time?** → [Substrate/README.md](./README.md)  
**Quick Example?** → Find your use case below  
**Full Reference?** → [PHASE_3_ARCHITECTURE_DESIGN.md](./docs/PHASE_3_ARCHITECTURE_DESIGN.md)  
**Implementation?** → [PHASE_4_IMPLEMENTATION_ROADMAP.md](./docs/PHASE_4_IMPLEMENTATION_ROADMAP.md)

---

## 📚 Component Documentation

```
Substrate Architecture
│
├─ 🔧 Task System (agent_task_system/)
│   └─ README.md
│       What: Core task execution engine
│       How: Create, route, execute, track tasks
│       Status: ✅ Working
│       Use: Creating tasks, managing queue
│
├─ 🛠️  ToolShed/
│   └─ README.md (existing)
│       What: Tool registry and permissions
│       How: Capability-based access control
│       Status: ✅ Complete (50+ tools)
│       Use: Adding tools, setting permissions
│
├─ 💾 Memory System (Memory/)
│   └─ README.md
│       What: Multi-tier persistence
│       How: Working → persistent → archive
│       Status: 🟡 Operational
│       Use: Storing task data, agent context
│
├─ 🌐 Polaris (../Polaris/)
│   └─ README.md
│       What: MCP bridge and edge gateway
│       How: Copilot → Polaris → Substrate
│       Status: ✅ Core working / 🟡 Jetson planned
│       Use: External task submission, memory management
│
└─ 🖥️  Admin Dashboard (UI/)
    └─ README.md
        What: Web-based admin interface
        How: React TypeScript components
        Status: 🟡 Components built, backend pending
        Use: Monitoring, task/agent management
```

---

## 🔍 Find What You Need

### "I want to..."

#### ...create a task
**File:** [agent_task_system/README.md](./agent_task_system/README.md#create-a-task)

```python
from agent_task_system import Task, TaskManager, MemoryBackend

manager = TaskManager(storage_backend=MemoryBackend())
task = Task(id="task-001", title="Analyze code")
manager.create_task(task)
```

#### ...execute a tool
**File:** [ToolShed/README.md](./ToolShed/README.md) (to be created)

```python
from ToolShed import Tool, registry

available_tools = registry.get_available_tools(agent)
result = await tool.execute(payload, agent)
```

#### ...store data in memory
**File:** [Memory/README.md](./Memory/README.md#working-memory)

```python
await client.post(
    "http://memory:8000/api/v1/memory/write",
    json={"key": "task-123", "value": {...}, "tier": "working"}
)
```

#### ...integrate with Copilot
**File:** [Polaris/README.md](../Polaris/README.md#handle-mcp-request-from-copilot)

```python
service = PolarisService()
result = await service.handle_mcp_request(mcp_request)
```

#### ...understand the architecture
**File:** [PHASE_3_ARCHITECTURE_DESIGN.md](./docs/PHASE_3_ARCHITECTURE_DESIGN.md)

```
See the 10-layer stack and component relationships
```

#### ...see the roadmap
**File:** [PHASE_4_IMPLEMENTATION_ROADMAP.md](./docs/PHASE_4_IMPLEMENTATION_ROADMAP.md)

```
See 8-week sprint breakdown and success criteria
```

#### ...check system health
**Files:** Each component README has health check section

```bash
# Task system
curl http://localhost:8000/health

# Memory service
curl http://localhost:8000/api/v1/health

# Polaris
python polaris_service.py  # Check startup logs
```

---

## 📊 Current Status

| Component | Status | Details | Doc |
|-----------|--------|---------|-----|
| **Task Queue** | ✅ Ready | CRUD, validation, routing | [📖](./agent_task_system/README.md) |
| **ToolShed** | ✅ Ready | 50+ tools, 8 agents, permissions | [📖](./ToolShed/README.md) |
| **Memory** | 🟡 Partial | Working+persistent tiers, archive pending | [📖](./Memory/README.md) |
| **Polaris** | ✅ Partial | MCP working, Jetson placeholder | [📖](../Polaris/README.md) |
| **Admin UI** | 🟡 Partial | Components built, backend pending | [📖](./UI/README.md) |
| **Policy Engine** | ❌ Not started | Designed, not coded | [📖](./docs/PHASE_3_ARCHITECTURE_DESIGN.md) |

---

## 🏗️ Project Structure

```
HaiberDyn/
│
├── Substrate/                          ← You are here
│   ├── README.md                       ← Start here (high-level)
│   ├── IMPLEMENTATION_PLAN.md          ← Phase 4 guidance
│   ├── PHASE_4_PROGRESS.md             ← What we just created
│   ├── DOCUMENTATION_MAP.md            ← This file
│   │
│   ├── agent_task_system/              ← Task execution
│   │   └── README.md                   ✅ Component docs
│   │
│   ├── ToolShed/                       ← Tools & permissions
│   │   └── README.md                   ✅ Component docs (update needed)
│   │
│   ├── Memory/                         ← Persistence
│   │   ├── README.md                   ✅ Component docs
│   │   ├── app/
│   │   │   └── main.py                 (FastAPI application)
│   │   └── Dockerfile
│   │
│   ├── UI/                             ← Admin dashboard
│   │   ├── README.md                   ✅ Component docs
│   │   ├── AdminDashboard.tsx
│   │   └── AdminDashboard.css
│   │
│   └── docs/
│       ├── PHASE_3_ARCHITECTURE_DESIGN.md      ← Complete spec
│       ├── PHASE_4_IMPLEMENTATION_ROADMAP.md   ← Sprint plan
│       ├── README.md                           ← Doc index
│       └── [11 consolidated reference docs]    ← Phase 2 output
│
└── Polaris/                            ← MCP bridge
    ├── README.md                       ✅ Component docs
    ├── polaris_service.py
    └── [other MCP files]
```

---

## 📖 Reading Order (Recommended)

### For Understanding the System (30 minutes)
1. **Substrate/README.md** (5 min) - What is Substrate?
2. **PHASE_3_ARCHITECTURE_DESIGN.md** (15 min) - How it works
3. **Component READMEs** (10 min) - Specific details

### For Implementation (1-2 hours)
1. **PHASE_4_IMPLEMENTATION_ROADMAP.md** (20 min) - What we're building
2. **agent_task_system/README.md** (20 min) - How to create tasks
3. **Memory/README.md** (20 min) - How to store data
4. **Your use case README** (20 min) - Specific component

### For Deep Dive (2-3 hours)
1. All component READMEs
2. PHASE_3_ARCHITECTURE_DESIGN.md (full)
3. PHASE_4_IMPLEMENTATION_ROADMAP.md (full)
4. Source code in each component

---

## 🔗 Cross-References

### Task System Depends On
- ToolShed (for tool execution)
- Memory (for task state storage)

### ToolShed Depends On
- Task System (for task context)
- Memory (for tool results)

### Memory Depends On
- Configuration (environment variables)
- Storage backends (SQLite, PostgreSQL, S3)

### Polaris Depends On
- Task System (for task creation)
- Memory (for agent context)
- ToolShed (for tool execution)

### Admin Dashboard Depends On
- All above (for data to display)
- Backend API (not yet implemented)

---

## 🎯 Quick Links by Role

### Software Engineer
- [Substrate/README.md](./README.md) - Overview
- [agent_task_system/README.md](./agent_task_system/README.md) - Task system details
- [ToolShed/README.md](./ToolShed/README.md) - Tool system details
- [PHASE_3_ARCHITECTURE_DESIGN.md](./docs/PHASE_3_ARCHITECTURE_DESIGN.md) - Full architecture

### DevOps / Infrastructure
- [Memory/README.md](./Memory/README.md) - Storage configuration
- [Polaris/README.md](../Polaris/README.md) - Deployment options
- [PHASE_4_IMPLEMENTATION_ROADMAP.md](./docs/PHASE_4_IMPLEMENTATION_ROADMAP.md) - Timeline
- [Substrate/README.md](./README.md#running-locally) - Local setup

### Product Manager
- [PHASE_3_ARCHITECTURE_DESIGN.md](./docs/PHASE_3_ARCHITECTURE_DESIGN.md) - System capabilities
- [PHASE_4_IMPLEMENTATION_ROADMAP.md](./docs/PHASE_4_IMPLEMENTATION_ROADMAP.md) - Timeline and scope
- [Component status tables](./README.md#current-implementation-status) - What's ready

### Operations
- [Substrate/README.md](./README.md#current-implementation-status) - System status
- [Admin Dashboard/README.md](./UI/README.md) - Monitoring interface
- [PHASE_4_IMPLEMENTATION_ROADMAP.md](./docs/PHASE_4_IMPLEMENTATION_ROADMAP.md) - Rollout plan
- Component "Next Steps" sections - What needs attention

---

## 🚀 Getting Started (5 Steps)

1. **Read Overview** (5 min)
   - Substrate/README.md

2. **Understand Architecture** (15 min)
   - PHASE_3_ARCHITECTURE_DESIGN.md (executive summary)

3. **Pick Your Component** (5 min)
   - Choose from: task system, memory, ToolShed, Polaris, UI

4. **Read Component Docs** (20 min)
   - Component README.md
   - Focus on "Current Implementation Status" and "How to Use It"

5. **Run a Simple Example** (30 min)
   - Follow code example in component README
   - Test with simple inputs
   - Debug if needed

---

## ❓ FAQ

**Q: Where do I start?**  
A: This file (📍 you are here), then Substrate/README.md

**Q: What's actually working?**  
A: See status tables in each component README (✅ = working)

**Q: What's the timeline?**  
A: PHASE_4_IMPLEMENTATION_ROADMAP.md (8-12 weeks)

**Q: How do I add a new tool?**  
A: ToolShed/README.md (will be updated with code)

**Q: How do I debug?**  
A: Each component README has troubleshooting section

**Q: Is there code documentation?**  
A: Yes, code examples in every component README

**Q: What's Jetson?**  
A: See Polaris/README.md (edge compute, coming Sprint 5)

**Q: When will the admin dashboard work?**  
A: UI/README.md says Sprint 3 (backend integration)

**Q: How is this organized?**  
A: This file shows the structure (📍 see above)

---

## 📝 Document Maintenance

These documents are the **source of truth** for Substrate implementation.

**Keeping them accurate:**
- Update after each sprint
- Add code examples from implementation
- Move completed items to ✅
- Mark in-progress with 🟡
- Mark not-started with ❌
- Mark planned with 📋

**Contributing:**
- Find errors? Fix immediately
- Code changed? Update docs same day
- New component? Create README immediately
- Completed feature? Update status and move to ✅

---

## 📞 When You Get Stuck

1. **System not responding?**
   - Check health endpoints in component README

2. **Code example doesn't work?**
   - Verify you're using the right version
   - Check component status (is it ✅?)
   - See "How to Use It" section

3. **Don't understand architecture?**
   - Start with Substrate/README.md
   - Then PHASE_3_ARCHITECTURE_DESIGN.md
   - Then component-specific READMEs

4. **Feature not available?**
   - Check status matrix (might be 🟡 or ❌)
   - Check "Next Steps" section (when will it be ready?)
   - See roadmap for timeline

5. **Documentation is wrong?**
   - **Fix it immediately** (trust is critical)
   - Update the relevant README
   - Update this cross-reference if needed

---

**Last Updated:** December 22, 2025  
**Created During:** Phase 4 documentation sprint  
**Accuracy:** Code-verified ✅

Next: Read the README.md in this directory →

