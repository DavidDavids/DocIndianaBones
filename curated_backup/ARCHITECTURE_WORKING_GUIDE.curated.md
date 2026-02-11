<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/ARCHITECTURE_WORKING_GUIDE.md
PROCESSED: 2026-01-17T04:30:17.094835
NOTE: Original source file may no longer exist at this location.
-->

# How to Work With the Definitive Architecture Document

> **TAGS**: logic_flows/documentation (1.00), business_vision/philosophy (0.50), operations/implementation (0.30)

> **TYPE**: ambiguous

# How to Work With the Definitive Architecture Document

**Purpose**: Guide for humans and agents on how to use `ARCHITECTURE_DEFINITIVE.md` as source of truth

**Audience**:
- Developers implementing features
- Agents implementing code
- Future reviewers understanding the system
- Decision-makers prioritizing work

---

## What This Document Is

**ARCHITECTURE_DEFINITIVE.md is the single source of truth** for:
1. What the system actually does (current state from code analysis)
2. What it's designed to do (design intent from philosophy)
3. What's broken or missing (gaps between design and implementation)
4. How to build missing pieces (implementation guidance)
5. How new insights are incorporated (framework for evolution)

**What it is NOT**:
- Step-by-step tutorials (refer to implementation guides when built)
- Exhaustive code documentation (refer to code itself for details)
- Real-time status (snapshot from December 23, 2025; will be outdated)
- The only documentation (supplements more detailed component docs)

---

## How to Use It: By Role

### For Developers Building Features

**Step 1: Understand Current State**
- Read Part 2 (Actual Current State) first
- Understand what's working, what's partial, what's missing
- Check risk sections for known issues

**Step 2: Check Design Principles**
- Read Part 1 (System Purpose & Design Intent)
- Ensure your implementation aligns with the 5 paradigms:
  - Push-based context (not pull)?
  - Stability over speed?
  - Flawless memory?
  - Governance as structure?
  - Reentrant execution?

**Step 3: Find Implementation Guidance**
- Jump to Part 4 (Implementation Guidance)
- Read the specific feature you're building
- Follow the step-by-step breakdown
- Questions in Part 5 may apply to you

**Step 4: If Blocked**
- Is there a gap between design and implementation? (Part 3)
- Is there a clarification needed? (Part 5)
- If unsure, flag for human review rather than guessing

**Step 5: After Implementing**
- Update Part 2 (Actual Current State) with what you built
- If you discovered new gaps, add to Part 3
- If you needed clarifications, document in Part 5 that you've addressed them
- Commit changes with reference to what you built

---

### For AI Agents Implementing Features

**Context**: You (an AI) are operating autonomously to implement features. Use this document to stay grounded.

**Starting Questions (Before You Start Coding)**:
1. Which component am I implementing? (Find it in Part 2)
2. What's the current status of that component?
3. Does my feature align with design principles? (Part 1)
4. Are there implementation blockers I should know about? (Part 3)
5. Is there a step-by-step guide for this? (Part 4)

**During Implementation**:
- If you encounter a decision point not covered in implementation guidance:
  - Check Part 1 (Does this violate a paradigm?)
  - Check Part 3 (Is this a known gap?)
  - If still unclear, document your assumption and flag for human review

**Red Flags (Stop and Ask Human)**:
- Violates one of the 5 paradigms
- Conflicts with existing design patterns
- Requires changing something marked "inviolable"
- Impacts more than one component
- Could affect governance or compliance
- Unclear what the correct approach is

**If You Need Clarification**:
- Reference the specific question from Part 5
- Provide your reasoning for why you need clarification
- Suggest what you think is correct, ask human to confirm/correct
- Document the answer back into Part 5 when human responds

---

### For Future Reviewers / Architects

**To Assess System Status**:
- Part 2 (Actual Current State) shows what exists with status indicators (✅ / 🟡 / ❌)
- Part 3 (Gaps) shows distance between design and implementation
- "70% complete" metric comes from: (Current component count / Total designed components)

**To Understand Design Philosophy**:
- Read Part 1 (System Purpose & Design Intent)
- The 5 paradigms are non-negotiable; if someone proposes violating them, that's a red flag
- Vision section explains why Substrate is built this way (business context)

**To Prioritize Work**:
- Critical Path Gaps (Part 3) block product launch
- Secondary Gaps can defer post-launch
- Implementation Guidance (Part 4) gives step breakdown for prioritized features

**To Extend the System**:
- New features should align with paradigms (Part 1)
- New components should fit layer stack (UI → Task → Agent → Memory)
- New governance rules should integrate with policy system (when it exists)

---

## How to Update This Document

### When You Fix Something

**If fixing broken code in Part 2**:
1. Change ✅ / 🟡 / ❌ status
2. Update "Current Status" subsection with what you fixed
3. Move any resolved risks to "Fixed" section
4. Example:
   ```
   #### ✅ Context Window Awareness (NOW WORKING - Fixed Dec 24)
   **What's Needed**: System to track token usage and pause work when approaching limit
   **What Was Missing**: No token counting, agents could overflow
   **What Was Built**: Token counting added, pause at 75%, checkpoint before pause
   **Current State**: Agents now track context and pause gracefully
   **Risk**: Resolved - full checkpoint/resume system now implemented
   ```

### When You Implement Something From Part 4

**If implementing Knowledge Injection or another critical feature**:
1. Update Part 2 status from ❌ to 🟡 or ✅
2. Document what you actually built (may differ from plan)
3. Update Part 3 (Gaps) to remove this from "Critical Path"
4. Move to "Secondary Gaps" or delete if fully solved
5. Example:
   ```
   #### Gap 1: Knowledge Injection (RESOLVED - Implemented Dec 24)
   **Design**: Agents receive relevant constraints automatically
   **What Was Built**: Metadata framework (category/topic/dependency) + injection engine
   **Current State**: Working - tested with [specific test cases]
   **Trade-offs Made**: [Any deviations from Part 4 plan]
   **Remaining Work**: [Anything still needed (e.g., LLM-based selection optimization)]
   ```

### When You Discover New Gaps

**If implementation revealed a new issue not in Part 3**:
1. Add to Critical Path or Secondary Gaps section (Part 3)
2. Explain what you discovered and why it matters
3. Estimate effort to fix
4. Example:
   ```
   #### New Gap: Policy Conflict Resolution (Discovered during implementation)
   **What We Found**: Two policies can conflict (policy A requires approval, policy B prohibits approval for that agent)
   **Why It Matters**: Without resolution system, task gets stuck
   **Impact**: MEDIUM - affects workflows with multiple governance rules
   **Effort to Fix**: ~3 days to implement conflict resolver
   ```

### When You Get Clarifications from User

**If user clarifies something from Part 5 (Questions)**:
1. Remove from "Clarifications Needed" section
2. Add new "Clarifications Received" section if needed
3. Explain what was clarified and how it changes implementation
4. Update Implementation Guidance (Part 4) if approach changes
5. Example:
   ```
   #### Q1: Temporal Reasoning System (CLARIFIED - Dec 24)
   **Question**: Does `context_injection.py` in temporal/ provide knowledge injection?
   **User Answer**: "Temporal handles staleness checking. Knowledge injection is separate and needed."
   **Impact**: Build knowledge injection as standalone system, integrate with temporal
   **Implementation Updated**: Part 4 now includes temporal integration step
   ```

### General Update Rules

1. **Never delete old content** - add new sections and cross-reference
2. **Date everything** - when changes made, why, by whom (agent ID or human name)
3. **Preserve decision context** - explain not just what changed, but why
4. **Keep Part 1 stable** - paradigms shouldn't change often; if they do, that's major redesign
5. **Update Part 2 regularly** - this is the one that ages fastest as code changes
6. **Part 3 shrinks over time** - as gaps get filled, move items or delete
7. **Commit to git** - every update to this doc should be in commit history

---

## Red Flags: When to Escalate

### Implementation Flags

**If you're working on something and**:
- Violates a paradigm from Part 1 → Escalate immediately (architectural change needed)
- Requires changing "inviolable" principles → Escalate (governance issue)
- Conflicts with existing working code → Escalate (may break other systems)
- Impacts more than 3 components → Escalate (need full system review)
- Needed more context than Part 4 provides → Escalate (gap in implementation guidance)
- You're 2+ days blocked → Escalate (don't guess, ask)

### Documentation Flags

**If you notice**:
- Part 2 status is wrong (says ✅ but code is broken) → File bug, update doc
- Part 3 gap doesn't match reality anymore → Update/delete
- Part 4 guidance doesn't work → Test again, if still broken escalate
- Part 5 clarification question is answered elsewhere → Document answer, remove question
- Design intent conflicts with actual business need → Escalate to architect (paradigm reconsideration)

### System Flags

**If during implementation you discover**:
- Core component is broken (Part 2 says ✅ but isn't) → Bug report + urgent fix
- Gap is larger than estimated → Escalate priority
- Fixing one gap requires fixing 3 others first → Dependency chain escalation
- Security/compliance implications → Immediate escalation
- Regulatory requirement missing from paradigms → Architecture review needed

---

## Example: Using This Document for a Real Feature

### Scenario: Implementing Knowledge Injection (Phase 3)

**Developer Gets Assignment**: "Implement knowledge injection system"

**Step 1: Research in Document**
```
1. Read Part 1: Understand Push-Based Context paradigm
2. Read Part 2: See current state ("NOT IMPLEMENTED" status)
3. Read Part 3: Understand this is critical path blocker
4. Read Part 4: Find step-by-step breakdown (4 steps)
```

**Step 2: Check Blockers**
```
Part 5, Q1: "Does temporal reasoning system provide this?"
→ Clarification needed before starting full implementation
→ Can start with metadata framework while clarification pending
```

**Step 3: Plan Work**
```
Week 1: Build semantic metadata framework (Part 4, Step 1)
  - Design metadata schema (category, topics, dependencies, etc.)
  - Tag 20 existing knowledge chunks as test case
  - File PR for review

Week 2: Build dependency graph (Part 4, Step 2)
  - Traverse metadata, find dependencies
  - Build directed graph data structure
  - Implement transitive closure algorithm

(Pause for temporal reasoning clarification)

Week 3: Implement injection engine (Part 4, Step 3)
  - When task created, extract category/topics
  - Query metadata system
  - Compute token budget
  - Select top-N chunks by priority
```

**Step 4: During Implementation**
```
Day 2: Discover that metadata tagging existing chunks takes longer than expected
  → Document in Part 3 as new risk
  → Suggest automation (LLM to tag existing chunks)
  → Escalate for prioritization decision

Day 5: Temporal system clarification arrives
  → Update Part 5 with answer
  → Adjust Part 4 step 4 based on clarification
  → Continue implementation

Day 9: Test injection engine, working at 95%
  → Small bug in token budget calculation
  → Fix and re-test
  → Ready for code review
```

**Step 5: After Merging**
```
- Update Part 2: Knowledge Injection status from ❌ to ✅
- Document what was actually built vs. Part 4 plan
- Note any trade-offs made
- Update Part 3: Remove "Knowledge Injection" from critical gaps
- Commit with message: "Implement knowledge injection engine (Phase 3) - Closes #XXX"
```

---

## Summary

**Use This Document To**:
- Understand current system state (Part 2)
- Align new work with design principles (Part 1)
- Find implementation steps (Part 4)
- Identify blockers before you hit them (Part 3)
- Resolve questions (Part 5)

**Maintain This Document By**:
- Updating status as you work
- Adding new gaps when discovered
- Documenting clarifications received
- Preserving decision context
- Committing changes with git

**Escalate When**:
- Something violates paradigms
- You're blocked 2+ days
- Affects more than 3 components
- Has security/compliance implications
- You're unsure of correct approach

**Remember**: This is the source of truth. If it's wrong, update it. If it's unclear, ask for clarification. If you find it contradicts code, code wins (document is snapshot from Dec 23).

---

**Document Version**: 1.0
**Last Updated**: December 23, 2025
**Owner**: Human architect

