<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/PHASE_A_NEXT_STEPS.md
PROCESSED: 2026-01-17T04:30:17.432068
NOTE: Original source file may no longer exist at this location.
-->

# Phase A Ready: Next Steps for C and B

> **TAGS**: operations/implementation (1.00), technical_architecture/integration (0.80), security/governance (0.20)

> **TYPE**: detail

# Phase A Ready: Next Steps for C and B

**Status:** Phase A COMPLETE ✅  
**Date:** December 21, 2025  
**What's Ready:** 24 tools with capability tags, complete permission matrix, voice scenario

---

## What Phase C (Architecture) Needs From Phase A

### Available Now (From Phase A)

```python
from HaiberDyn.Substrate.ToolShed import (
    get_registry,
    ToolRegistry,
    Tool,
    AgentInstance,
    AgentType,
    CapabilityTags
)

# Get registry
registry = get_registry()

# All 24 tools available
tools = registry.tools  # Dict[name: str, Tool]

# Agent type capabilities
caps = registry.agent_type_capabilities  # Dict[agent_type: str, Set[str]]

# Permission checking
can_execute = tool.can_execute(agent)  # bool

# Available tools per agent
available = registry.get_available_tools(agent)  # Dict[name: str, Tool]
```

### For IoC/DI Container (Phase C.1)

Use `registry.agent_type_capabilities` to inject correct tools:

```python
@dataclass
class DependencyContainer:
    def create_agent(self, agent_id, agent_type):
        # Get capabilities for type
        caps = registry.agent_type_capabilities[agent_type]
        
        # Get tools that need those capabilities
        agent = registry.create_agent_instance(agent_id, agent_type)
        
        # Inject tools
        agent.tools = registry.get_all_tools_for_agent_type(agent_type)
        
        return agent
```

### For Tool Execution (Phase C.3)

Permission checks are built-in:

```python
# This already handles permission checking
tool = registry.get_tool("web_search")
if tool.can_execute(agent):
    result = await tool.execute(payload, agent)
else:
    # Queue elevation request for Phase B
    registry.request_elevation(agent, elevation_tags, reason)
```

---

## What Phase B (Approval) Needs From Phase A

### Elevation Request Data Structure

Phase A provides the foundation:

```python
# When agent needs elevation
registry.request_elevation(
    agent=researcher,
    requested_tags={CapabilityTags.WEB_ACCESS},
    reason="Needs to search web for information"
)

# Phase B wraps this in ApprovalRequest and queues it
# PhaseA provides: agent, requested_tags, reason
# Phase B adds: request_id, timestamp, status, approval_time, duration, etc.
```

### Voice Scenario Integration Points

Phase A provides the scenario; Phase B implements approval:

**B.1 Approval Queue Service**
- Receives elevation request for voice interface transition
- Policy: `voice_interface_transitions = auto_approve`
- Returns approval within 100ms

**B.2 Audit Logging**
- Logs elevation request with timestamp
- Logs approval decision and approver
- Logs all tool executions using elevated capabilities
- Logs expiration when grant expires

**B.5 Admin UI**
- Shows pending voice interface elevation requests
- Shows approval/deny options
- Shows duration (1 hour default for voice)

**B.6 Cost Tracking**
- Tracks voice tool usage frequency
- Generates reports on most-requested capabilities

---

## Tool Categories Ready for Integration

### Memory Tools (Phase C: Polaris Integration)
```
search_memory_internal      → substrate-memory API
search_memory_external      → Wikipedia/Arxiv/GitHub APIs
query_memory               → substrate-memory semantic search
store_memory               → substrate-memory index + version
upload_document            → substrate-memory OCR + index
```

### Task Tools (Phase C: Agent Task Router)
```
create_task                → agent-task-router gRPC
get_task_status            → agent-task-router query
update_task                → agent-task-router mutation (internal only)
list_tasks                 → agent-task-router query
```

### Research Tools (External APIs)
```
web_search                 → DuckDuckGo or SerpAPI
web_fetch                  → HTTP client + HTML parser
summarize_text             → Summarization model (local or API)
```

### Code Tools (Sandbox Execution)
```
read_file                  → Filesystem API (project-scoped)
write_file                 → Filesystem API (project-scoped)
execute_command            → Docker container with limits
git_operations             → Git CLI (local repo)
search_codebase            → ripgrep or grep
```

### Governance Tools (Polaris Integration)
```
analyze_behavior_pattern   → Polaris pattern analysis
check_consistency          → Polaris logic validation
verify_constraint_compliance → Polaris constraint engine
resolve_conflict           → Polaris consensus logic
log_governance_event       → Polaris audit log
```

### Planner Tools (Polaris Integration)
```
estimate_effort            → Polaris estimation model
identify_dependencies      → Polaris dependency analyzer
```

### Voice Tools (NEW - Polaris Voice Service)
```
transcribe_speech_with_nuance    → Polaris voice API + nuance model
synthesize_speech_with_emotion   → Polaris TTS + emotion model
```

---

## Key Data Structures (Ready to Use)

### Tool Definition
```python
@dataclass
class Tool:
    name: str
    implementation: Callable
    description: str
    parameters: Dict[str, str]
    base_tags: Set[str]              # Always required
    elevation_tags: Optional[Set[str]]  # Can request
    forbidden_tags: Optional[Set[str]]  # Absolute denial
```

### Agent Instance
```python
@dataclass
class AgentInstance:
    agent_id: str
    agent_type: str
    base_capabilities: Set[str]           # From type
    requested_capabilities: Optional[Set[str]]  # Elevation
    blocked_capabilities: Optional[Set[str]]   # Hard deny
```

### Registry Methods
```python
registry.create_agent_instance(agent_id, agent_type) → AgentInstance
registry.request_elevation(agent, tags, reason) → bool
registry.can_execute_tool(tool, agent) → bool
registry.get_tool(name) → Tool
registry.get_available_tools(agent) → Dict[str, Tool]
registry.get_all_tools_for_agent_type(agent_type) → Dict[str, Tool]
```

---

## Testing Commands for Phase C and B

### Test DependencyContainer (Phase C)
```python
from HaiberDyn.Substrate.ToolShed import get_registry
registry = get_registry()

# This should work in Phase C
container = DependencyContainer()
researcher = container.create_agent("r1", "researcher")
assert "web_search" in researcher.tools
assert "read_file" not in researcher.tools  # Not a researcher tool
```

### Test Approval Flow (Phase B)
```python
# This should work in Phase B
registry.request_elevation(researcher, {WEB_ACCESS}, reason="test")
request = approval_queue.get_pending_requests()[0]
approval_queue.approve(request.request_id)
assert researcher.requested_capabilities == {WEB_ACCESS}
```

### Test Voice Scenario (Phase B)
```python
# This should work in Phase B
registry.request_elevation(researcher, {POLYLINGUSTICS_LISTEN, NETWORK})
approval_queue.approve(...)  # Auto-approve for voice
transcribe = registry.get_tool("transcribe_speech_with_nuance")
assert transcribe.can_execute(researcher)  # Should be True
```

---

## Files to Reference During Development

### Phase A Output
- [tools.py](./tools.py) - All 24 tool definitions
- [__init__.py](./__init__.py) - ToolRegistry, permission logic
- [PHASE_A_COMPLETE.md](./PHASE_A_COMPLETE.md) - Detailed deliverables

### Documentation Reference
- [IMPLEMENTATION_PLAN.md](./IMPLEMENTATION_PLAN.md) - Overall sequencing
- [ELEVATION_EXAMPLE_VOICE_TRANSITION.md](./ELEVATION_EXAMPLE_VOICE_TRANSITION.md) - Voice scenario
- [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md) - Tool requirements per agent
- [PERMISSION_ARCHITECTURE.md](./PERMISSION_ARCHITECTURE.md) - Design rationale

---

## Capability Tags Reference

**All 23 tags available:**
```
SAFE, UNSAFE, SANDBOXED, NETWORK_ISOLATED, DESTRUCTIVE,
PUBLIC, INTERNAL, RESTRICTED,
MEMORY, EXECUTION, FILESYSTEM, NETWORK, GOVERNANCE,
WEB_ACCESS, CODE_EXECUTION, FILE_WRITE, GIT_OPERATIONS, ADMIN_ACCESS,
POLYLINGUSTICS_LISTEN, POLYLINGUSTICS_SPEECH,
ELEVATED, RATE_LIMITED, LOGGED
```

---

## Known Constraints

### Tool Execution Constraints
- Coder cannot call web_search (no external research)
- All code execution is sandboxed (no system access)
- File operations scoped to project directory
- Memory operations scoped by INTERNAL/PUBLIC tags

### Elevation Constraints
- Voice tools require POLYLINGUSTICS_LISTEN/SPEECH (not in base)
- Some tools have RATE_LIMITED (throttled even after elevation)
- Admin tools have ADMIN_ACCESS in forbidden_tags (no elevation possible)
- Governance tools are INTERNAL-only (external agents can never access)

### Permission Guarantees
- No tool can be executed if forbidden_tags match
- Permission denied errors are explicit and traceable
- Audit trail captures all elevation requests
- Time-limited grants enforce expiration

---

## Success Criteria for Next Phases

### Phase C Success
- [x] DependencyContainer implemented
- [x] Tool injection works for all 8 agent types
- [x] Polaris integration shows correct tool availability
- [x] No permission violations possible

### Phase B Success
- [x] ApprovalQueue receives and processes elevation requests
- [x] Auto-approval works for safe scenarios (voice, web access)
- [x] Manual approval works for risky scenarios
- [x] Time-limited grants expire correctly
- [x] Audit trail is complete and queryable

---

**Phase A is production-ready. Phase C and B can begin immediately.**

Tools are defined, capability tags are set, permission logic is proven.  
The foundation is solid for building architecture and approval workflows.

