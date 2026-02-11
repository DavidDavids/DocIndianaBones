<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/CLARIFICATIONS_LOG.md
PROCESSED: 2026-01-17T04:30:17.094985
NOTE: Original source file may no longer exist at this location.
-->

# Clarifications Log

> **TAGS**: memory/implementation (1.00), state_management/temporal (0.80), logic_flows/integration (0.20)

> **TYPE**: detail

# Clarifications Log

**Purpose**: Track all clarifications, insights, and corrections as they emerge during implementation

**How to Use**:
- When user provides clarification → Log it immediately with date and context
- When developer discovers new gap → Log it with impact assessment
- When design assumption proves wrong → Log it with correction
- These become permanent record of how understanding evolved

**Benefits**:
- Prevents context-crashing (agents can see what's been clarified)
- Tracks decision evolution (why did we change our mind?)
- Enables future onboarding (new team members see full decision history)
- Reduces repeated questions (if it's here, it was already clarified)

---

## Pending Clarifications (Waiting for User Input)

### C1: Temporal Reasoning Integration

**Date Raised**: December 23, 2025
**Status**: WAITING FOR USER CLARIFICATION

**Question**:
The temporal/ system has 7 modules including `context_injection.py`.

Does this provide the "knowledge injection" capability we're planning to build in Phase 3?
- If YES: Integrate temporal system with task execution, don't rebuild
- If NO: Build separate knowledge injection engine, integrate temporal for staleness checking
- If HYBRID: Some injection in temporal, some in new engine

**Current Understanding**:
- Temporal reasoning handles knowledge staleness/decay
- Knowledge injection should handle initial context loading
- May be complementary (temporal filters what's injected, injection determines what to consider)

**What Needs Clarification**:
- Is `context_injection.py` in temporal already implemented?
- Does it integrate with task system or standalone?
- Should we build knowledge injection as separate system or extend temporal?

**Impact If Wrong**:
- MEDIUM: Could build duplicate functionality or architectural complexity
- Timeline: Clarification needed before Phase 3 implementation starts

**Related Issues**:
- Temporal reasoning has production code (7 modules + tests)
- Admin terminal tracks temporal metrics
- Unclear how these connect to main task system

---

### C2: Agent Queue Switching Behavior

**Date Raised**: December 23, 2025
**Status**: WAITING FOR USER CLARIFICATION

**Question**:
From user feedback: "agent queue switching behavior (team queue → personal queue → back to team queue) may be designed but might not be fully coded"

Design Intent:
- Agent A pinned to Team Queue (shared work)
- Agent receives Personal Queue task (high priority)
- Agent completes Personal Queue task
- Agent returns to Team Queue

**What's Unclear**:
- Is this fully implemented or partially designed?
- If designed but not coded, what's the priority to implement?
- Are there race conditions when multiple agents compete for team queue work?

**Current Code Status**:
- task_queue.py has logic for per-agent + team queues
- Not clear if switching behavior is complete

**Impact If Wrong**:
- MEDIUM: Affects task routing efficiency and fairness
- May cause some agents to hog personal queue and never return to team work
- Timeline: Should clarify before scaling to multiple agents

---

### C3: Knowledge Injection Architecture Decision

**Date Raised**: December 23, 2025
**Status**: WAITING FOR USER DECISION

**Question**:
For knowledge injection engine (Part 4, Phase 3), choose approach:

**Option A: Deterministic (Metadata-Driven)**
- Tag all knowledge chunks with semantic metadata (category, topics, dependencies, priority)
- When task created, look up matching chunks by metadata
- Deterministic, predictable, no LLM inference cost
- **Pro**: Fast, reliable, can explain why context was injected
- **Con**: Requires tagging all existing knowledge; maintenance burden for new knowledge

**Option B: LLM-Driven Selection**
- Pass task description to LLM: "What context does an agent need for this task?"
- LLM selects relevant context from knowledge base
- Flexible, handles novel combinations, adaptive
- **Pro**: Requires less upfront metadata tagging; handles edge cases
- **Con**: Adds latency (extra LLM call), opaque (why was this selected?), can hallucinate

**Option C: Hybrid**
- Metadata drives critical context (policies, security rules, hard constraints)
- LLM selection for nice-to-have context (related prior decisions, examples)
- Balance reliability with flexibility
- **Pro**: Best of both worlds
- **Con**: Most complex to maintain

**Current Design Guidance** (Part 4): Suggests deterministic + dependency graph

**What Needs Decision**:
- Which approach for Substrate?
- Can we start with Option A and upgrade to C later?
- If LLM-driven, which model? (Claude, Llama, specialized?)

**Impact If Wrong**:
- HIGH: Drives Phase 3 implementation for weeks
- Option A: 1 week metadata framework, 1 week injection engine
- Option B: 3-4 days LLM interface, but ongoing tuning
- Option C: 2 weeks initially, ongoing refinement

---

### C4: Archive Tier Deployment Priority

**Date Raised**: December 23, 2025
**Status**: WAITING FOR USER DECISION

**Question**:
Archive tier (S3 integration for data >30 days) is designed but not coded.

**Is this needed for MVP (EVE Auxilium launch in 8 weeks)?**

**Option A: Build Now**
- S3 integration + automatic tiering
- Compliance-ready from day 1
- **Pro**: Covers all bases; no retrofit needed
- **Con**: 2-3 weeks effort; not core to MVP functionality

**Option B: Manual Process Post-Launch**
- Month 1-4: Keep everything in SQLite persistent tier
- Month 5+: When SQLite starts to bloat, manual export to S3
- Archive tier tiering automated later
- **Pro**: Frees 2-3 weeks for knowledge injection + policy enforcement (critical gaps)
- **Con**: Technical debt; data management is manual; must retrofit later

**Option C: Hybrid (Archive API, Manual Export)**
- Build Archive API (storage abstraction) but not automation
- Can manually export to S3 when needed
- Automation tier added in Phase 5
- **Pro**: Flexibility; less code; can decide later
- **Con**: Still requires manual operations

**Current Guidance**: Option B (defer, manual works)

**What Needs Decision**:
- EVE Auxilium MVP data volume expectations?
- Compliance requirements from day 1?
- How many weeks can we afford on archive tier?

**Impact If Wrong**:
- MEDIUM: Affects storage ops, not core functionality
- Timeline: 2-3 weeks if needed now; 1 week deferred

---

## Clarifications Received (Documented Answers)

### R1: System Purpose and Task Design

**Date Received**: December 23, 2025
**From**: User (system architect)
**Status**: INCORPORATED INTO ARCHITECTURE_DEFINITIVE.md

**Clarification**:
"The tasking system is very rich that was designed by you... designed for autonomous agents... The task system is richer and more sophisticated than initially described. Designed specifically for autonomous superintelligent agents (not simple job dispatch). Tasks are THE CONTROL INTERFACE for superintelligent systems."

**What We Learned**:
- Tasks are not just "units of work" but control interface for directing superintelligent agent behavior
- Queue switching behavior (team → personal → team) reflects sophisticated work allocation understanding
- Agents don't just execute; they make decisions about what to do and when to pause
- Vision reflects "world-class AI first superintelligent designs"

**How We Updated Documentation**:
- Part 2: Clarified agent orchestrator and task system are fundamentally different from traditional job queues
- Part 1: Emphasized task system is for autonomous agents, not task dispatch
- Part 4: Implementation guidance assumes agents are reasoned actors, not executors

**Related Code**:
- task_queue.py demonstrates sophistication beyond simple FIFO queue
- agent_orchestrator.py shows 8 specialized agent types (not generic executors)

---

### R2: Documentation Priority

**Date Received**: December 23, 2025
**From**: User (system architect)
**Status**: ADDRESSED IN WORKING_GUIDE.md

**Clarification**:
"honestly if that is supposed to be system documentation it's worse than human documentors. its clearly a summary block... not real useful... the chunk... we have no categorized it... its junk"

Summary documentation doesn't provide actual technical knowledge. Need actual technical details, not corporate-speak summaries.

**What We Learned**:
- Documentation must be actionable for developers (not marketing copy)
- Must show actual technical state, not aspirational goals
- Must support agent reasoning (include all details, not just high-level overview)
- Vague "70% complete" is meaningless without detailed breakdown

**How We Updated Documentation**:
- Created Part 2 with component-by-component status (not summary)
- Included specific file names and line counts
- Listed actual risks and missing pieces
- Provided implementation step-by-step details in Part 4

**No Code Changes**: This was about documentation approach, not system architecture

---

### R3: Non-Destructive Code Recovery

**Date Received**: December 23, 2025
**From**: User (system architect)
**Status**: REFLECTED IN PRACTICES, NOT IN DEFINITIVE ARCHITECTURE

**Clarification**:
"hold on... the last thing I need right now I might stroke out is to lose more code that is complete"

Code recovery must be non-destructive. Don't overwrite, don't delete without approval. Use versioning (xyz.py-1, xyz.py-2) for comparison.

**What We Learned**:
- Previous instances deleted files without understanding impact
- User has lost code before and wants defensive approach
- Can reconstruct from git history but need clear methodology
- Must preserve multiple versions for comparison

**How We Updated Practices**:
- Created CODE_RECOVERY_PLAN.md with non-destructive approach
- All future code work commits to git before touching filesystem
- Use versioning for reconstructed files

**Related Documents**:
- CODE_RECOVERY_PLAN.md (separate, for code recovery process)
- ARCHITECTURE_DEFINITIVE.md Part 2 lists all known missing pieces

---

## Emergent Insights (Not User Clarifications, But Documented Learning)

### I1: Knowledge Injection Is Broader Than Assumed

**Date Identified**: December 23, 2025
**Context**: Reading Part 4, realized knowledge injection has multiple components

**Insight**:
Knowledge injection needs not just semantic matching but:
1. Semantic metadata (what makes this relevant?) → framework needed
2. Dependency graph (what else is prerequisite?) → framework needed
3. Injection engine (how to load context?) → engine needed
4. Token budgeting (what fits in context window?) → budgeting needed
5. Staleness checking (is this knowledge current?) → temporal integration needed
6. Priority sorting (which chunks first?) → ranking needed

**Original Assumption**: Could be implemented in 2 weeks.
**Refined Understanding**: 4-6 weeks minimum (with team support on metadata tagging).

**Updated Documentation**: Part 4 Step 1 now breaks down metadata framework in detail.

---

### I2: Policy Enforcement Requires Three Layers

**Date Identified**: December 23, 2025
**Context**: Reading governance_approval_workflow.py

**Insight**:
Policy enforcement isn't just "check policy before execution". Requires:
1. **Policy Evaluation** (at task creation time): Which policies apply?
2. **Conflict Resolution** (if multiple policies apply): Do they conflict? How to resolve?
3. **Constraint Reinjection** (during execution): Agent must know active constraints mid-execution
4. **Compliance Monitoring** (post-execution): Did agent follow constraints?

**Original Assumption**: One policy evaluator would suffice.
**Refined Understanding**: Architecture needs integration at three points (task creation, agent execution, results validation).

**Updated Documentation**: Part 4 Phase 4 now addresses all three layers.

---

### I3: Temporal and Knowledge Injection May Converge

**Date Identified**: December 23, 2025
**Context**: Reviewing temporal/ modules and knowledge injection design

**Insight**:
Temporal reasoning and knowledge injection could be same system:
- Knowledge injection determines WHAT to inject
- Temporal reasoning determines WHETHER to inject (staleness filtering)
- Together: inject only current, relevant context

Alternative view: Two systems
- Knowledge injection: semantic selection
- Temporal: staleness filtering applied after selection

**Clarification Needed**: Is this correct? (Added to C1)

**Implication**: Phase 3 and Phase 5 might merge if temporal provides injection.

---

## Decision Log (Decisions Made Pending Implementation)

### D1: Definitive Document as Source of Truth

**Date Decided**: December 23, 2025
**Decision**: ARCHITECTURE_DEFINITIVE.md becomes single source of truth for system state.

**Rationale**:
- Fragmented documentation caused context-crashing and confusion
- Consolidation needed before implementation could proceed
- Document must accommodate evolution (clarifications, new insights)

**Implementation**:
- All future work references ARCHITECTURE_DEFINITIVE.md
- Updates go into this document, not separate docs
- Clarifications logged here (this file)
- Agents consume Part 6 (distilled version)

**Owner**: Human architect (approves updates)
**Reviewers**: Developers, agents, future architects

---

### D2: Knowledge Injection in Phase 3

**Date Decided**: December 23, 2025
**Decision**: Knowledge injection is CRITICAL PATH item for Phase 3.

**Rationale**:
- Without it, agents work blind (no constraints in context)
- Violates "Push-Based Context" paradigm
- Blocks full autonomy until implemented

**Timeline**: 4-6 weeks
**Owner**: TBD (needs volunteer)
**Blockers**: Clarity on temporal integration (C1)

---

### D3: Policy Enforcement in Phase 4

**Date Decided**: December 23, 2025
**Decision**: Policy enforcement is CRITICAL PATH item for Phase 4.

**Rationale**:
- Required for governance-first design
- Regulatory requirement (audit trail + enforcement)
- Violates "Governance as Structure" if not enforced

**Timeline**: 3-4 weeks
**Owner**: TBD
**Blockers**: None, but depends on Knowledge Injection (Phase 3)

---

## How to Use This Log

### For Developers
- Before starting a feature, check "Pending Clarifications" (C1-C4)
- If your feature depends on clarification, either wait or assume and document
- After getting clarification, request it be added to "Clarifications Received"

### For Agents
- Read "Clarifications Received" to understand how understanding evolved
- Check "Pending Clarifications" to see what's still unclear
- If you need to make an assumption, document it and flag for human review

### For Architects
- "Emergent Insights" show where design assumptions proved incomplete
- "Decision Log" shows critical path items and ownership
- "Clarifications Log" is historical record for future decision-making



<!-- BLOCK_SEPARATOR -->

# When Adding New Entries

> **TAGS**: technical_architecture/implementation (1.00), memory/architecture (0.80), state_management/implementation (0.20)

> **TYPE**: detail

### When Adding New Entries
1. Use appropriate section (Pending / Received / Insights / Decisions)
2. Include date and status
3. Reference ARCHITECTURE_DEFINITIVE.md where applicable
4. Include impact assessment
5. Commit to git (don't lose clarifications)

---

**Document Owner**: Human architect
**Last Updated**: December 23, 2025
**Format**: Append-only (never delete, only mark as resolved/implemented)

