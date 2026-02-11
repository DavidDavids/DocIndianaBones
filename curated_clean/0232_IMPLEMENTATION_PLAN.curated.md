<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/IMPLEMENTATION_PLAN.md
PROCESSED: 2026-01-17T16:55:24.921430
NOTE: Original source file may no longer exist at this location.
-->

# ToolShed Implementation Plan: A, B, C Sequencing

> **TAGS**: tools/implementation (1.00), technical_architecture/integration (0.70), security/testing (0.30)

> **TYPE**: detail

# ToolShed Implementation Plan: A, B, C Sequencing

**Status:** Master plan for all three phases  
**Date:** December 21, 2025  
**Scope:** Tools (A) → Architecture (C) → Approval Workflows (B)  
**Total Effort:** 10-12 weeks (optimal parallel execution where possible)

---

## Executive Summary

All three work streams (A, B, C) must be completed. Optimal sequence is **A → C → B** because:

1. **Phase A (Tools)** - Foundation: Build all tool implementations with capability tags
2. **Phase C (Architecture)** - Infrastructure: Design IoC/DI and Polaris integration patterns
3. **Phase B (Approval)** - Workflows: Implement elevation approval system with full infrastructure

This order ensures each phase unblocks the next while building progressively toward the complete vision.

---

## Elevation Example: Voice/Language Transition

### Scenario
Agent in text mode (reads/writes) transitions to voice mode via human interface.

### Elevation Request
```python
# Agent realizes it's now voice-enabled and needs new capabilities
registry.request_elevation(
    agent=researcher_instance,
    requested_tags={
        CapabilityTags.POLYLINGUSTICS_LISTEN,      # Understand human speech nuance
        CapabilityTags.POLYLINGUSTICS_SPEECH       # Add emotional inflection to output
    },
    reason="User switched interface from text to voice. Need to understand spoken nuance and inject feeling into responses."
)
```

### New Capability Tags (To Add)
```python
# In CapabilityTags class
POLYLINGUSTICS_LISTEN = "polylingustics_listen"    # Understand speech nuance, accent, emotion
POLYLINGUSTICS_SPEECH = "polylingustics_speech"    # Synthesize voice with feeling, emotion, pacing
```

### Tools Requiring These Tags

**Tool 1: transcribe_speech_with_nuance**
```python
transcribe_speech = Tool(
    name="transcribe_speech_with_nuance",
    implementation=transcribe_impl,
    description="Convert human speech to text, preserving emotional/contextual nuance",
    parameters={"audio_bytes": "bytes", "language": "str"},
    
    base_tags={SAFE, SANDBOXED, NETWORK_ISOLATED},
    elevation_tags={POLYLINGUSTICS_LISTEN, RATE_LIMITED},  # Can request
    forbidden_tags=None
)
```

**Tool 2: synthesize_speech_with_emotion**
```python
synthesize_speech = Tool(
    name="synthesize_speech_with_emotion",
    implementation=synthesize_impl,
    description="Convert text to speech with emotional inflection, pacing, emphasis",
    parameters={"text": "str", "emotion": "str", "speaker_profile": "dict"},
    
    base_tags={SAFE, SANDBOXED, NETWORK_ISOLATED},
    elevation_tags={POLYLINGUSTICS_SPEECH, RATE_LIMITED},  # Can request
    forbidden_tags=None
)
```

### Where This Knowledge Lives

**Primary Location:** [ELEVATION_EXAMPLE_VOICE_TRANSITION.md](./ELEVATION_EXAMPLE_VOICE_TRANSITION.md)
- Full scenario walkthrough
- Code examples
- Integration points
- UI mockup for approval

**References:**
- [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md) - Add POLYLINGUSTICS tools to all agent types
- [PERMISSION_ARCHITECTURE.md](./PERMISSION_ARCHITECTURE.md#phase-2-next) - Elevation workflow context
- Phase B tasks in this document

---

## Phase A: Tool Implementation (3-4 weeks)

### Objectives
✅ All 40+ tools implemented with capability tags  
✅ Executor integrated with can_execute() checks  
✅ Permission matrix validated for all 8 agent types  
✅ Phase 1 fully operational

### Tasks

#### A.1: Memory Tools (1 week)
**Status:** Currently stubs, need integration with substrate-memory service

| Tool | Status | Effort | Dependencies |
|------|--------|--------|--------------|
| search_memory_internal | TODO | 2h | substrate-memory HTTP API |
| search_memory_external | TODO | 2h | substrate-memory HTTP API |
| query_memory | TODO | 2h | substrate-memory HTTP API |
| store_memory | TODO | 2h | substrate-memory HTTP API |
| upload_document | TODO | 3h | substrate-memory HTTP API, file validation |

**Deliverable:** All 5 memory tools working, tested against actual substrate-memory service

#### A.2: Task Tools (1 week)
**Status:** Currently stubs, need integration with task manager

| Tool | Status | Effort | Dependencies |
|------|--------|--------|--------------|
| create_task | TODO | 2h | Task manager service |
| get_task_status | TODO | 2h | Task manager service |
| update_task | TODO | 2h | Task manager service (internal-only) |
| list_tasks | TODO | 2h | Task manager service (internal-only) |

**Deliverable:** All 4 task tools working, tested against task manager

#### A.3: Research Tools (1 week)
**Status:** Stubs, need external service integration

| Tool | Status | Effort | Dependencies |
|------|--------|--------|--------------|
| web_search | TODO | 3h | DuckDuckGo API or SerpAPI |
| web_fetch | TODO | 3h | HTTP client, HTML parser |
| summarize_text | TODO | 2h | Summarization model (local or API) |

**Deliverable:** All 3 research tools working, tested against external APIs

#### A.4: Code Tools (1 week)
**Status:** Stubs, need sandbox integration

| Tool | Status | Effort | Dependencies |
|------|--------|--------|--------------|
| read_file | TODO | 2h | Filesystem API (project-scoped) |
| write_file | TODO | 2h | Filesystem API (project-scoped) |
| execute_command | TODO | 3h | Sandbox (Docker or similar) |
| git_operations | TODO | 3h | Git CLI integration |
| search_codebase | TODO | 2h | Grep/ripgrep integration |

**Deliverable:** All 5 code tools working in sandboxed environment

#### A.5: Governance Tools (1 week)
**Status:** Stubs, need behavior analysis and logging

| Tool | Status | Effort | Dependencies |
|------|--------|--------|--------------|
| analyze_behavior_pattern | TODO | 3h | Pattern matching library |
| check_consistency | TODO | 2h | Logic validation library |
| verify_constraint_compliance | TODO | 2h | Constraint engine |
| resolve_conflict | TODO | 2h | Consensus logic |
| log_governance_event | TODO | 2h | Audit log service |

**Deliverable:** All 5 governance tools working with audit trail

#### A.6: Planner Tools (3 days)
**Status:** Stubs, need estimation and dependency analysis

| Tool | Status | Effort | Dependencies |
|------|--------|--------|--------------|
| estimate_effort | TODO | 2h | Estimation model |
| identify_dependencies | TODO | 2h | Dependency analysis |

**Deliverable:** All 2 planner tools working

#### A.7: Executor Integration (1 week)
**Current:** executor.py calls tools without permission checks

**Tasks:**
- [ ] Update executor.py to call tool.can_execute(agent) before execution
- [ ] Add logging of permission checks
- [ ] Add elevation request queuing for Phase 2
- [ ] Test executor against all tools

**Deliverable:** executor.py fully integrated with capability checks

#### A.8: Testing & Validation (1 week)
**Tasks:**
- [ ] Unit tests for each tool (5 tests per tool × 22 tools = 110 tests)
- [ ] Permission matrix validation (all 8 agent types × 22 tools = 176 permission checks)
- [ ] Integration tests (agent creation → tool request → execution)
- [ ] Error handling tests (permission denied, elevation needed, etc.)

**Deliverable:** 
- All tools tested and working
- Permission matrix validated
- Error handling verified

### Success Criteria
- [ ] All 22 tools implemented
- [ ] All tools have capability tags (base_tags, elevation_tags, forbidden_tags)
- [ ] Executor integrated with can_execute() checks
- [ ] Permission matrix tests pass (176 tests)
- [ ] Integration tests pass
- [ ] No permission violations possible

### Effort Estimate: 3-4 weeks

---

## Phase C: Architecture & Infrastructure (3-4 weeks)

### Objectives
✅ IoC/DI container designed and implemented  
✅ Polaris integration patterns documented  
✅ Agent initialization fully automated  
✅ Tool injection working for all agent types  

### Tasks

#### C.1: IoC/DI Container Design (1 week)
**Purpose:** Agents get right tools injected at initialization

**Design Questions:**
- Where does container live? (New module: DependencyContainer)
- How does agent type map to tool set? (agent_type → agent_role → available_tools)
- How do we handle elevation requests? (Runtime: add to requested_capabilities)
- How do we test DI? (Unit tests for each agent type)

**Tasks:**
- [ ] Design DependencyContainer class
- [ ] Map agent types to required tool sets
- [ ] Handle elevated capabilities at runtime
- [ ] Design error handling (missing tools, permission conflicts)

**Deliverable:**
```python
# Example usage
container = DependencyContainer()
researcher = container.create_agent(
    agent_id="r1",
    agent_type=AgentType.RESEARCHER,
    tools_registry=registry  # From Phase A
)
# researcher.tools now contains only: {web_search, web_fetch, summarize, query_memory, store_memory}
```

#### C.2: Polaris Integration (1 week)
**Current State:** Polaris is thin HTTP wrapper calling agent-task-router

**Tasks:**
- [ ] Design Polaris → agent-task-router message protocol
- [ ] Include agent_type in all tool requests
- [ ] Polaris retrieves available_tools for agent_type
- [ ] Polaris shows tool list in IDE (for code completion)
- [ ] Polaris handles elevation requests (queue for approval)

**Deliverable:**
- Polaris passes agent_type on every tool request
- agent-task-router uses DependencyContainer to create agent with right tools
- Tool list shown in IDE

#### C.3: Tool Injection Pattern (1 week)
**Purpose:** Tools automatically injected into agents at init time

**Questions to Answer:**
- Which tools can each agent type use? (From AGENT_TOOL_MAPPING.md)
- How are elevation requests tracked? (In agent.requested_capabilities)
- How do we prevent tool theft? (Permission check at execution time)
- How do we audit all injections? (Log agent init with tool list)

**Tasks:**
- [ ] Design AgentInstance init to accept tools from DI container
- [ ] Design tool injection verification (are tools correctly filtered?)
- [ ] Design audit logging (what tools were injected for which agent?)
- [ ] Design elevation request handling (how does agent request elevation?)

**Deliverable:**
```python
# Tool injection pattern
@dataclass
class AgentInstance:
    agent_id: str
    agent_type: str
    tools: Dict[str, Tool]  # Injected from DI container
    
    async def execute_tool(self, tool_name: str, payload: dict):
        if tool_name not in self.tools:
            raise ToolNotAvailableError(f"Tool {tool_name} not injected")
        tool = self.tools[tool_name]
        if not tool.can_execute(self):  # Double-check permission
            raise PermissionError(...)
        return await tool.execute(payload, self)
```

#### C.4: Multi-Agent Scenario Design (1 week)
**Purpose:** Design how multiple agents interact with tools

**Scenarios:**
- [ ] Iris delegating to Echo
- [ ] Echo delegating to Researcher
- [ ] Researcher requesting elevation
- [ ] Governance monitoring task execution
- [ ] Consensus blocking dangerous action

**Deliverable:**
- Sequence diagrams for each scenario
- Permission checks at each step
- Audit trail for each interaction

#### C.5: Error Handling & Edge Cases (5 days)
**Tasks:**
- [ ] What if tool not in registry?
- [ ] What if agent type not in type_capabilities?
- [ ] What if elevation request denied?
- [ ] What if tool execution fails?
- [ ] What if permission check times out?

**Deliverable:**
- Error handling guide
- Recovery procedures
- Logging strategy

#### C.6: Documentation (1 week)
**Tasks:**
- [ ] Design document: IoC/DI container
- [ ] Integration guide: Polaris ↔ agent-task-router
- [ ] Tool injection patterns
- [ ] Multi-agent scenarios
- [ ] Error handling guide

**Deliverable:**
- 3-4 architecture documents
- Integration guides
- Troubleshooting guide

### Success Criteria
- [ ] DI container designed and implemented
- [ ] Polaris integration documented
- [ ] Tool injection working for all agent types
- [ ] Multi-agent scenarios validated
- [ ] Error handling comprehensive

### Effort Estimate: 3-4 weeks

---

## Phase B: Approval Workflows (2-3 weeks)

### Objectives
✅ Elevation requests captured and queued  
✅ Human approval workflow implemented  
✅ Audit trail complete for all elevations  
✅ Time-limited capability grants working  

### Tasks

#### B.1: Approval Queue Service (1 week)
**Purpose:** Queue elevation requests for human review

**Data Model:**
```python
@dataclass
class ElevationRequest:
    request_id: str
    agent_id: str
    agent_type: str
    requested_tags: Set[str]
    reason: str
    timestamp: datetime
    status: str  # "pending", "approved", "denied", "expired"
    approved_by: Optional[str] = None
    expiration_time: Optional[datetime] = None
```

**Tasks:**
- [ ] Create ElevationRequest dataclass
- [ ] Create ApprovalQueue service
- [ ] Store requests in persistent store (DB or file)
- [ ] Query pending requests
- [ ] Approve/deny requests
- [ ] Track approval history

**Deliverable:**
```python
approval_queue = ApprovalQueue()

# Agent requests elevation
request = approval_queue.submit(
    agent_id="r1",
    agent_type="researcher",
    requested_tags={POLYLINGUSTICS_LISTEN, POLYLINGUSTICS_SPEECH},
    reason="User switched to voice interface"
)

# Human approves
approval_queue.approve(
    request_id=request.request_id,
    approved_by="human-user",
    duration_minutes=60  # 1 hour grant
)

# Registry checks queue
if approval_queue.is_approved(request_id):
    registry.request_elevation(agent, requested_tags)
```

#### B.2: Audit Logging (1 week)
**Purpose:** Complete audit trail of all elevations

**What to Log:**
- Elevation request submitted (agent, tags, reason, timestamp)
- Elevation approved (who, when, duration)
- Elevation granted to agent (timestamp)
- Elevation used (tool executed with elevated capability, timestamp)
- Elevation expired or revoked (timestamp, reason)

**Tasks:**
- [ ] Create AuditLog service
- [ ] Log all elevation requests
- [ ] Log all approvals/denials
- [ ] Log all usage of elevated capabilities
- [ ] Log all expirations/revocations

**Deliverable:**
```
2025-12-21 10:45:23 [ELEVATION_REQUESTED]
  request_id: elev-001
  agent_id: researcher-001
  agent_type: researcher
  requested_tags: [POLYLINGUSTICS_LISTEN, POLYLINGUSTICS_SPEECH]
  reason: User switched to voice interface

2025-12-21 10:46:15 [ELEVATION_APPROVED]
  request_id: elev-001
  approved_by: human-user
  duration_minutes: 60
  expiration: 2025-12-21 11:46:15

2025-12-21 10:46:30 [ELEVATION_GRANTED]
  agent_id: researcher-001
  tags: [POLYLINGUSTICS_LISTEN, POLYLINGUSTICS_SPEECH]

2025-12-21 10:47:05 [TOOL_EXECUTED_WITH_ELEVATION]
  agent_id: researcher-001
  tool_name: transcribe_speech_with_nuance
  elevated_tags: [POLYLINGUSTICS_LISTEN]
  result: success

2025-12-21 11:46:15 [ELEVATION_EXPIRED]
  agent_id: researcher-001
  tags: [POLYLINGUSTICS_LISTEN, POLYLINGUSTICS_SPEECH]
  reason: 60-minute grant expired


<!-- BLOCK_SEPARATOR -->

# B.2: Audit Logging (1 week)

> **TAGS**: technical_architecture/implementation (1.00), security/implementation (0.80), operations/implementation (0.20)

> **TYPE**: detail

```

#### B.3: Time-Limited Grants (5 days)
**Purpose:** Capabilities expire after set time

**Implementation:**
- [ ] Store approval timestamp and duration
- [ ] Check expiration on tool.can_execute()
- [ ] Auto-revoke expired capabilities
- [ ] Option to renew before expiration

**Deliverable:**
```python
# Check if elevated capability still valid
def is_capability_valid(agent: AgentInstance, capability: str) -> bool:
    if capability not in agent.requested_capabilities:
        return False
    
    # Check if grant expired
    grant = approval_queue.get_grant(agent.agent_id, capability)
    if grant and grant.expiration < now():
        agent.requested_capabilities.remove(capability)  # Auto-revoke
        audit_log.log("ELEVATION_EXPIRED", agent.agent_id, capability)
        return False
    
    return True
```

#### B.4: Revocation Capability (5 days)
**Purpose:** Human can revoke elevation immediately

**Tasks:**
- [ ] Admin interface to revoke capability
- [ ] Immediate effect (agent can't execute elevated tools)
- [ ] Audit log revocation

**Deliverable:**
```python
approval_queue.revoke(
    agent_id="r1",
    capability=POLYLINGUSTICS_SPEECH,
    reason="Agent misbehaved - generating offensive audio"
)
# Researcher can no longer execute synthesize_speech_with_emotion
```

#### B.5: Admin UI (1 week)
**Purpose:** Human interface to manage elevations

**Features:**
- [ ] List pending elevation requests
- [ ] Show agent type, requested tags, reason
- [ ] Approve/deny buttons
- [ ] Set duration (15 min, 1 hour, 1 day, permanent)
- [ ] View approved elevations
- [ ] View elevation usage (audit log)
- [ ] Revoke capability

**Deliverable:**
- Web UI or CLI tool for elevation management
- Shows approval queue and audit log

#### B.6: Cost Tracking (5 days)
**Purpose:** Track how often agents request elevation

**Metrics:**
- How many elevation requests per agent type?
- How many approved vs denied?
- Average approval time?
- Most frequently requested capabilities?

**Deliverable:**
```python
metrics = approval_queue.get_metrics()
# {
#   "researcher": {"requests": 23, "approved": 20, "denied": 3},
#   "coder": {"requests": 5, "approved": 4, "denied": 1},
#   "most_requested_capability": "WEB_ACCESS",
#   "average_approval_time": 45  # seconds
# }
```

#### B.7: Testing (1 week)
**Tasks:**
- [ ] Unit tests for approval queue
- [ ] Integration tests with registry
- [ ] Time-expiration tests
- [ ] Revocation tests
- [ ] Audit log verification tests

**Deliverable:**
- All approval workflow tests passing
- Edge cases covered

### Success Criteria
- [ ] Elevation requests queued properly
- [ ] Human can approve/deny
- [ ] Audit trail complete
- [ ] Time-limited grants working
- [ ] Revocation works immediately
- [ ] Cost tracking available

### Effort Estimate: 2-3 weeks

---

## Implementation Sequence: A → C → B

### Why This Order?

**Phase A (Tools) FIRST** because:
- ✅ Gives us tangible working code quickly
- ✅ Validates Phase 1 architecture works in practice
- ✅ Unblocks testing and validation
- ✅ Can run in parallel with Phase C

**Phase C (Architecture) SECOND** because:
- ✅ Requires understanding of actual tools (A)
- ✅ Builds infrastructure for Phase B
- ✅ Enables proper DI pattern implementation
- ✅ Integrates Polaris correctly

**Phase B (Approval) THIRD** because:
- ✅ Requires all tools to exist (A)
- ✅ Requires proper DI infrastructure (C)
- ✅ Builds on top of completed foundation
- ✅ Can be deployed independently

### Timeline

```
Week 1-4:  Phase A (Tools)                      ████████████████
           Phase C (Architecture)                ████████████████  (parallel)
Week 5-8:  Phase C continued                    ████████████████
           Phase B (Approval)                    ████████████████  (parallel)
Week 9-12: Phase B continued                    ████████████████
           Integration & Testing                ████████████████
```

**Total: 9-12 weeks optimal with parallel execution**

---

## Dependencies & Blocking

### Phase A Blocking
- None - can start immediately
- Depends on external services (substrate-memory, task-manager, APIs)

### Phase C Blocking
- Blocked by: Phase A completion (need to know tool names, signatures)
- Unblocks: Phase B (infrastructure ready)

### Phase B Blocking
- Blocked by: Phase A (need tools) AND Phase C (need DI/integration)
- Can start end-of-Phase-A while C continues in parallel

---

## Parallel Execution Strategy

### Can Run in Parallel
- A and C can run simultaneously (once A has designed tool stubs)
- B can start after A is 50% complete and C is designed

### Must Run Sequentially
- None - all can be parallelized with proper coordination

### Resource Allocation
**Option 1: Fastest (12 weeks with 3 developers)**
- Dev 1: Phase A (tools) full-time
- Dev 2: Phase C (architecture) full-time
- Dev 3: Phase C continuation + Phase B
- Start Phase B: Week 5

**Option 2: Focused (9 weeks with 2 developers)**
- Dev 1: Phase A + Phase B testing
- Dev 2: Phase C full-time + Phase B implementation
- Requires good coordination

---

## Voice/Language Elevation Example: Where It Lives

### Primary Documentation
**File:** [ELEVATION_EXAMPLE_VOICE_TRANSITION.md](./ELEVATION_EXAMPLE_VOICE_TRANSITION.md)
- Full scenario (text → voice transition)
- New capability tags: POLYLINGUSTICS_LISTEN, POLYLINGUSTICS_SPEECH
- Tools: transcribe_speech_with_nuance, synthesize_speech_with_emotion
- UI mockup: Agent requests elevation, human approves in 30 seconds
- Approval timeline: Request submitted, approved, granted, expires after 1 hour

### Phase B Integration Points
- **B.1:** ElevationRequest includes this scenario
- **B.2:** Audit log traces voice transition from request through expiration
- **B.5:** Admin UI shows this as example use case

### References in Other Docs
- Add to [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md) under tools section
- Add to [IMPLEMENTATION_GUIDE.md](./IMPLEMENTATION_GUIDE.md) as Phase B example
- Link from Phase B planning in this document

### If It Survives Design
- Move to: [APPROVED_ELEVATION_SCENARIOS.md](./APPROVED_ELEVATION_SCENARIOS.md)
- Include: Other scenarios (debugging mode, batch processing, etc.)
- Use for: Regression testing, product documentation

---

## Checkpoints & Reviews

### After Phase A (Week 4)
- [ ] All tools implemented and tested
- [ ] Permission matrix validated
- [ ] Phase A documentation complete
- **Decision:** Proceed to Phase C + B? Or pivot?

### After Phase C (Week 8)
- [ ] DI container working
- [ ] Polaris integration designed
- [ ] Tool injection validated
- **Decision:** Ready for Phase B? Any rework needed?

### After Phase B (Week 12)
- [ ] Elevation workflows complete
- [ ] Audit log tested
- [ ] Admin UI functional
- **Decision:** Ready for production? Or Phase 3?

---

## Phase 3 (Future): Policy Engine

After A, C, B are complete, Phase 3 becomes possible:
- Complex tag combinations (AND, OR, NOT)
- Contextual permissions (time-of-day, rate limits)
- Rate limiting by capability tag
- Delegation chains (Echo delegates to Iris)

**No work needed now** - just call out as future capability.

---

## Success Criteria: All Three Phases

### Phase A Success
- [ ] All 22 tools implemented with tags
- [ ] Executor integrated with can_execute()
- [ ] Permission matrix validated
- [ ] Tools tested against real services

### Phase C Success
- [ ] DI container implemented
- [ ] Polaris integration working
- [ ] Tool injection automated
- [ ] Multi-agent scenarios validated

### Phase B Success
- [ ] Elevation requests queued
- [ ] Human approval working
- [ ] Audit trail complete
- [ ] Time-limited grants expiring correctly

### Overall Vision Success
- [ ] All 8 agent types working with appropriate tools
- [ ] Elevation workflows transparent to users
- [ ] Complete audit trail for compliance
- [ ] Ready for scale to 100+ agents

---

## Notes for Future Reference

**If you need to find this plan later:**
- Location: `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/ToolShed/IMPLEMENTATION_PLAN.md`
- Search terms: "Phase A B C", "sequential execution", "voice transition"
- Cross-reference: INDEX.md has navigation guide

**Voice/Linguistics Example:**
- Location: [ELEVATION_EXAMPLE_VOICE_TRANSITION.md](./ELEVATION_EXAMPLE_VOICE_TRANSITION.md)
- Integration: Part of Phase B.1 approval queue tasks
- Future: Move to APPROVED_ELEVATION_SCENARIOS.md if it survives design

**Related Documents:**
- [README.md](./README.md) - Quick start
- [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md) - Tool definitions
- [PERMISSION_ARCHITECTURE.md](./PERMISSION_ARCHITECTURE.md) - Permission model

---

**Ready to execute. Choose starting date and team.** 🚀

