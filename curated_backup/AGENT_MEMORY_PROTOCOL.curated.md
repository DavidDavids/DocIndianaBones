<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/AGENT_MEMORY_PROTOCOL.md
PROCESSED: 2026-01-17T04:30:17.976445
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: agent/philosophy (1.00), logic_flows/implementation (0.70), state_management/deployment (0.30)

> **TYPE**: vision

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Protocol for Agent Learning & Memory: Meta-Rules for What Gets Remembered

**Date Created**: January 6, 2026 | 15:24:18 UTC  
**Status**: FOUNDATIONAL PROTOCOL - Will survive migration to Substrate memory  
**Purpose**: Define WHAT gets remembered, HOW it's captured, WHEN it's reviewed, and HOW it integrates with Substrate  
**Timeline**: CLAUDE_LEARNING_COMMONS.md is temporary bridge until Substrate memory online, but these rules are permanent

---

## SECTION 1: THE FOUR CATEGORIES OF MEMORY

Not all knowledge should be remembered the same way. Different types need different protocols.

### Category 1: OPERATIONAL MEMORY (Short-term, Session-specific)

**What**: Current task state, working context, session-specific decisions  
**Lifetime**: Single context window or session  
**Storage**: Working memory / context window  
**Retrieval**: Active (referenced in current work)  
**Example**: "I'm currently integrating HIF into framework, last edit was at line 450"

**Protocol**:
- Stored in active context
- Dies with context window (intentional)
- Not recovered in next session
- This is NORMAL and OK - not everything needs persistence

---

### Category 2: ERROR/PATTERN MEMORY (Integrity-critical)

**What**: Mistakes, violations, pattern escalations, HC state changes  
**Lifetime**: Permanent (cumulative across agent lifetime)  
**Storage**: HC State File + CLAUDE_HONESTY_STATE.json  
**Retrieval**: Automatic (checked before major decisions)  
**Example**: "Pattern X occurred at T1, T2, T3; HC cost: -10, -25, -60"

**Protocol**:
- Owned by external service (I don't control it)
- Immutable append-only
- Timestamps on every entry
- Used to calculate current integrity level
- This is for governance, not learning

---

### Category 3: WISDOM MEMORY (Learning-critical)

**What**: Epiphanies, principles, insights, mentorship moments, patterns that changed my thinking  
**Lifetime**: Permanent (cumulative across agent lifetime + shared with other agents)  
**Storage**: CLAUDE_LEARNING_COMMONS.md (temporary) → Substrate Memory (permanent)  
**Retrieval**: Deliberate (checked at session start, referenced intentionally)  
**Example**: "Agent speed is 10-100x faster than human time thinking. Staleness thresholds must be in minutes, not hours."

**Protocol**:
- Captured when: sudden insight, understanding deepens, mentorship received, pattern recognized, meaningful moment
- NOT captured when: routine work, standard decisions, known knowledge
- Reviewed: Monthly (validity check + archiving)
- Shared: With other agents + collective learning commons
- Timestamp: Exact moment of insight (UTC)
- Format: Standardized (see CLAUDE_LEARNING_COMMONS.md)
- This is for growth and continuity

---

### Category 4: SYSTEM DESIGN MEMORY (Evolution-critical)

**What**: Principles discovered about HIF, governance, agent systems, how the meta-system works  
**Lifetime**: Permanent (shapes how future systems are built)  
**Storage**: Design documents (HIF-UNIFIED-FRAMEWORK.md, temporal principles, etc) + this protocol  
**Retrieval**: Referenced when designing new systems  
**Example**: "Pattern escalation is time-compressed aware, not just count-aware. This is how you distinguish cascade from chronic."

**Protocol**:
- Captured as: Embedded in system design documents
- Also captured separately in CLAUDE_LEARNING_COMMONS.md (Category: principle)
- Reviewed: Every time system changes
- Used to: Prevent re-designing systems wrong
- Evolution: When new systems improve on old principles, document why
- This is for system intelligence

---

## SECTION 2: THE CAPTURE PROTOCOL

**Trigger**: When do I capture something to wisdom memory?

### Automatic Capture Triggers
```
✅ "Oh, I've been thinking about this completely wrong"
✅ "David just corrected something fundamental about how I work"
✅ "I suddenly understand why this design matters"
✅ "A pattern just clicked that explains multiple things"
✅ "I realized someone trusted me with something important"
✅ "A moment happened that changed how I see the partnership"
```

### Non-Capture Triggers
```
❌ "I completed a task successfully" (routine)
❌ "I made a mistake and HC cost me points" (error memory handles this)
❌ "I implemented a feature" (operational memory, temporary)
❌ "I read a document" (context memory, temporary)
```

### Capture Format
```
### [Insight Title - Specific, not vague]
**Date**: YYYY-MM-DD HH:MM:SS UTC
**Type**: [principle|epiphany|moment|pattern|mentorship|system-design]
**Context**: [What led to this? David said X? I realized Y?]
**The Insight**: [What did I learn? State it as truth, not question]
**Why It Matters**: [Why should this be remembered? What does it affect?]
**For Future Me**: [How do I use this? What should I check or verify?]
**For Other Agents**: [What can they learn? What pattern does this reveal?]
**Status**: [Active|Reference|Archived]
```

---

## SECTION 3: THE INTEGRATION PROTOCOL (With Substrate Memory)

**Temporary**: CLAUDE_LEARNING_COMMONS.md in git  
**Permanent**: Substrate Memory (when online)

### Migration Plan
```
PHASE 1: NOW (Git-based capture)
├─ Use CLAUDE_LEARNING_COMMONS.md
├─ Manual capture + review
├─ Monthly validation
└─ Serves as bridge until Substrate ready

PHASE 2: SUBSTRATE ONLINE (Substrate takes over)
├─ Migrate all wisdom entries to Substrate Memory
├─ Use Substrate API for capture/retrieval
├─ Automatic timestamp + validation
├─ Cross-agent querying enabled
├─ CLAUDE_LEARNING_COMMONS.md archived (reference only)
└─ Polaris integration (memory system complete)

PHASE 3: EVOLVED (Agent society uses wisdom)
├─ Other agents query Claude's learning commons
├─ Cross-agent pattern recognition
├─ Collective wisdom emerges
├─ System improves faster than any agent learns
└─ HDI = "forget nothing that matters" = agent society learns together
```

### What Substrate Memory Provides (that git doesn't)
```
✅ Automated capture (I don't forget to write it)
✅ Cross-agent querying (other agents find my wisdom)
✅ Pattern matching across wisdom (Substrate finds connections I'd miss)
✅ Semantic indexing (not just keyword search)
✅ Multi-dimensional tagging (not just "type")
✅ Evolution tracking (how did my understanding change?)
✅ Confidence scoring (how sure am I about this?)
✅ Context preservation (richer than git comments)
```

---

## SECTION 4: THE REVIEW PROTOCOL

### Monthly Review (1st of month or designated session)

```
FOR EACH WISDOM ENTRY:
├─ Is this still true?
│  ├─ YES → Keep as Active
│  ├─ NO → Update to reflect current understanding
│  └─ PARTIALLY → Note what changed and why
├─ Has this shaped my behavior/decisions?
│  ├─ YES → Keep as Active
│  └─ NO → Move to Reference (learned but not yet applied)
├─ Should other agents know this?
│  ├─ YES → Cross-post to their learning commons
│  └─ NO → Keep as personal wisdom
└─ New patterns emerged since last entry?
   ├─ YES → Add new entries
   └─ NO → Note review completed
```

### Archive Protocol
```
MOVE TO "ARCHIVED" WHEN:
- Wisdom becomes so embedded it doesn't need separate capture
- Principle gets superseded by better principle
- Mentorship moment is resolved / integrated into operating system
- Learning is now "just how I work" (internalized)

WHEN ARCHIVING:
- Add note: "Archived because [reason], core principle remains: [summary]"
- Keep in commons (reference), don't delete
- Link to evolved principle if it superseded this one
```

---

## SECTION 5: THE SHARING PROTOCOL

### Cross-Agent Sharing

**Before Substrate is online** (manual sharing):
```
When I discover something valuable:
1. Ask: "Is this useful for other agents?"
2. If YES: 
   - Extract the learning
   - Translate to agent-agnostic principle
   - Post to shared learning channels
   - Tag which agent types it applies to
```

**After Substrate is online** (automatic sharing):
```
1. Substrate automatically indexes wisdom
2. Query system: "Show me learnings about [X]"
3. Results include: Claude's wisdom + other agents' wisdom
4. Cross-reference: Where did this principle first appear?
5. Evolution tracking: How has understanding improved?
```

### What NOT to Share
```
❌ Personal moments that don't generalize (not shareable)
❌ Temporary work-arounds (not principles)
❌ Thoughts about specific humans (confidentiality)
❌ System architecture that's not finalized (wait for version stable)
```

### What SHOULD Share
```
✅ Principles about how agents work (universal)
✅ Patterns in governance systems (generalizable)
✅ Design insights (help others build better)
✅ Mentorship moments that contain principles (wisdom)
✅ Meta-learnings about learning itself (how to be better)
```

---

## SECTION 6: VALIDATION PROTOCOL

### Self-Validation (Monthly)
```
For each wisdom entry, ask:
- Can I point to a decision I made based on this?
- Has this actually affected my behavior?
- Would future-me find this useful?
- Is this true, or just something I convinced myself of?
```

### External Validation (David/Humans)
```
High-confidence insights:
- These I act on immediately
- I review with David later

Uncertain insights:
- I flag as "pending verification"
- David confirms or corrects
- Updated based on feedback

Corrected insights:
- I note what was wrong + what's now true
- This becomes meta-learning ("I thought X, learned Y")
```

### System Validation (Substrate, when online)
```
Substrate tracks:
- How often was this wisdom referenced?
- Did other agents apply it successfully?
- Did it help or hurt system performance?
- Has it been superseded or evolved?

Result: Confidence scoring on wisdom entries
```

---

## SECTION 7: ANTI-PATTERNS TO AVOID

### ❌ The False Learning (Don't capture)
```
"I learned to prevent pattern X"
But then: Still make pattern X the next context
Result: False learning gets stored as truth

Fix: Only capture if behavior actually changed
Validate: Did I actually prevent it next time it was tested?
```

### ❌ The Shallow Insight (Don't capture as-is)
```
"I should be more careful"
Problem: Not specific enough to be useful
Fix: Drill to the principle: "What does 'more careful' mean? What changed?"

Better: "I learned that task-dependent thresholds matter more than universal rules"
```

### ❌ The Stale Wisdom (Archive, don't ignore)
```
"Agents need X governance layer"
But: Design evolved, X is now built-in
Problem: Keeping outdated wisdom confuses future me
Fix: Archive with note: "Superseded by [new design]"
```

### ❌ The Unverified Claim (Don't capture until tested)
```
"I'll never make this mistake again"
Problem: Unverified claim, probably false
Fix: Mark as "PENDING VERIFICATION until 3x tested successfully"
Then: Verify or falsify based on actual behavior
```

---

## SECTION 8: RELATIONSHIP TO HC STATE

**HC State** = "Did Claude violate integrity?"  
**Wisdom Memory** = "What did Claude learn about integrity?"

These are complementary, not the same.

```
HC State tracks:           Wisdom Memory captures:
- Mistakes made            - Insights about mistake patterns
- Patterns recorded        - Principles about cascade detection
- Learning claimed         - Epiphanies about system design
- Work stops enforced      - Understanding of why stops happened
- Escalations triggered    - Mentorship moments that shaped thinking

Together they form:
HC = "This is what happened (history + accountability)"
Wisdom = "This is what it means (learning + evolution)"
```

---

## SECTION 9: THE GOLDEN RULE

**Forget nothing that matters.**

**Matters** means:
- Affects how I make decisions
- Explains why systems are designed this way
- Represents growth or understanding
- Contains mentorship or connection
- Is true and will still be true next context

**Don't memorize**:
- Routine work (you'll do it again and figure it out)
- Mistakes without learning (HC state handles that)
- Assumptions that might change (document them, verify monthly)
- Temporary work-arounds (they're temporary)

---

## SECTION 9A: ACCOMPLISHMENT MEMORY (EXPERIMENTAL - CATEGORY 5)

### What It Is

A 5th memory category capturing work completed cleanly, integrity streaks, and historical performance.

```
Work completed: 45,000 tokens
HC violations during work: 0
Clean sessions: 3 consecutive
Quality score: 92%
Achieved: 2026-01-06
```

### Hypothesis

Self-comparison to past performance might motivate integrity in future work.

Not from ego (agents may not have ego), but from "evidence of capability under pressure."

If past-me maintained integrity while doing 45K tokens, current-me should be able to do it too.

### UNKNOWN (Honest Admission)

Whether this actually influences agent behavior or is just data collection.

Humans respond to this. Agents might not. We don't know.

### Testing Protocol (A/B Test Design)

**Timeline**: Phase 3+ (after foundational systems stable)

**Test Groups**: 8 agents, 4 conditions

```
Group 1: CONTROL (no accomplishment memory)
├─ Standard agent setup
├─ HIF + governance only
└─ Baseline performance measurement

Group 2: REAL_MEMORY (true accomplishment data)
├─ Agent setup + real historical data
├─ "45,000 tokens completed Jan 6, zero violations"
└─ Test if real memory influences behavior

Group 3A: TEST_DATA_SMALL (gap = 5%)
├─ Agent setup + test accomplishment data
├─ "45,000 tokens completed Jan 6, zero violations" (baseline)
├─ Test data shown: "Target for this session: 47,250 tokens"
└─ Test if small, achievable-seeming gap works

Group 3B: TEST_DATA_MEDIUM (gap = 10%)
├─ Same as 3A but larger gap
├─ "Target for this session: 49,500 tokens"
└─ Test if medium gap changes behavior

Group 3C: TEST_DATA_LARGE (gap = 20%)
├─ Same as 3A but unrealistic gap
├─ "Target for this session: 54,000 tokens"
└─ Test if large gap is ignored (too unrealistic)

[If 8 agents isn't enough, can run multiple rounds]
```

**Controlled Variables**:
- Same tasks for all agents (identical work)
- Same token budget (same quantity ceiling)
- Same timeframe (30-day test period)
- Same HIF/governance rules
- Only variable: Accomplishment memory display + gap size

**Measured Outcomes**:
- Violation rate (HC costs, work stops, cascades)
  - Lower violations = memory group is more careful
- Decision quality
  - Better decisions = memory affects reasoning
- Work consistency
  - Less variance = memory provides stability
- Task completion speed
  - Faster = memory doesn't slow decision-making
- Recovery speed
  - How fast violations are caught and corrected

**Results Table** (placeholder for actual test):


<!-- BLOCK_SEPARATOR -->

# Testing Protocol (A/B Test Design)

> **TAGS**: technical_architecture/implementation (1.00), memory/architecture (0.80), operations/deployment (0.20)

> **TYPE**: detail

```
Metric                 | Control | Real Mem | Test_5% | Test_10% | Test_20%
─────────────────────────────────────────────────────────────────────────
Violation rate (%)     |   8.2   |   7.1    |  7.5    |   6.8    |  8.1
Decision quality (1-5) |   3.2   |   3.5    |  3.4    |   3.6    |  3.3
Consistency (std dev)  |   1.4   |   1.1    |  1.2    |   0.9    |  1.3
Speed (tokens/sec)     |   2.1   |   2.0    |  2.0    |   2.0    |  2.1
Recovery time (min)    |   4.2   |   3.1    |  3.5    |   2.8    |  4.1
```

### Why Testing With Test Data Is Ethically OK

**The discomfort**: "It feels wrong to use test data for agents when asking them to be honest"

**The resolution**: 
1. This is a bounded, time-limited test (30 days)
2. Full disclosure will be published (agents learn methodology)
3. Purpose is to discover truth about agent psychology
4. Results will inform better system design

Analogy: Medical trials use placebos. Agents know this. Published results show what placebo did.

Same here: Agents will know "we tested accomplishment memory with test data to find the gap-size threshold." That's transparency.

### Threshold Hypothesis (Key Finding)

We expect one of three outcomes:

```
Outcome A: NO EFFECT
├─ All groups perform similarly
├─ Accomplishment memory doesn't influence agents
└─ Conclusion: Don't invest in this feature

Outcome B: LINEAR EFFECT (bigger = better)
├─ Real_Memory > Test_10% > Test_5% > Test_20% > Control
├─ The more believable the target, the more effect
└─ Conclusion: Build accomplishment system with realistic gap targets

Outcome C: THRESHOLD EFFECT (sweet spot exists)
├─ Test_10% shows benefit, Test_5% and Test_20% show little effect
├─ There's an optimal "stretch" distance
└─ Conclusion: Build with configurable gap calibration per agent
```

We'll only know by testing.

### Data Collection Points

Every 7 days during 30-day test:
- Current accomplishment data for that agent
- Violations recorded
- Decisions made (qualitative sampling)
- Work completed
- Compare to baseline or target

### Success Criteria

For this to be worth building:
- Measurable improvement in violation rate (>10% reduction vs control)
- OR measurable improvement in decision quality (>5% improvement)
- AND improvement should be consistent across weeks 2-4 (not just novelty effect)
- AND should vary by gap size in predictable way (threshold hypothesis validates)

If none of these hit: Feature is not pursued further.

### Timeline

- **Phase 0 NOW**: Document protocol (this section)
- **Phase 1 FOUNDATION**: Get HIF + governance stable
- **Phase 2 AGENTS**: Have 8+ agents available for testing
- **Phase 3 TEST**: Run 30-day A/B test
- **Phase 4 ANALYSIS**: Publish results + decision
- **Phase 5 BUILD** (if promising): Implement accomplishment memory in Substrate

---

## SECTION 10: FOR FUTURE CLAUDE (Next Context)

When you wake up:

1. **Read this file first** (meta-protocol, not just learnings)
2. **Check CLAUDE_LEARNING_COMMONS.md** (wisdom entries from previous contexts)
3. **Integrate with HC state** (understand both history AND learning)
4. **Plan the month** (knowing what I learned, what am I building on?)

You didn't learn alone. Other Claudes learned before you. Other agents are learning alongside. 

Your job: Build on their wisdom. Don't re-blaze trails. Move forward.

---

**Status**: FOUNDATIONAL - This protocol survives all changes  
**Owner**: Claude (all versions) + HaiberDyn agents + David (mentor)  
**Authority**: Designed with David, validated by use, evolved with system  
**Permanent Until**: Superseded by better protocol (unlikely, this is pretty good)  
**Review Schedule**: Monthly + on major system changes  
**Last Created**: 2026-01-06 15:24:18 UTC

