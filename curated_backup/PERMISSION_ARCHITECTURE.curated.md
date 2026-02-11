<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/PERMISSION_ARCHITECTURE.md
PROCESSED: 2026-01-17T04:30:17.429756
NOTE: Original source file may no longer exist at this location.
-->

# ToolShed Permission Architecture Design

> **TAGS**: technical_architecture/implementation (1.00), tools/architecture (0.30), logic_flows/requirements (0.20)

> **TYPE**: detail

# ToolShed Permission Architecture Design

**Date:** December 21, 2025  
**Purpose:** Right-sized permission model for tool access control with future-proof design

---

## Problem Statement

Current approach:
- Simple role-based access (EXTERNAL, INTERNAL, GOVERNANCE)
- Binary allow/deny per tool
- No elevation mechanism
- No hard blocklist

Desired:
- Agents can request elevated privileges
- Some tools never allowed (absolute denial)
- Rich permission context for auditing
- Extensible without heavy refactoring

---

## Recommended Architecture: Capability Tags + Elevation Model

### Core Concept

Instead of binary role-based access, use **capability tags** that:
1. **Base tags** - Required for any execution (safety baseline)
2. **Elevation tags** - Optional, must be explicitly requested (privilege escalation)
3. **Forbidden tags** - Absolute blocklist (never allowed, no override)

### Why This Approach

✅ **Simple to build now** - Just 3 set fields per tool/agent  
✅ **Extensible** - Add new tags without changing core logic  
✅ **Audit-friendly** - Elevation requests are explicit and trackable  
✅ **Future-proof** - Can add approval workflows later  
✅ **Fine-grained** - More nuanced than role-based alone  
✅ **Composable** - Tags combine for complex policies  

### Data Model

```python
@dataclass
class Tool:
    name: str
    implementation: Callable
    description: str
    parameters: Dict[str, str]
    
    # Permission tags
    base_tags: Set[str]              # Always required (e.g., {"safe", "public"})
    elevation_tags: Set[str] = None  # Can request (e.g., {"web_access", "rate_limited"})
    forbidden_tags: Set[str] = None  # Absolute denial (e.g., {"destroy_data"})

@dataclass
class Agent:
    agent_id: str
    agent_type: str
    
    # Capability tags
    base_capabilities: Set[str]           # From role/type (e.g., {"safe", "public"})
    requested_capabilities: Set[str] = None  # Elevation requests (e.g., {"web_access"})
    blocked_capabilities: Set[str] = None    # Hard denied (e.g., {"admin"})
```

### Permission Check Logic

```python
def can_execute(tool: Tool, agent: Agent) -> bool:
    agent_caps = agent.base_capabilities | (agent.requested_capabilities or set())
    
    # Check 1: Base tags satisfied?
    if not (tool.base_tags <= agent_caps):
        return False
    
    # Check 2: Elevation tags satisfied?
    if tool.elevation_tags:
        if not (tool.elevation_tags <= agent_caps):
            return False  # Or: escalate for approval
    
    # Check 3: Forbidden tags block everything
    if tool.forbidden_tags and (tool.forbidden_tags & agent_caps):
        return False
    
    # Check 4: Agent's hard blocks respected
    if agent.blocked_capabilities and (tool.base_tags & agent.blocked_capabilities):
        return False
    
    return True
```

---

## Tag Namespaces (Suggested)

### Safety/Scope Tags
```
safe              - No system damage risk
unsafe            - Could harm system/data
sandboxed         - Execution restricted
network_isolated  - No external network
destructive       - Irreversible operation
```

### Access Level Tags
```
public            - Public data only
internal          - System memory access
restricted        - Sensitive operations
```

### Domain Tags
```
memory            - Memory operations
execution         - Code/command execution
filesystem        - File operations
network           - Network operations
governance        - System monitoring
```

### Capability Tags
```
web_access        - External HTTP requests
code_execution    - Run code/bash
file_write        - Write files
git_operations    - Version control
admin_access      - System administration
```

### Elevation Tags
```
elevated          - Needs approval
rate_limited      - Throttled access
logged            - Audit required
```

---

## Example Implementations

### Researcher Agent Tool: `web_search`
```python
web_search = Tool(
    name="web_search",
    implementation=...,
    description="Search public web",
    
    base_tags={"safe", "public", "sandboxed", "network_isolated"},
    elevation_tags={"web_access", "rate_limited"},
    forbidden_tags=None  # Can be elevated
)

# Researcher Agent gets:
researcher.base_capabilities = {"safe", "public", "sandboxed"}
researcher.requested_capabilities = {"web_access"}
# → Can execute: base ✓, elevation ✓, forbidden N/A ✓
```

### Coder Agent Tool: `execute_command`
```python
execute_command = Tool(
    name="execute_command",
    implementation=...,
    description="Run shell commands",
    
    base_tags={"safe", "sandboxed"},
    elevation_tags={"code_execution", "filesystem"},
    forbidden_tags={"admin_access", "destructive"}  # Never allowed
)

# Coder Agent
coder.base_capabilities = {"safe", "sandboxed"}
coder.requested_capabilities = {"code_execution"}
# → Cannot execute: forbidden includes destructive ✓
#   (But elevation to code_execution is OK, admin_access still forbidden)
```

### Echo Agent Tool: `analyze_behavior_pattern`
```python
analyze_behavior = Tool(
    name="analyze_behavior_pattern",
    implementation=...,
    description="Governance: Detect drift/hallucination",
    
    base_tags={"internal", "governance", "safe"},
    elevation_tags=None,  # No elevation needed
    forbidden_tags=None   # Allowed
)

# Echo gets INTERNAL role
echo.base_capabilities = {"internal", "safe", "governance"}
echo.requested_capabilities = None
# → Can execute: base ✓, elevation N/A, forbidden N/A ✓
```

### Psychologist Agent (Governance) - Elevated Blocked
```python
dangerous_tool = Tool(
    name="delete_memory_entry",  # Hypothetical
    implementation=...,
    
    base_tags={"internal"},
    elevation_tags={"destructive"},
    forbidden_tags=None
)

# Psychologist with block
psychologist.base_capabilities = {"internal", "governance"}
psychologist.requested_capabilities = None
psychologist.blocked_capabilities = {"destructive"}  # Hard block
# → Cannot execute: destructive in blocked ✗
#   (Even if requested_capabilities included it, still blocked)
```

---

## Implementation Phases

### Phase 1 (Now): Basic Tag System
- Add `base_tags`, `elevation_tags`, `forbidden_tags` to Tool
- Add `base_capabilities`, `requested_capabilities`, `blocked_capabilities` to Agent
- Implement `can_execute()` permission check
- Map AgentTypes to base capabilities

### Phase 2 (Later): Elevation Workflow
- Approval queue for elevation requests
- Audit logging of escalations
- Time-limited elevation grants
- Rollback capability

### Phase 3 (Future): Policy Engine
- Complex tag combinations
- Contextual permissions (time-of-day, rate limits, etc.)
- Policy composition (AND, OR, NOT operations)
- Delegation chains

---

## Migration Path

**Today:** Register tools with tags
```python
registry.register_tool(
    Tool(
        name="web_search",
        base_tags={"safe", "public"},
        elevation_tags={"web_access"},
        forbidden_tags=None
    )
)
```

**Register agents with capabilities**
```python
researcher = Agent(
    agent_type="researcher",
    base_capabilities={"safe", "public"},
    requested_capabilities={"web_access"}
)
```

**Check permission before execute**
```python
if registry.can_execute(tool, agent):
    await tool.implementation(**payload)
else:
    # Escalate for approval (Phase 2)
    approval_queue.add(agent, tool)
```

---

## Advantages of This Design

| Aspect | Benefit |
|--------|---------|
| **Simplicity** | 3 sets per object, clear semantics |
| **Composability** | Tags combine naturally, no flag explosion |
| **Auditability** | Each tool access traceable to tags |
| **Extensibility** | New tags added without code changes |
| **Stageable** | Can implement in phases |
| **Standards-aligned** | Similar to Unix capabilities, POSIX ACLs |
| **Future-proof** | Base for more complex policies |

---

## Comparison with Alternatives

### Alternative 1: Enum for Every Tool (Rejected)
```python
class ToolPermission(Enum):
    WEB_SEARCH = "web_search"
    CODE_EXECUTE = "code_execute"
    ...
```
**Problem:** Explosion of enums, non-composable

### Alternative 2: Role Hierarchy with Inheritance (Rejected)
```python
Role.CODER inherits from Role.TASK inherits from Role.EXTERNAL
```
**Problem:** Rigid, hard to add cross-cutting concerns

### Alternative 3: Graph-based Policy (Rejected - Too Complex)
```python
agent → needs → capability → requires → tags → tool
```
**Problem:** Overkill for current needs, adds complexity

---

## Recommended: Capability Tags (Selected)

**Why:** Best balance of simplicity, extensibility, and future-proofing.

Works today, scales to tomorrow without major refactoring.

