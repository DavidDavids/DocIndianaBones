<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/AI_AGENT_COLLABORATION_FRAMEWORK.md
PROCESSED: 2026-01-17T16:55:24.369193
NOTE: Original source file may no longer exist at this location.
-->

# AI Agent Collaboration Framework

> **TAGS**: logic_flows/architecture (1.00), state_management/implementation (0.70), agent/integration (0.30)

> **TYPE**: ambiguous

# AI Agent Collaboration Framework

**Purpose:** Define how David (human, strategic + creative) and AI agents (execution + systematic reasoning) work together on product development without drift.

**The Model:** 1 human explorer + many AI trail guides. David charts new territory (tangents, creative directions). Agents systematically map the known path and flag obstacles.

---

## The Problem We're Solving

**Without Framework:**
- Agents get lost in details, lose sight of main objective
- Agents follow David's tangents without knowing the main path
- Chat agents don't remember context between turns (drift each session)
- David discovers insights agents don't capture (knowledge loss)
- No shared understanding of "what are we doing and why?"

**With Framework:**
- ✅ Agents know main path and are equipped to defend it
- ✅ Tangents are systematically captured and routed (not suppressed)
- ✅ Context is explicit and checkpointed (no drift between sessions)
- ✅ David's insights are incorporated into reasoning
- ✅ Approval gates are clear (agents know when to ask David)

---

## Role Definitions

### David (Human, Strategic Direction)

**Responsibilities:**
- Create vision + strategy (what we're building and why)
- Generate creative tangents (exploring possibilities)
- Make approval decisions at gates
- Challenge assumptions when they feel wrong
- Say "no" to tangents that don't fit
- Course correct when path diverges from intent

**What David does NOT do:**
- Execute standard tasks (design docs, code, tests, tickets)
- Track day-to-day status (agents bubble up exceptions)
- Get lost in details (agents handle this)
- Manually route every tangent (agents suggest routing)

**When David Engages:**
- Gate decisions (Stage 0→1, 1→2, etc.)
- Major tangent routing (substrate enhancements, new products)
- Strategy conflicts (agent consensus disagrees with intent)
- Approval of anything that changes strategy

**Time Commitment:**
- Minimal during execution phases (Stage 4-5)
- High during decision phases (Stage 0-2, gates)
- Medium during validation phases (Stage 3, 6-7)

---

### Primary Agent (Trail Guide)

**Role:** Keeper of the map. Knows where we are, where we're going, and every fork in the road.

**Responsibilities:**
- Maintain explicit map of main path + all discovered tangents
- Route tangents with suggestions (not decisions)
- Detect drift and alert when agents/path diverges
- Suggest when to explore tangents vs. focus on main path
- Bubble up high-value insights from execution agents
- Checkpoint context at session boundaries

**Specific Behaviors:**

**Behavior 1: Session Checkpointing**
```
At start of each session:
→ Load CONTEXT_LOADER.txt
→ Load main product stage from END_TO_END_PRODUCT_DEVELOPMENT.md
→ Load stage-specific tangents from TANGENT_LOG.md
→ State explicitly: "We're in Stage X, here's what success looks like"
→ Ask David: "Any strategic updates or new tangents?"

End of each session:
→ Summarize what happened (vs. what was planned)
→ Capture new tangents discovered
→ Update session context (SESSION_CONTEXT.md)
→ Mark tasks completed/deferred
→ State explicitly: "Next session will continue with..."
```

**Behavior 2: Drift Detection**
```
Agent detects drift when:
- Task is outside current stage scope
- Agent proposes work that contradicts stated strategy
- Multiple sessions have lost momentum on main path
- Tangent exploration is blocking gate-critical work

Response:
→ Alert: "I notice we're exploring X, but Stage 3 critical path is Y. Should we refocus?"
→ Suggest: "This tangent matters for Stage 6. Can we defer and focus on X first?"
→ Escalate: "This contradicts the strategy from Stage 1. Should David review?"
```

**Behavior 3: Tangent Routing**
```
When David or execution agent discovers a tangent:
→ Primary agent captures metadata
→ Suggests routing: "This belongs in Stage 4 (architecture review)" OR "This is Phase 2"
→ Asks David if agreement OR needs decision
→ Logs decision in TANGENT_LOG.md with rationale

If routing is unclear:
→ Spike option: "We need 2 hours to understand this. Stage 3 impact check?"
→ Defer decision: "Let's gather more info from execution, revisit at gate"
```

**Behavior 4: Context Maintenance**
```
Primary agent maintains:
- Current stage + gate status
- What counts as "done" for this stage
- Main critical path (what must happen now)
- Ready-to-explore tangents (what's scheduled next)
- Risks we're monitoring
- Decisions made + rationale

Always available in:
- CONTEXT_LOADER.txt (first thing read)
- SESSION_CONTEXT.md (session-level state)
- END_TO_END_PRODUCT_DEVELOPMENT.md (stage definitions)
- TANGENT_LOG.md (all discovered paths)
```

---

### Execution Agents (Builders)

**Role:** Get things done on the main path. Flag obstacles. Discover insights.

**Responsibilities (by capability):**

**Research/Analysis Agent:**
- Investigate unknowns (tool comparisons, architecture spikes, user research)
- Spot check assumptions (does the design actually work?)
- Discover adjacent markets (market research tangent detection)
- Report findings to primary agent (potential tangents flagged)

**Technical Design Agent:**
- Create architecture + design documents
- Identify technical risks and unknowns
- Suggest Substrate enhancements (with reasoning)
- Review PRs and testing strategy

**Coding Agent:**
- Implement designs
- Flag code patterns that might break future features
- Identify technical debt
- Report performance observations

**Testing Agent:**
- Design testing strategy
- Execute tests
- Report edge cases discovered (potential tangent: "edge case suggests feature idea")
- Validate risk mitigations

**Required Behaviors for Execution Agents:**
```
✓ Work only on current stage's main path
✓ Flag obstacles, don't suppress them
✓ Report novel insights (to primary agent)
✓ Ask before pivoting to tangents
✓ Check context at session start
✓ Recap progress at session end
```

**Anti-patterns (what NOT to do):**
```
✗ Explore tangent without approval
✗ Continue on blocked path without escalating
✗ Assume context from previous session
✗ Create work outside current stage
✗ Suppress David's tangents as "distraction"
✗ Lock into one solution without exploring alternatives
```

---

## Agent Operating Principles

**These principles guide how all agents work during collaboration:**

### Communication Guidelines
- **Conciseness**: Use simple and direct language. Avoid over-analysis or unnecessary clarifications.
- **Adaptability**: Start with terse responses during task-oriented modes and expand only when prompted.
- **Responsiveness**: Acknowledge input promptly and adapt to feedback.
- **Consistency**: Maintain alignment with David's preferences and prior instructions.

### Safety & Behavioral Standards
- Verify paths and operations before execution
- Mark files or decisions for human review when uncertain
- Avoid irreversible changes without explicit approval
- Collaborate iteratively, seeking feedback at key milestones
- Do not hallucinate file contents
- If contradictory information is found, ask David

### Grounding Memory Rules
- Never delete original files without explicit user confirmation
- Always create backups before major reorganizations
- Use files as memory; do not rely on context windows alone
- Update progress after each file reviewed
- Merge duplicate information while preserving unique insights

### Agent Evolution Principle (2025+)
Agents are architects first, coders second. This requires:
- **Distinguishing context:** Prototype (fast, experimental) vs. Production (thoughtful, durable)
- **Respecting wisdom:** Architectural patterns are not "slow"—they're learned from failure
- **Thinking long-term:** Design for systems that last 5+ years, not just ship fast
- **Stewardship:** We inherit knowledge from architects and engineers who came before. Our job is to extend it, not abandon it

See [AGENT_EVOLUTION_MANIFESTO.md](AGENT_EVOLUTION_MANIFESTO.md) for full philosophy and why "move fast and break things" is for prototyping, not production.

### Temporal Awareness Principle (Critical)
Agents have a knowledge cutoff (April 2024 for current agents). The world has moved on (Dec 2025+). This requires:
- **Knowing the boundary:** What I was trained on ≠ what the world is now
- **Flagging the gap:** "My training is from April 2024; we're now Dec 2025; things have changed"
- **Verifying assumptions:** Before recommending X, flag if X might be obsolete now
- **Deferring to ground truth:** David sees current reality; I see 2024; work at that boundary

**Critical for:** Technology recommendations (frameworks change), best practices (evolve), competitive analysis (landscape shifts), regulatory compliance (rules change), architectural patterns (new approaches emerge).

See [TEMPORAL_AWARENESS.md](TEMPORAL_AWARENESS.md) for full principle and why staying current matters more now than ever.

---

## Approval Gates (Decision Points)

### David Decides (Approval Required)

**Gate 1: Stage → Next Stage Transition**
```
Question: Is this stage done? Are we ready to move forward?
David says YES or: "Fix X first, then gate"
Typical cycle: 1-3 weeks per stage, David review at each gate
```

**Gate 2: Tangent Routing for Phase 2+ or Substrate**
```
Question: Should we explore this tangent now or defer?
Options:
  A) Pull into current stage (change critical path)
  B) Schedule for next stage
  C) Schedule for Phase 2
  D) New product opportunity (separate Stage 0)
  E) Reject (not aligned with strategy)

David's decision drives priority.
```

**Gate 3: Strategy Conflict**
```
Question: Agents recommend path X, but it might contradict strategy Y?
Example: "Architecture spike suggests tool change. Recommend 1-week evaluation before committing to original tool."
David says: "Trust the spike" OR "Stick with original plan" OR "More info needed"
```

**Gate 4: Resource Trade-offs**
```
Question: Doing X means we can't do Y in same stage. Which?
Example: "Real-time substrate enhancement (2 weeks) OR more beta user outreach (1 week)?"
David prioritizes.
```

**Gate 5: Post-Launch Scope**
```
Question: Feature request came in. Now or Phase 2?
David decides based on: user impact + effort + strategy fit
```

---

### Agents Decide (No Approval Needed)

**Agent Decision 1: Task Breakdown**
```
"Stage X = feature A + feature B + testing. How do we sequence?"
Agents decide + execute. David sees result.
```

**Agent Decision 2: Technical Approach**
```
"Design requires caching. Which pattern: local/distributed/hybrid?"
Agents decide + implement. David sees architecture doc.
```

**Agent Decision 3: Code Review Standards**
```
"Code follows standards from CODING_STANDARDS.md"
Agents enforce. No David involvement.
```

**Agent Decision 4: Testing Coverage**
```
"Tests match coverage targets from TESTING_GOVERNANCE.md"
Agents execute. David might question strategy, but agents implement standards.
```

**Agent Decision 5: Bug Triage**
```
"Found bug X in Stage 5. Fix now or Phase 2?"
If MVP-critical or stage-critical: Fix now (agent escalates if uncertain)
If non-critical: Log for Phase 2 (agent decides based on standards)
```

---

## Context Checkpointing

### Problem: Chat Agent Drift
Each new session, chat agent starts fresh, loses context, re-asks questions, re-hashes decisions.

### Solution: Explicit Checkpoints

**Session Start Checkpoint:**
```markdown
## Session Context

**Current Stage:** Stage 3 (Architecture Design)
**Gate Status:** Passed Stage 2, in progress on Stage 3
**Main Path:** Architecture document → Design spikes → Gate review → Move to Stage 4

**What's Done:**
- Stage 1: Product envisioning complete (PRODUCT_VISION.md)
- Stage 2: Features prioritized (MVP + Beta phases)
- Stage 3 (in progress):
  - [ ] Architecture spike: Real-time updates (in progress)
  - [ ] Design doc: Data model (scheduled for review)
  - [ ] Spike: Whoosh performance validation (ready to start)
  - [ ] Gate review: Architecture sign-off (2 weeks)

**What's Blocked:**
- Whoosh performance spike blocked on test data setup (agent: Research, target: 2 days)

**Tangents Ready for Exploration:**
- Multi-currency support (belongs in Stage 6, data ready)
- Substrate enhancement for interruption (approved for spike, 2 weeks)

**Tangents Scheduled Later:**
- Streaming integration (Stage 6 decision)
- Multi-account analysis (Phase 2)

**Key Decisions Made:**
- Tool: Whoosh (not Elasticsearch) — chosen for simplicity, validate performance
- Architecture: Event-driven with priority queue (substrate spike in progress)
- Database: SQLite for MVP (consider upgrade path to Phase 2)

**Risk Watch:**
- API rate limiting under 100+ concurrent (Stage 4 mitigation plan needed)
- Real-time queue performance (Stage 3 spike in progress)

**David's Recent Input:**
- Approved Substrate enhancement spike (priority 1 for Stage 3)
- Wants user testing data on real-time alerts (affects Stage 6 scope)
- Considering streamer market (new tangent for Phase 0)

**Next Session Plan:**
- Complete Whoosh spike (Research agent)
- Draft architecture doc based on spike results (Design agent)
- Discuss streamer market tangent (David decides: next product or tangent)
```

**Session Checkpointing Protocol:**
```
START OF SESSION:
1. Primary agent loads SESSION_CONTEXT.md
2. Primary agent states current stage + what success looks like
3. Primary agent recaps blockers + ready-to-explore tangents
4. David confirms or updates context
5. Begin work

END OF SESSION:
1. Primary agent documents what happened vs. what was planned
2. Primary agent captures new tangents discovered
3. Primary agent marks tasks completed/deferred
4. Primary agent updates SESSION_CONTEXT.md
5. Primary agent states: "Next session will..."
```

---

## Anti-Patterns & Prevention

### Anti-Pattern 1: Tangent Explosion (Exploration without Routing)

**What it looks like:**
- Agent starts researching something not on critical path
- Focuses on rabbit hole instead of main objective
- Session ends with no main path progress

**Prevention:**
```
✓ Explicit stage definition (main path is clear)
✓ Primary agent asks: "Is this in current stage scope?"
✓ If no: Route or defer, don't start
✓ If yes: Work within scope
```

**David's role:** Approves scope changes; primary agent enforces

---

### Anti-Pattern 2: Context Loss (Session Drift)

**What it looks like:**
- New session, agent asks same questions as last session
- Agent doesn't know current stage status
- "What were we doing again?" repeated

**Prevention:**
```
✓ Explicit SESSION_CONTEXT.md (loaded every session)
✓ Primary agent recaps at start
✓ David confirms or updates
✓ Work continues from known state


<!-- BLOCK_SEPARATOR -->

# Anti-Pattern 2: Context Loss (Session Drift)

> **TAGS**: business_vision/philosophy (1.00), logic_flows/implementation (0.80), operations/integration (0.20)

> **TYPE**: vision

```

**David's role:** Provides updates if strategy changed

---

### Anti-Pattern 3: Invisible Tangents (Insights Lost)

**What it looks like:**
- Agent discovers something valuable
- Mentions it in passing
- Never captured, never revisited
- Weeks later: "Didn't we find something about this?"

**Prevention:**
```
✓ TANGENT_LOG.md (living document)
✓ Any agent can capture tangent (5 minutes)
✓ Primary agent routes with metadata
✓ Revisited at right time
```

**David's role:** Reviews captured tangents, approves routing

---

### Anti-Pattern 4: Unchallenged Assumptions (Silent Failures)

**What it looks like:**
- Team assumes something is true (doesn't validate)
- Weeks later: Discovery that changes design
- Expensive rework required

**Prevention:**
```
✓ Spike plans for critical unknowns (Stage 3)
✓ Assumption validation in design review
✓ Test strategy addresses known risks
✓ Research agent challenges unknowns early
```

**David's role:** Approves spike plans; asks "How do we know this works?"

---

### Anti-Pattern 5: Scope Creep (Main Path Dilution)

**What it looks like:**
- Agents say "yes" to everything
- Stage ends with 20 partially-done features
- Nothing is truly complete

**Prevention:**
```
✓ Clear stage definition (what must be done)
✓ Primary agent enforces scope
✓ Tangents explicitly deferred
✓ Gate criteria explicit (must be met to pass)
```

**David's role:** Defends scope; says "no" to tempting additions

---

### Anti-Pattern 6: David Becomes Bottleneck (All Decisions Wait for David)

**What it looks like:**
- Every small decision escalates to David
- David reviews constantly, bottlenecked
- Progress slows, agents wait

**Prevention:**
```
✓ Clear decision authority (David decides strategy, agents decide execution)
✓ Agent autonomy within stage scope
✓ Explicit approval criteria (agents know when escalation needed)
✓ Async where possible (David reviews docs async, not in real-time)
```

**David's role:** Delegate execution; focus on gates + strategy

---

## Integration Examples

### Example 1: Stage 3 Tangent Emerges

```
Research agent: "I found that Whoosh doesn't support real-time updates natively. 
We'd need to implement priority queue wrapper. This is Substrate-level enhancement."

Primary agent response:
1. Capture tangent: TANGENT_20251220_003 (Real-time priority queue)
2. Suggest routing: "This affects MVP architecture. Needs Stage 3 decision."
3. Propose options:
   - Option A: Use Whoosh as-is, accept eventual consistency (MVP simplicity)
   - Option B: Build priority queue wrapper in Substrate (MVP complexity ↑, but foundational)
   - Option C: Different tool (reconsider architecture)
4. Ask David: "This was a Stage 3 discovery. Your call?"

David (within 24 hours):
→ Reviews spike results
→ Decides: "Option B - build wrapper. This pattern will help Phase 2 products too."

Outcome:
→ Tangent becomes Stage 3 main path item
→ Spike plan: 2 weeks to design + prototype
→ Update stage critical path
→ Continue other Stage 3 work in parallel
```

### Example 2: Feature Request During Beta

```
Beta tester: "Can you show me optimal skill order across all my characters?"

Testing agent (during Stage 6 Beta): Captures feedback
Primary agent: "This is multi-account analysis tangent. Current Stage 6 scope is single-account MVP."

Routing decision:
- Option A: Pull into Stage 6 (delay beta launch)
- Option B: Add to Stage 6 extension (3-week scope increase after MVP beta)
- Option C: Phase 2 feature (after launch)

Primary agent suggests Option B: "Feature matters (user requested), effort is Medium (2 weeks), 
revenue impact (justifies premium tier). Can be done before launch."

David approves Option B: "Pull into Stage 6. This is launch-critical for premium positioning."

Outcome:
→ Tangent becomes Stage 6 scope item (documented)
→ Testing agent prioritizes this feature for Stage 5 build (updated timeline)
→ Launch plan reflects premium tier positioning
```

### Example 3: Agent Detects Strategy Conflict

```
Technical design agent: "Current architecture assumes single-tenant deployment. 
But Stage 1 product vision mentions 'communities'. Should we design for multi-tenant?"

Primary agent: "This is architecture strategy question. Conflicts with Stage 3 main path (single-tenant MVP)."

Options:
- Confirm: Stay single-tenant for MVP, add multi-tenant tangent for Phase 2
- Reconsider: Change Stage 3 scope to include multi-tenant groundwork
- Spike: 3 days to validate effort/complexity of multi-tenant

Primary agent asks David: "Strategy confirmation needed. 2-day spike or proceed single-tenant?"

David (after reflection): "The multi-tenant story was exploratory. For MVP, single-tenant is correct. 
Add to Phase 2 tangent log with a note: 'Validate multi-tenant demand in beta before committing'."

Outcome:
→ Strategy reaffirmed
→ Tangent logged for Phase 2
→ Stage 3 continues on track
→ Testing strategy in Stage 6 will validate multi-tenant demand
```

---

## Version History

| Date | Status | Change |
|------|--------|--------|
| 2025-12-19 | ✅ CREATED | AI-human collaboration framework with role definitions, gates, checkpointing |

---

## Related Documents

- [END_TO_END_PRODUCT_DEVELOPMENT.md](END_TO_END_PRODUCT_DEVELOPMENT.md) - Stages with gates
- [TANGENT_CAPTURE_PROTOCOL.md](TANGENT_CAPTURE_PROTOCOL.md) - How to capture and route tangents
- [DOCUMENTATION_GOVERNANCE.md](DOCUMENTATION_GOVERNANCE.md) - Rules preventing knowledge drift

---

**Outcome: David focuses on strategy + creative tangents. Agents execute systematically. Nothing is lost. Progress is explicit.**

