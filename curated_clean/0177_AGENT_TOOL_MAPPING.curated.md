<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/AGENT_TOOL_MAPPING.md
PROCESSED: 2026-01-17T16:55:24.360010
NOTE: Original source file may no longer exist at this location.
-->

# Agent Type to Tool Mapping

> **TAGS**: logic_flows/implementation (1.00), memory/requirements (0.80), technical_architecture/deployment (0.20)

> **TYPE**: detail

# Agent Type to Tool Mapping

**Status:** Architecture Definition for ToolShed Implementation  
**Date:** December 21, 2025  
**Purpose:** Define which tools each agent type requires, enabling IoC/DI pattern for tool injection

---

## Overview

The HaiberDyn architecture defines a clear hierarchy of agent types (from AGENT_HIERARCHY.md):

1. **Governance Layer** - Psychologist Agent, Consensus Agent
2. **Strategic Layer** - Iris (singular high-reasoning partner)
3. **Coordination Layer** - Echo (multi-instance orchestrator)
4. **Execution Layer** - Task Agents (workers, ephemeral)
5. **Specialized Agents** - Domain-specific agents

Each agent type requires a specific set of tools to fulfill its role and responsibilities.

---

## Agent Type Definitions

### 1. PSYCHOLOGIST_AGENT (Governance)

**Role:** Monitor behavior for drift, hallucination, inconsistencies. Enforce system constraints.

**Responsibilities:**
- Pattern recognition for hallucination/drift
- Logical consistency checking
- Behavioral continuity monitoring
- Temporal awareness verification

**Required Tools:**

| Tool | Purpose | Role | Notes |
|------|---------|------|-------|
| `analyze_behavior_pattern` | Detect drift/hallucination patterns | internal-agent | Cross-reference multiple agent outputs |
| `check_consistency` | Verify logical consistency across statements | internal-agent | Compare historical behavior |
| `search_memory_internal` | Access full memory for analysis | internal-agent | No external restrictions |
| `query_memory` | Retrieve specific memory entries | internal-agent | Pattern matching queries |
| `get_agent_state` | Retrieve state of monitored agents | internal-agent | Status, iterations, goals |
| `get_task_status` | Check task completion/blocking | internal-agent | Determine if escalation needed |
| `log_governance_event` | Record governance decisions | internal-agent | Audit trail of corrections |

**Tool Access Level:** FULL (internal-agent only, unrestricted)

---

### 2. CONSENSUS_AGENT (Governance)

**Role:** Enforce constraints, verify alignment, resolve conflicts. Make governance rulings.

**Responsibilities:**
- Constraint enforcement
- Alignment verification
- Decision justification checks
- Conflict resolution

**Required Tools:**

| Tool | Purpose | Role | Notes |
|------|---------|------|-------|
| `verify_constraint_compliance` | Check if action violates constraints | internal-agent | Gate all major decisions |
| `search_memory_internal` | Access system constraints & principles | internal-agent | Full access to governance docs |
| `query_memory` | Retrieve decision history | internal-agent | Analyze precedent |
| `get_agent_state` | Retrieve agent attempting action | internal-agent | Context for ruling |
| `resolve_conflict` | Make ruling on conflicting directives | internal-agent | Consensus logic |
| `log_governance_event` | Record ruling and escalation | internal-agent | Audit trail |

**Tool Access Level:** FULL (internal-agent only)

---

### 3. IRIS (Strategic Layer)

**Role:** High-level architectural reasoning, deep planning, strategic stewardship. Singular instance.

**Responsibilities:**
- Deep reasoning and planning
- Architectural interpretation
- Long-term intent preservation
- Advising Echo and human operator

**Required Tools:**

| Tool | Purpose | Role | Notes |
|------|---------|------|-------|
| `search_memory_internal` | Access architecture docs, vision, history | internal-agent | No restrictions |
| `query_memory` | Retrieve specific context | internal-agent | Deep contextual retrieval |
| `store_memory` | Update strategic decisions | internal-agent | Preserve intent over time |
| `get_agent_state` | Monitor Echo instances | internal-agent | Check alignment |
| `list_tasks` | Review pending work | internal-agent | Understand scope |
| `get_task_status` | Track task completion | internal-agent | Monitor progress |
| `create_task` | Create new objectives for Echo | internal-agent | Decompose goals |

**Tool Access Level:** FULL (internal-agent only)

---

### 4. ECHO (Coordination Layer)

**Role:** Orchestrate execution, maintain alignment, delegate tasks. Multi-instance.

**Responsibilities:**
- Task decomposition
- Worker delegation
- Progress tracking
- Documentation updates
- Continuity maintenance

**Required Tools:**

| Tool | Purpose | Role | Notes |
|------|---------|------|-------|
| `search_memory_internal` | Load architecture context | internal-agent | Architecture docs required |
| `query_memory` | Retrieve project context | internal-agent | State of current objectives |
| `store_memory` | Update coordination state | internal-agent | Track progress |
| `create_task` | Delegate to task agents | internal-agent | Create work items |
| `get_task_status` | Monitor worker progress | internal-agent | Track completion |
| `update_task` | Update task status | internal-agent | Move tasks to completion |
| `list_tasks` | View all pending work | internal-agent | Full scope visibility |
| `get_agent_state` | Check worker state | internal-agent | Health monitoring |

**Tool Access Level:** MOSTLY FULL (internal-agent, restricted from modifying governance/architecture docs)

---

### 5. RESEARCHER_AGENT (Task/Specialized)

**Role:** Gather, analyze, synthesize information on any topic. Ephemeral worker agent.

**Responsibilities:**
- Web search for information
- Content fetching and parsing
- Information synthesis
- Finding documentation

**Required Tools:**

| Tool | Purpose | Role | Notes |
|------|---------|------|-------|
| `web_search` | Search web for information | external-agent | Rate-limited, public sources |
| `web_fetch` | Fetch and parse content | external-agent | HTML parsing, clean text extraction |
| `summarize_text` | Summarize long content | external-agent | Abstract to key findings |
| `search_memory_external` | Retrieve prior research | external-agent | Public research only |
| `store_memory` | Save research findings | external-agent | Structured research storage |
| `query_memory` | Retrieve related research | external-agent | Find similar investigations |

**Tool Access Level:** EXTERNAL (limited, research-focused)

---

### 6. CODER_AGENT (Task/Specialized)

**Role:** Write, test, debug, review code. Fast execution within scope.

**Responsibilities:**
- Code generation
- Testing and validation
- Debugging
- Code review

**Required Tools:**

| Tool | Purpose | Role | Notes |
|------|---------|------|-------|
| `read_file` | Read source code | external-agent | Public repo paths only |
| `write_file` | Create/modify code files | external-agent | Within project scope |
| `execute_command` | Run tests, build | external-agent | Sandboxed execution |
| `git_operations` | Commit, branch, push | external-agent | Version control |
| `search_codebase` | Find code patterns | external-agent | Grep-like search |
| `query_memory` | Retrieve coding context | external-agent | Public only |
| `store_memory` | Log implementation notes | external-agent | Structured code decisions |

**Tool Access Level:** EXTERNAL (scoped to project, sandboxed execution)

---

### 7. PLANNER_AGENT (Task/Specialized)

**Role:** Decompose goals, identify dependencies, create timelines. Fast planning execution.

**Responsibilities:**
- Goal decomposition
- Dependency mapping
- Timeline creation
- Risk identification

**Required Tools:**

| Tool | Purpose | Role | Notes |
|------|---------|------|-------|
| `query_memory` | Load project context | external-agent | Understanding current scope |
| `search_memory_external` | Find similar past projects | external-agent | Historical patterns |
| `create_task` | Propose sub-tasks | external-agent | Decompose into work items |
| `store_memory` | Save planning output | external-agent | Plan documentation |
| `get_task_status` | Check related tasks | external-agent | Dependency analysis |
| `estimate_effort` | Generate time estimates | external-agent | Planning calculations |
| `identify_dependencies` | Map task relationships | external-agent | Precedence logic |

**Tool Access Level:** EXTERNAL (planning-only, read-heavy)

---

### 8. TASK_AGENT (Execution Layer - Base)

**Role:** Generic worker for simple tasks. Ephemeral, tightly scoped.

**Responsibilities:**
- Execute assigned tasks
- Produce concrete outputs
- Report status

**Required Tools:**

| Tool | Purpose | Role | Notes |
|------|---------|------|-------|
| `query_memory` | Load task context | external-agent | Get assignment details |
| `search_memory_external` | Find relevant prior work | external-agent | Public only |
| `store_memory` | Log task completion | external-agent | Execution record |
| `get_task_status` | Check own task | external-agent | Self-awareness |

**Tool Access Level:** MINIMAL (basic task support)

---

## Memory Tool Breakdown

### Tools by Access Level

#### Internal-Agent Tools (Governance, Iris, Echo only)
- `search_memory_internal` - Full unrestricted memory access
- `query_memory` - With full parameter set
- `store_memory` - Write to any namespace
- `upload_document` - Store architecture docs
- `analyze_behavior_pattern` - Governance-specific
- `check_consistency` - Governance-specific
- `verify_constraint_compliance` - Governance-specific
- `resolve_conflict` - Governance-specific
- `log_governance_event` - Governance audit trail
- `get_agent_state` - Full agent state visibility
- `get_task_status` - Full task visibility
- `list_tasks` - All pending tasks
- `update_task` - Task state modification
- `create_task` - Create work items

#### External-Agent Tools (Task/Specialized agents)
- `search_memory_external` - Public research-only memory
- `query_memory` - Limited to public namespaces
- `store_memory` - Write to scoped namespaces
- `web_search` - Public web search
- `web_fetch` - URL fetching
- `summarize_text` - Text processing
- `read_file` - Project-scoped reads
- `write_file` - Project-scoped writes
- `execute_command` - Sandboxed
- `git_operations` - Version control
- `search_codebase` - Code search
- `estimate_effort` - Calculations
- `identify_dependencies` - Analysis
- `get_task_status` - Own task only
- `create_task` - Propose subtasks (Planner only)

---

## Tool Implementation Status

### Completed (ToolShed v1)
- [x] ToolRegistry structure
- [x] AgentRole enum (external-agent, internal-agent)
- [x] Permission matrix
- [x] ToolExecutor with role checking
- [x] Stub implementations for memory tools
- [x] Stub implementations for task tools

### Pending Implementation

**Memory Tools (to integrate with substrate-memory service):**
- [ ] `search_memory_internal` - Full access variant
- [ ] `search_memory_external` - Public-only variant  
- [ ] `query_memory` - Parameterized retrieval
- [ ] `store_memory` - Structured storage
- [ ] `upload_document` - File import

**Governance Tools (specific to Psychologist/Consensus agents):**
- [ ] `analyze_behavior_pattern`
- [ ] `check_consistency`
- [ ] `verify_constraint_compliance`
- [ ] `resolve_conflict`
- [ ] `log_governance_event`

**Research Tools:**
- [ ] `web_search`
- [ ] `web_fetch`
- [ ] `summarize_text`

**Coder Tools:**
- [ ] `read_file`
- [ ] `write_file`
- [ ] `execute_command`
- [ ] `git_operations`
- [ ] `search_codebase`

**Planner Tools:**
- [ ] `estimate_effort`
- [ ] `identify_dependencies`

**Agent Management Tools:**
- [ ] `get_agent_state`
- [ ] `get_task_status`
- [ ] `list_tasks`
- [ ] `update_task`
- [ ] `create_task`

---

## Dependency Injection Pattern

When an agent initializes, the ToolShed should:

1. **Receive** agent role and type
2. **Query** ToolRegistry for allowed tools
3. **Filter** tools by role-based permissions
4. **Inject** into agent instance via constructor or property

Example:

```python
# Agent initialization with DI
agent_type = "researcher"
agent_role = AgentRole.EXTERNAL_AGENT

available_tools = toolshed.get_available_tools(agent_role)
researcher = ResearcherAgent(tools=available_tools)
```

---

## Reference

**Source Documents:**
- [AGENT_HIERARCHY.md](./AGENT_HIERARCHY.md) - Agent types and responsibilities
- [AGENT_LIFECYCLE.md](./AGENT_LIFECYCLE.md) - Agent lifecycle and escalation
- [TASK_FLOW.md](./TASK_FLOW.md) - End-to-end task execution flow

