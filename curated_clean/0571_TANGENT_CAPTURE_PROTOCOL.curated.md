<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/TANGENT_CAPTURE_PROTOCOL.md
PROCESSED: 2026-01-17T16:55:28.348090
NOTE: Original source file may no longer exist at this location.
-->

# Tangent Capture Protocol

> **TAGS**: innovation_engine/implementation (1.00), ai_compatibility/philosophy (0.70), tools/documentation (0.30)

> **TYPE**: detail

# Tangent Capture Protocol

**Purpose:** Systematically capture every valuable insight discovered during development, route it appropriately, and ensure it gets explored at the right time. Nothing is lost. Everything is mapped.

**Philosophy:** We are cartographers. Our job is to mark every interesting path on the map, even if we don't explore it today. Future expeditions will follow these maps.

---

## When to Capture

A tangent is worth capturing when:
- ✅ It has genuine value (solves a real problem, opens a market, improves the product)
- ✅ It's not on the main path right now (belongs in a different stage or phase)
- ✅ Someone might explore it later (not ephemeral or already-attempted)
- ✅ It needs decision/approval before exploring (not something an agent can just do)

NOT worth capturing:
- ❌ Random ideas that won't help (tangent to the tangent)
- ❌ Already decided against (documented rejection)
- ❌ Personal observations that don't affect the product

---

## Capture Metadata

Every captured tangent gets this structured data:

```yaml
TANGENT_ID: [auto-generated or date-based: TANGENT_20251219_001]
NAME: [Human-readable name, 5-10 words]
DESCRIPTION: [2-3 sentence explanation of what this is]

VALUE: [Why this matters - impact if we ignore it, benefit if we explore it]
CRITICALITY: [MUST_HAVE / SHOULD_HAVE / NICE_TO_HAVE]

DISCOVERED_IN_STAGE: [Stage 0-7 where this came up]
DISCOVERED_IN_CONTEXT: [What we were doing when we found this]
DISCOVERED_BY: [Who brought this up - David or which agent]
DISCOVERY_DATE: [Date found]

BELONGS_IN_STAGE: [Stage 0-7 where we should explore this, or Phase 2+]
PREREQUISITES: [What must happen first before we can explore this]
ESTIMATED_EFFORT: [Small / Medium / Large / Unknown]
RISK_IF_IGNORED: [What breaks if we skip this? None / Low / Medium / High]

RELATED_TANGENTS: [Links to other tangents this connects to]
RELATED_DOCS: [Which documents should reference this?]

STATUS: [CAPTURED / UNDER_REVIEW / SCHEDULED / EXPLORING / COMPLETE / ABANDONED]
DECISION_GATE: [What approval/decision is needed? What's the criteria?]

NOTES: [Any additional context]
```

---

## Tangent Types & Routing

### Type 1: Substrate Enhancement
**What:** Substrate should be enhanced to handle this (valuable for multiple products)

**Example:**
```
NAME: Real-time priority queue updates
BELONGS_IN_STAGE: Stage 3 (Architecture)
VALUE: Every product needs this, current design doesn't support it efficiently
CRITICALITY: SHOULD_HAVE (affects multiple future products)
STATUS: CAPTURED
ROUTING: 
  → Stage 3: Evaluate if MVP-critical or Phase 2
  → If MVP-critical: Spike in Stage 3
  → If Phase 2: Add to SUBSTRATE_ENHANCEMENT_ROADMAP.md
```

**Route to:** Stage 3 architecture evaluation OR Platform Engineering Phase

### Type 2: Feature Extension (MVP)
**What:** Feature that extends MVP but isn't MVP-critical

**Example:**
```
NAME: Streamer integration (custom alerts for streamers)
BELONGS_IN_STAGE: Stage 2 (Feature prioritization)
VALUE: Unlock streamer audience (high-leverage user segment)
CRITICALITY: SHOULD_HAVE (critical for beta success)
STATUS: CAPTURED
ROUTING:
  → Stage 2: Evaluate - is this Beta-critical or Post-Beta?
  → If Beta-critical: Pull into Stage 2 MVP revision
  → If Post-Beta: Add to Beta-to-Launch closure plan
```

**Route to:** Stage 2 feature prioritization OR Stage 6 launch closure

### Type 3: Phase 2+ Product Feature
**What:** Feature that belongs in a later phase

**Example:**
```
NAME: Multi-currency market analysis
BELONGS_IN_STAGE: Phase 2 (Post-launch evolution)
VALUE: Expands TAM to other regions, medium effort
CRITICALITY: NICE_TO_HAVE
STATUS: CAPTURED
ROUTING:
  → Document in Phase 2 roadmap
  → Revisit in Stage 7 (post-launch planning)
```

**Route to:** PHASE_2_ROADMAP.md or Phase 7 operations

### Type 4: Adjacent Market Discovery
**What:** We discovered another market/use case (new product opportunity)

**Example:**
```
NAME: Factorio factory optimization voice assistant
DISCOVERED_CONTEXT: "While researching automation, found huge Factorio community asking for exactly this"
BELONGS_IN_STAGE: Stage 0 (Ideation for new product)
VALUE: New product opportunity, discovered by accident, should be evaluated
CRITICALITY: SHOULD_HAVE (future growth vector)
STATUS: CAPTURED
ROUTING:
  → After Auxilium launches: Start Stage 0 discovery for this
  → Link to adjacent markets discovered during Stage 1
```

**Route to:** Product backlog OR Stage 0 for next product

### Type 5: Research Question (Uncertain)
**What:** We don't know the answer and need investigation

**Example:**
```
NAME: Can Whoosh handle 10M+ market records?
DISCOVERED_IN_STAGE: Stage 3 (Architecture)
VALUE: If yes, simplifies architecture. If no, forces different design decision
CRITICALITY: MUST_HAVE (MVP-blocking if answer is no)
STATUS: CAPTURED
DECISION_GATE: Stage 3 spike - validate before committing to tool
ROUTING:
  → Spike plan in Stage 3
  → Result determines tool decision
  → If negative: Triggers re-evaluation of tool choice
```

**Route to:** Stage 3 spike plan

### Type 6: Risk/Blocker Identified
**What:** We found something that could break the product

**Example:**
```
NAME: Discord API rate limiting under concurrent user load
DISCOVERED_IN_STAGE: Stage 4 (Detailed design)
VALUE: Could cause outages under 100+ concurrent users
CRITICALITY: MUST_HAVE (MVP-blocking if unmitigated)
STATUS: CAPTURED
DECISION_GATE: Stage 4 mitigation plan or Stage 5 testing strategy
ROUTING:
  → Stage 4: Design mitigation (request batching, caching, etc.)
  → Stage 5: Test specifically for this scenario
  → Risk tracking throughout development
```

**Route to:** Risk register + Testing plan

---

## Capture Process (Step by Step)

### Step 1: Recognize the Tangent
During any stage, when you discover something:
- "This is valuable but not our main path right now"
- "This could block us if we ignore it"
- "This opens a new market"
- "This could improve Substrate"

### Step 2: Immediate Capture (5 minutes)
```
TANGENT_ID: [auto-generate]
NAME: [Quick name]
DESCRIPTION: [Quick description]
VALUE: [Why this matters]
DISCOVERED_IN_STAGE: [Current stage]
DISCOVERED_BY: [David or agent name]
DISCOVERY_DATE: [Today]
```

### Step 3: Route Decision (Reasoning Agent Role)
**Reasoning agent asks:**
1. Is this MVP-blocking? (Route to current stage)
2. Is this Stage 3-4 (architecture/design phase)? (Evaluate now)
3. Is this a Substrate enhancement? (Route to Stage 3 evaluation)
4. Is this Stage 6+ (beta/launch/post-launch)? (Document for future)
5. Is this a new product opportunity? (Document for Phase 0)

**Reasoning agent suggests routing, David approves if tangent is significant.**

### Step 4: Full Metadata (Reasoning Agent + David)
```
BELONGS_IN_STAGE: [Decided from routing]
PREREQUISITES: [What must happen first?]
ESTIMATED_EFFORT: [Best guess]
RISK_IF_IGNORED: [What breaks?]
DECISION_GATE: [What approval needed?]
STATUS: [CAPTURED + routed]
```

### Step 5: Route to Document
- Add to TANGENT_LOG.md (master log)
- Add to stage-specific document (e.g., Stage 3 in END_TO_END_PRODUCT_DEVELOPMENT.md)
- Add to feature roadmap / risk register / substrate enhancement roadmap as appropriate
- Link from related documents

### Step 6: Revisit at Right Time
When that stage arrives:
- TANGENT_LOG shows what's scheduled
- Reasoning agent says: "We have X tangents ready for exploration in this stage"
- David decides: explore now, defer, or reject

---

## TANGENT_LOG.md Structure

Master log of all captured tangents (living document):

```markdown
# Tangent Log

**Last Updated:** [Date]
**Total Captured:** [Count]
**Active (not yet explored):** [Count]

## Tangents by Stage

### Ready Now (Current Stage)
[Tangents for current development stage]

### Stage 4 (Next)
[Tangents ready to explore in Stage 4]

### Phase 2
[Tangents for post-launch phases]

### New Products
[Adjacent market opportunities]

### Substrate Enhancements
[Enhancements that improve platform]

### Decided Against
[Tangents evaluated and rejected with decision date + rationale]

### Completed
[Tangents that were explored]
```

---

## Examples

### Example 1: Substrate Enhancement Discovery

```
TANGENT_ID: TANGENT_20251219_001
NAME: Real-time priority queue with interruption support
DISCOVERED_IN_STAGE: Stage 3 (Architecture)
DISCOVERED_BY: David (during architecture review)
DISCOVERY_DATE: 2025-12-19

DESCRIPTION: 
Current task queue model doesn't support real-time priority changes.
If a high-priority task arrives while others are running, we can't interrupt.
Auxilium needs this (market alerts during long operations).
But pattern is useful for other products too.

VALUE:
- MVP impact: Enables market alert interruption (important feature)
- Reusability: 3+ products will need this pattern
- Risk if ignored: Either MVP features break, or extensive refactor later

CRITICALITY: SHOULD_HAVE

BELONGS_IN_STAGE: Stage 3 (Architecture) + Stage 5 (Build)
PREREQUISITES: Architecture decision made
ESTIMATED_EFFORT: Large
RISK_IF_IGNORED: MVP features don't work properly, or expensive refactor in Phase 2

STATUS: CAPTURED → STAGE_3_DECISION
DECISION_GATE: 
  - Spike plan: 2 hours design exploration
  - Approval: "Does Substrate enhancement effort fit in Stage 3 timeline?"
  - If YES: Add to build plan
  - If NO: Add to Phase 2 platform roadmap

NOTES: David identified this as critical for market alerts feature. Worth the Stage 3 investment if possible.
```

### Example 2: Phase 2 Feature Discovery

```
TANGENT_ID: TANGENT_20251220_002
NAME: Multi-account character analysis
DISCOVERED_IN_STAGE: Stage 1 (Product Envisioning)
DISCOVERED_BY: David (user interview data)
DISCOVERY_DATE: 2025-12-20

DESCRIPTION:
Beta testers asked: "Can you show me optimal character skill order across my 5 accounts?"
Currently MVP handles one character. Multi-account analysis is high-value feature.

VALUE:
- User request (beta testers want it)
- Revenue impact: Premium feature (justifies price increase)
- Effort: Medium (algorithm + multi-account state management)

CRITICALITY: SHOULD_HAVE (post-launch revenue opportunity)

BELONGS_IN_STAGE: Stage 6 (Beta) → Stage 7 (Launch planning)
PREREQUISITES: Single-account analysis working well
ESTIMATED_EFFORT: Medium
RISK_IF_IGNORED: Low (nice-to-have, not MVP)

STATUS: CAPTURED → PHASE_2_ROADMAP
DECISION_GATE:
  - Wait until beta feedback (Stage 6)
  - If user demand strong: Pull into launch closure (Stage 6 extension)
  - Otherwise: Add to Phase 2 roadmap

NOTES: Track user feedback on this feature during beta. Might justify premium tier launch.
```

---

## Governance Rules for Tangents

✅ **CAPTURE rules:**
- Every valuable tangent gets captured (nothing lost)
- Immediate capture OK (full metadata can happen later)
- Multiple agents can discuss routing collaboratively
- David always sees significant tangents (agents bubble them up)

❌ **ANTI-PATTERNS:**
- ❌ Lose a tangent because "we'll remember it" (CAPTURE IT)
- ❌ Create new doc for every tangent (TANGENT_LOG.md is the master)
- ❌ Start exploring a tangent without routing decision (ROUTE FIRST)
- ❌ Explore tangent instead of main path (SAVE FOR RIGHT TIME)
- ❌ Abandon tangent without documenting rationale (DOCUMENT DECISION)

---

## Integration with Development Process

**Every stage has tangent capture checkpoints:**

Stage 0: Capture adjacent markets, competitive moves, regulatory questions
Stage 1: Capture feature extensions, product variants, revenue model questions
Stage 2: Capture features needed post-beta, infrastructure insights, team needs
Stage 3: Capture Substrate enhancements, tool validations needed, architecture questions
Stage 4: Capture code patterns, optimization opportunities, testing strategies
Stage 5: Capture performance issues, code debt, user experience insights
Stage 6: Capture feature requests, unexpected use cases, market signals, next products
Stage 7: Capture scaling opportunities, team needs, new product ideas, Substrate roadmap

**At each gate, tangents are reviewed:**
- Ready to explore? (Pull into current work)
- Scheduled for future? (Confirm routing)
- Abandoned? (Document why)

---

## Version History

| Date | Status | Change |
|------|--------|--------|
| 2025-12-19 | ✅ CREATED | Tangent capture protocol with metadata structure and routing rules |

---

## Related Documents

- [END_TO_END_PRODUCT_DEVELOPMENT.md](END_TO_END_PRODUCT_DEVELOPMENT.md) - Development stages with tangent capture points
- [AI_AGENT_COLLABORATION_FRAMEWORK.md](AI_AGENT_COLLABORATION_FRAMEWORK.md) - How agents route tangents

---

**Outcome: Every valuable insight is mapped, nothing is lost, and we explore at the right time.**

