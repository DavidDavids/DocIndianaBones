<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/IMPLEMENTATION_GUIDE.md
PROCESSED: 2026-01-17T16:55:24.912522
NOTE: Original source file may no longer exist at this location.
-->

# ToolShed Implementation Guide

> **TAGS**: tools/implementation (1.00)

> **TYPE**: detail

# ToolShed Implementation Guide

**Status:** Ready for implementation  
**Date:** December 21, 2025  
**Architecture:** Capability-based access control with elevation support

---

## Quick Start: Register Tools and Create Agents

### 1. Register a Tool with Capability Tags

```python
from HaiberDyn.Substrate.ToolShed import (
    Tool,
    CapabilityTags,
    get_registry
)

# Define tool implementation
async def web_search_impl(query: str, max_results: int = 5) -> dict:
    """Search public web."""
    # TODO: implement web search
    return {"results": []}

# Register tool with capability tags
registry = get_registry()

web_search = Tool(
    name="web_search",
    implementation=web_search_impl,
    description="Search public web for information",
    parameters={"query": "str", "max_results": "int"},
    
    # Capability tags
    base_tags={CapabilityTags.SAFE, CapabilityTags.PUBLIC, CapabilityTags.SANDBOXED},
    elevation_tags={CapabilityTags.WEB_ACCESS, CapabilityTags.RATE_LIMITED},
    forbidden_tags=None  # Can be elevated
)

registry.register(web_search)
```

### 2. Create an Agent Instance

```python
from HaiberDyn.Substrate.ToolShed import AgentType

# Create a researcher agent
researcher = registry.create_agent_instance(
    agent_id="researcher-001",
    agent_type=AgentType.RESEARCHER.value
)

# researcher.base_capabilities now includes:
# {SAFE, PUBLIC, SANDBOXED, MEMORY, NETWORK, LOGGED}
```

### 3. Execute a Tool with Permission Check

```python
# Check if researcher can execute web_search
tool = registry.get_tool("web_search")

if registry.can_execute_tool(tool, researcher):
    result = await tool.execute(
        payload={"query": "Python async/await"},
        agent=researcher
    )
    print(f"Search results: {result}")
else:
    print("Agent lacks permission for this tool")
```

### 4. Request Elevation for Additional Capabilities

```python
# Researcher wants to make more API calls
registry.request_elevation(
    agent=researcher,
    requested_tags={CapabilityTags.WEB_ACCESS},
    reason="Need to fetch full articles for comprehensive research"
)

# Now researcher has both base_capabilities AND requested_capabilities
# Can execute tools that require both
```

---

## Example: Tool Definitions

### Research Tools

```python
# web_fetch - fetch article content
web_fetch = Tool(
    name="web_fetch",
    implementation=web_fetch_impl,
    description="Fetch and parse HTML content from URL",
    parameters={"url": "str", "max_length": "int"},
    
    base_tags={CapabilityTags.SAFE, CapabilityTags.PUBLIC, CapabilityTags.SANDBOXED},
    elevation_tags={CapabilityTags.NETWORK, CapabilityTags.RATE_LIMITED},
    forbidden_tags=None
)

# summarize_text - summarize long content
summarize_text = Tool(
    name="summarize_text",
    implementation=summarize_impl,
    description="Summarize long text to key points",
    parameters={"text": "str", "max_length": "int"},
    
    base_tags={CapabilityTags.SAFE, CapabilityTags.PUBLIC},
    elevation_tags=None,
    forbidden_tags=None
)
```

### Code Execution Tools

```python
# execute_command - run code/bash in sandbox
execute_command = Tool(
    name="execute_command",
    implementation=execute_impl,
    description="Run shell command in sandboxed environment",
    parameters={"command": "str", "timeout": "int"},
    
    base_tags={CapabilityTags.SAFE, CapabilityTags.SANDBOXED},
    elevation_tags={CapabilityTags.CODE_EXECUTION, CapabilityTags.FILESYSTEM},
    forbidden_tags={CapabilityTags.ADMIN_ACCESS, CapabilityTags.DESTRUCTIVE}
    # ^ Coder agent can never get admin access even with elevation request
)

# write_file - write to project files
write_file = Tool(
    name="write_file",
    implementation=write_file_impl,
    description="Write content to file within project scope",
    parameters={"path": "str", "content": "str"},
    
    base_tags={CapabilityTags.SAFE, CapabilityTags.SANDBOXED, CapabilityTags.FILESYSTEM},
    elevation_tags=None,
    forbidden_tags={CapabilityTags.DESTRUCTIVE}  # Can't delete outside scope
)
```

### Governance Tools

```python
# analyze_behavior_pattern - detect drift/hallucination
analyze_behavior = Tool(
    name="analyze_behavior_pattern",
    implementation=analyze_behavior_impl,
    description="Governance: Detect behavioral drift and hallucination",
    parameters={"agent_id": "str", "context": "dict"},
    
    base_tags={CapabilityTags.INTERNAL, CapabilityTags.GOVERNANCE, CapabilityTags.MEMORY},
    elevation_tags=None,
    forbidden_tags=None
)

# verify_constraint_compliance - check decisions
verify_constraint = Tool(
    name="verify_constraint_compliance",
    implementation=verify_impl,
    description="Governance: Verify action aligns with constraints",
    parameters={"action": "str", "context": "dict"},
    
    base_tags={CapabilityTags.INTERNAL, CapabilityTags.GOVERNANCE},
    elevation_tags=None,
    forbidden_tags=None
)
```

---

## Permission Matrix at a Glance

### Researcher Agent
| Tool | Base | Elevation | Can Execute? |
|------|------|-----------|--------------|
| web_search | ✓ | web_access | ✓ after elevation |
| web_fetch | ✓ | network | ✓ after elevation |
| summarize_text | ✓ | - | ✓ |
| execute_command | ✗ | - | ✗ (no CODE_EXECUTION) |
| analyze_behavior | ✗ | - | ✗ (no INTERNAL) |

### Coder Agent
| Tool | Base | Elevation | Can Execute? |
|------|------|-----------|--------------|
| web_search | ✗ | - | ✗ |
| execute_command | ✓ | code_execution | ✓ after elevation |
| write_file | ✓ | - | ✓ (has FILESYSTEM) |
| analyze_behavior | ✗ | - | ✗ |
| delete_memory | ✗ | forbidden | ✗ (DESTRUCTIVE blocked) |

### Echo Agent (Coordination)
| Tool | Base | Elevation | Can Execute? |
|------|------|-----------|--------------|
| web_search | ✗ | - | ✗ |
| execute_command | ✓ | code_execution | ✓ |
| analyze_behavior | ✓ | - | ✓ (has INTERNAL, GOVERNANCE) |
| verify_constraint | ✓ | - | ✓ |
| store_memory | ✓ | - | ✓ |

### Psychologist Agent (Governance)
| Tool | Base | Elevation | Can Execute? |
|------|------|-----------|--------------|
| analyze_behavior | ✓ | - | ✓ (has all base tags) |
| verify_constraint | ✓ | - | ✓ |
| store_memory | ✓ | - | ✓ (INTERNAL + MEMORY) |
| delete_memory | ✗ | forbidden | ✗ (DESTRUCTIVE forbidden even for Psychologist) |

---

## Phase Implementation

### Phase 1 (Now): Basic Capability Tags ✅
- ✅ CapabilityTags class with standard tags
- ✅ Tool dataclass with base_tags, elevation_tags, forbidden_tags
- ✅ AgentInstance with base/requested/blocked capabilities
- ✅ Permission check logic in Tool.can_execute()
- ✅ ToolRegistry with agent type → capabilities mapping
- ✅ Elevation request (immediate grant)

### Phase 2 (Next): Elevation Approval Workflow
- Approval queue for elevation requests
- Time-limited grants
- Audit logging of all elevation decisions
- Revocation capability
- Cost tracking (how many elevations per agent)

### Phase 3 (Future): Policy Engine
- Complex tag combinations (AND, OR, NOT)
- Contextual permissions
- Rate limiting by tag
- Delegation chains
- Policy composition

---

## Implementation Checklist

### Tools to Implement (All)
- [ ] Memory tools (search_memory_internal, search_memory_external, store_memory, query_memory)
- [ ] Task tools (create_task, get_task_status, update_task, list_tasks)
- [ ] Research tools (web_search, web_fetch, summarize_text)
- [ ] Code tools (read_file, write_file, execute_command, git_operations, search_codebase)
- [ ] Planning tools (estimate_effort, identify_dependencies)
- [ ] Governance tools (analyze_behavior_pattern, check_consistency, verify_constraint_compliance)

### Integration Points
- [ ] ToolShed executor integrates with capability-based Tool.execute()
- [ ] API routes agent type → create agent instance → get available tools
- [ ] Polaris passes agent type when requesting tool execution
- [ ] Memory service registered with internal-only tags
- [ ] Task manager integrated with internal tool set

### Testing
- [ ] Researcher can execute research tools only
- [ ] Coder can execute code tools after elevation
- [ ] Coder cannot execute governance tools (no INTERNAL tag)
- [ ] Governance agents can execute all tools in GOVERNANCE domain
- [ ] Forbidden tags block even internal agents
- [ ] Elevation requests are logged

---

## Migration Notes

**Old model (role-based):**
```python
if agent_role == "external":
    allowed_tools = ["web_search", "store_memory"]
```

**New model (capability-based):**
```python
agent = registry.create_agent_instance("researcher-001", "researcher")
available = registry.get_available_tools(agent)
# All tools in available that have permission
```

**Benefit:** Composable, auditable, extensible without code changes.

---

## Reference Implementation

See `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/ToolShed/`:
- `__init__.py` - Core classes (Tool, AgentInstance, ToolRegistry, CapabilityTags)
- `executor.py` - ToolExecutor with capability-based dispatch
- `tools_memory.py` - Memory tools with capability tags
- `tools_tasks.py` - Task tools with capability tags
- `AGENT_TOOL_MAPPING.md` - Complete tool-to-agent mapping
- `PERMISSION_ARCHITECTURE.md` - Design rationale

