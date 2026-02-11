<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/PHASE_A_QUICK_REF.md
PROCESSED: 2026-01-17T16:55:25.263646
NOTE: Original source file may no longer exist at this location.
-->

# Phase A Quick Reference

> **TAGS**: logic_flows/implementation (1.00), ai_compatibility/integration (0.50), tools/documentation (0.30)

> **TYPE**: detail

# Phase A Quick Reference

**Phase A Status:** ✅ COMPLETE  
**Tools:** 24 implemented  
**Capability Tags:** 23  
**Agent Types:** 8 mapped  
**Documentation:** Complete

---

## Quick Start

```python
from HaiberDyn.Substrate.ToolShed import get_registry

registry = get_registry()

# Get a tool
tool = registry.get_tool("web_search")

# Create an agent
agent = registry.create_agent_instance("r1", "researcher")

# Check permission
if tool.can_execute(agent):
    result = await tool.execute({"query": "AI"}, agent)

# Request elevation
registry.request_elevation(agent, {"polylingustics_listen"}, "voice mode")
```

---

## Tool Categories

| Category | Count | Examples |
|----------|-------|----------|
| Memory | 5 | search_*, query_*, store_* |
| Task | 4 | create_*, get_*, list_* |
| Research | 3 | web_*, summarize_* |
| Code | 5 | read_*, write_*, execute_* |
| Governance | 5 | analyze_*, check_*, verify_* |
| Planner | 2 | estimate_*, identify_* |
| Voice | 2 | transcribe_*, synthesize_* |
| State | 1 | get_agent_state |

---

## Capability Tags (23)

**Safety:** SAFE, UNSAFE, SANDBOXED, NETWORK_ISOLATED, DESTRUCTIVE  
**Access:** PUBLIC, INTERNAL, RESTRICTED  
**Domain:** MEMORY, EXECUTION, FILESYSTEM, NETWORK, GOVERNANCE  
**Capability:** WEB_ACCESS, CODE_EXECUTION, FILE_WRITE, GIT_OPERATIONS, ADMIN_ACCESS  
**Polylingustics:** POLYLINGUSTICS_LISTEN, POLYLINGUSTICS_SPEECH  
**Audit:** ELEVATED, RATE_LIMITED, LOGGED

---

## Agent Type Tool Counts

```
Psychologist     7 tools  (governance)
Consensus        6 tools  (governance)
Iris             7 tools  (strategic)
Echo            10 tools  (coordinator)
Researcher       4 tools  (execution)
Coder            6 tools  (execution)
Planner          7 tools  (execution)
Task             2 tools  (execution)
```

---

## Key APIs

```python
# Registry methods
registry.create_agent_instance(id, type) → AgentInstance
registry.request_elevation(agent, tags, reason) → bool
registry.can_execute_tool(tool, agent) → bool
registry.get_tool(name) → Tool
registry.get_available_tools(agent) → Dict[str, Tool]
registry.get_all_tools_for_agent_type(type) → Dict[str, Tool]

# Tool methods
tool.can_execute(agent) → bool
await tool.execute(payload, agent) → Any

# Agent properties
agent.agent_id
agent.agent_type
agent.base_capabilities: Set[str]
agent.requested_capabilities: Set[str]
agent.blocked_capabilities: Set[str]
```

---

## Voice Elevation Scenario

**Trigger:** User switches interface from text → voice  
**Request:** `request_elevation(agent, {POLYLINGUSTICS_LISTEN, POLYLINGUSTICS_SPEECH})`  
**Approval:** Auto-approved (voice interface safe)  
**Duration:** 1 hour  
**Tools:** transcribe_speech_with_nuance, synthesize_speech_with_emotion  
**Audit:** Full trail from request to expiration

---

## Integration Checklist

### For Phase C (Architecture)
- [ ] Import `get_registry()` and `AgentInstance`
- [ ] Use `registry.agent_type_capabilities` for DI
- [ ] Call `tool.can_execute()` before execution
- [ ] Queue elevation requests to Phase B

### For Phase B (Approval)
- [ ] Intercept `request_elevation()` calls
- [ ] Implement approval policies
- [ ] Add time-limited grants
- [ ] Log all elevations to audit trail

---

## Common Questions

**Q: Can an agent execute a tool?**  
A: Yes, if: base_tags ⊆ capabilities AND elevation_tags ⊆ capabilities AND forbidden_tags ∩ capabilities = ∅

**Q: How to add a new tool?**  
A: Create dict in tools.py, add to ALL_TOOLS registry, permission checks automatic

**Q: How to request elevation?**  
A: `registry.request_elevation(agent, {NEW_TAG}, "reason")`

**Q: What happens after elevation request?**  
A: Phase B (to be implemented) queues it, applies policy, grants if approved

**Q: How are voice tools special?**  
A: They have elevation_tags=POLYLINGUSTICS_LISTEN/SPEECH. Safe to auto-approve.

---

## File References

| Need | File |
|------|------|
| Implementation | tools.py |
| Registry | __init__.py |
| Full Details | PHASE_A_COMPLETE.md |
| Next Steps | PHASE_A_NEXT_STEPS.md |
| Voice Scenario | ELEVATION_EXAMPLE_VOICE_TRANSITION.md |
| Master Index | PHASE_A_MASTER_INDEX.md |

---

## Phase A Metrics

```
Tools:              24
Tags:               23
Agent Types:        8
Lines Code:         1050+
Lines Docs:         2500+
Errors:             0
Tests Passing:      ✓
```

---

**Status: Ready for Phase C and B**

