<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/README_ARCHITECTURE.md
PROCESSED: 2026-01-17T16:55:23.376912
NOTE: Original source file may no longer exist at this location.
-->

# Substrate Architecture Documentation

> **TAGS**: technical_architecture/architecture (1.00), state_management/implementation (0.70), operations/deployment (0.30)

> **TYPE**: ambiguous

# Substrate Architecture Documentation

**This folder contains the authoritative documentation for Substrate system architecture.**

Quick navigation:
- **New to the system?** → Start with [ARCHITECTURE_DEFINITIVE.md](./ARCHITECTURE_DEFINITIVE.md) (Part 1: System Purpose)
- **Implementing a feature?** → Jump to [ARCHITECTURE_DEFINITIVE.md Part 4](./ARCHITECTURE_DEFINITIVE.md#part-4-implementation-guidance-for-agents) (Implementation Guidance)
- **Need to understand how to use these docs?** → Read [ARCHITECTURE_WORKING_GUIDE.md](./ARCHITECTURE_WORKING_GUIDE.md)
- **Looking for clarifications on specific questions?** → Check [CLARIFICATIONS_LOG.md](./CLARIFICATIONS_LOG.md)
- **Confused by conflicting information?** → Reference [ARCHITECTURE_DEFINITIVE.md Part 2](./ARCHITECTURE_DEFINITIVE.md#part-2-actual-current-state-what-exists) (Actual Current State wins over old docs)

---

## The Three Core Documents

### 1. [ARCHITECTURE_DEFINITIVE.md](./ARCHITECTURE_DEFINITIVE.md)
**The Single Source of Truth**

This is the authoritative document for Substrate. It contains:

**Part 1: System Purpose & Design Intent**
- What Substrate actually is (task-driven agent orchestration platform)
- Why it exists (power HaiberDyn's AI companion platform)
- 5 inviolable design paradigms (Push-based context, Stability, Flawless memory, Governance, Reentrance)
- Business constraints that drive architecture

**Part 2: Actual Current State**
- Component-by-component status (✅ working, 🟡 partial, ❌ missing)
- File names and code locations
- Known risks and gaps for each component
- 70% complete breakdown

**Part 3: Gaps Between Design & Implementation**
- Critical path gaps (block product launch)
- Secondary gaps (can defer post-launch)
- Timeline impact for each gap

**Part 4: Implementation Guidance for Agents**
- Step-by-step breakdown for building missing pieces
- Knowledge injection implementation (Phase 3)
- Policy enforcement implementation (Phase 4)
- Reentrant checkpoints, context window tracking, task dependencies

**Part 5: Framework for Future Clarifications**
- How new insights are incorporated
- Clarifications still needed (C1-C4)
- Format for capturing clarifications

**Part 6: Agent-Consumable Distilled Version**
- 1-page summary of current state
- Critical gaps that block implementation
- Implementation priorities
- When to ask humans vs. proceed autonomously

**When to use it**: Always. This is the primary reference document.

**Authority**: Reviewed and approved by human architect. Supersedes all summary/overview documents.

**Update frequency**: After clarifications received or major implementations complete.

---

### 2. [ARCHITECTURE_WORKING_GUIDE.md](./ARCHITECTURE_WORKING_GUIDE.md)
**How to Use the Definitive Document**

This guide explains how to work effectively with ARCHITECTURE_DEFINITIVE.md:

**How to Use by Role**:
- For developers: Research → Check design → Find guidance → Implement → Update doc
- For agents: Starting questions → Check blockers → Find step-by-step → Implement → Update status
- For architects: Assess status → Understand philosophy → Prioritize work → Review extensions

**How to Update the Document**:
- When fixing broken code
- When implementing something from Part 4
- When discovering new gaps
- When user clarifies questions from Part 5

**Red Flags / When to Escalate**:
- Violates paradigm
- Blocks 2+ days
- Affects 3+ components
- Security/compliance implications
- Implementation differs from guidance

**Real-World Example**: Implementing knowledge injection in Phase 3 (step-by-step walkthrough)

**When to use it**: When unsure how to work with ARCHITECTURE_DEFINITIVE.md. Every developer should read this once.

---

### 3. [CLARIFICATIONS_LOG.md](./CLARIFICATIONS_LOG.md)
**Track All Clarifications and Insights**

This log preserves all clarifications as they emerge:

**Pending Clarifications (Waiting for User)**:
- C1: Temporal reasoning integration (does it provide knowledge injection?)
- C2: Agent queue switching behavior (fully coded or partially designed?)
- C3: Knowledge injection architecture (deterministic vs. LLM-driven vs. hybrid?)
- C4: Archive tier priority (build now or defer post-launch?)

**Clarifications Received (Documented Answers)**:
- R1: System purpose and task design (tasks are control interface for superintelligent agents)
- R2: Documentation priority (technical details, not summaries)
- R3: Non-destructive code recovery (use versioning, no overwrites)

**Emergent Insights (Learning as We Go)**:
- I1: Knowledge injection is broader than assumed (needs metadata, graph, budget, staleness, ranking)
- I2: Policy enforcement requires three layers (evaluation, resolution, reinjection)
- I3: Temporal and knowledge injection may converge

**Decision Log (Decisions Made)**:
- D1: Definitive doc as source of truth
- D2: Knowledge injection in Phase 3 (critical path)
- D3: Policy enforcement in Phase 4 (critical path)

**When to use it**: Before implementing, check if your feature has pending clarifications. When you need to make assumptions, document them here for human review.

---

## How to Navigate Conflicting Information

**If you find conflicting information**:

1. Check authority order:
   ```
   ARCHITECTURE_DEFINITIVE.md Part 2 (Actual State)
      > CLARIFICATIONS_LOG.md (Recent clarifications)
      > ARCHITECTURE_WORKING_GUIDE.md (Guidance)
      > v3/ docs (older, may be outdated)
      > Other documentation (for context only)
   ```

2. If something in Part 2 contradicts old v3/ docs:
   - Part 2 is correct (analyzed actual code)
   - v3/ docs are outdated
   - Update v3 docs to note they're historical reference only

3. If CLARIFICATIONS_LOG contradicts ARCHITECTURE_DEFINITIVE Part 2:
   - Check the date on clarification
   - If recent, Part 2 may need update
   - Flag for human review if timeline unclear

4. If you're unsure: Ask human rather than guessing.

---

## Common Questions

### "I'm new to the system, where do I start?"

1. Read [ARCHITECTURE_DEFINITIVE.md Part 1](./ARCHITECTURE_DEFINITIVE.md#part-1-system-purpose--design-intent) (System Purpose & Design Intent) - 5 minutes
2. Skim [Part 2](./ARCHITECTURE_DEFINITIVE.md#part-2-actual-current-state-what-exists) (Actual Current State) to see what exists - 10 minutes
3. Find the component you care about and check its status - 5 minutes
4. Read [ARCHITECTURE_WORKING_GUIDE.md](./ARCHITECTURE_WORKING_GUIDE.md) to understand how to work with the docs - 5 minutes
5. You're now ready to work

**Total time**: ~25 minutes

---

### "I need to implement a feature but not sure how"

1. Find the feature in [ARCHITECTURE_DEFINITIVE.md Part 4](./ARCHITECTURE_DEFINITIVE.md#part-4-implementation-guidance-for-agents) (Implementation Guidance)
2. Follow the step-by-step breakdown provided
3. Check [CLARIFICATIONS_LOG.md](./CLARIFICATIONS_LOG.md) for any pending questions related to your feature
4. If blocked: Check "Red Flags" in WORKING_GUIDE.md to see if you should escalate
5. Implement following the steps, documenting assumptions
6. After implementing: Update Part 2 of ARCHITECTURE_DEFINITIVE.md with new status

---

### "Is this component working or broken?"

Check [ARCHITECTURE_DEFINITIVE.md Part 2](./ARCHITECTURE_DEFINITIVE.md#part-2-actual-current-state-what-exists) for component name:
- ✅ = Working, production-ready
- 🟡 = Partially working, gaps or risks noted
- ❌ = Not implemented

If status contradicts what you see in code, file a bug and update Part 2.

---

### "What are the design principles I need to follow?"

Read [ARCHITECTURE_DEFINITIVE.md Part 1](./ARCHITECTURE_DEFINITIVE.md#paradigm-1-push-based-context-not-pull) - The 5 paradigms:
1. Push-Based Context (not pull)
2. Stability Over Speed
3. Flawless Memory Over Perfect Logic
4. Governance as Structure
5. Reentrant, Pausable Execution

If your implementation violates any of these, escalate to human architect.

---

### "A clarification I have isn't in the log yet"

Check CLARIFICATIONS_LOG.md:
- Is it in Pending Clarifications (C1-C4)? If so, it's being worked on.
- Is it marked as a new clarification needed? Add it to Pending section and tag for human review.
- Remember: Agents shouldn't guess on unclear architectural points. Better to ask.

---

### "The docs are wrong / outdated"

1. Check when it was written (ARCHITECTURE_DEFINITIVE.md is Dec 23, v3/ docs older)
2. If old v3/ docs conflict with current state:
   - ARCHITECTURE_DEFINITIVE Part 2 is source of truth
   - Update v3 docs with note: "See ARCHITECTURE_DEFINITIVE.md Part 2 for current state"
3. If ARCHITECTURE_DEFINITIVE Part 2 conflicts with actual code:
   - Code is correct, documentation is wrong
   - File bug: "ARCHITECTURE_DEFINITIVE.md Part 2 [component name] is inaccurate"
   - Include what code actually does vs. what doc says
4. Commit corrections with git

---

## Documentation Structure (Folder Layout)

```
HaiberDyn/Substrate/docs/
├── README_ARCHITECTURE.md          (This file - navigation guide)
├── ARCHITECTURE_DEFINITIVE.md      (Source of truth - 6 parts, ~1000 lines)
├── ARCHITECTURE_WORKING_GUIDE.md   (How to use definitive doc - ~400 lines)
├── CLARIFICATIONS_LOG.md           (Track clarifications & insights - living document)
│
├── v3/                             (Older architectural docs - historical reference)
│   ├── VISION_AND_BUSINESS_CONTEXT.md
│   ├── ARCHITECTURE_PHILOSOPHY_AND_PARADIGMS.md
│   ├── CURRENT_ARCHITECTURE_INVENTORY.md
│   └── ... (other phase docs)
│
└── (Component-specific docs - created as needed)
```

**Key Change**: Previously scattered documentation across many files. Now:
- `ARCHITECTURE_DEFINITIVE.md` is primary reference (updated regularly)
- `v3/` docs are historical (read for understanding, don't use for current state)
- `CLARIFICATIONS_LOG.md` is living document (updated as clarifications emerge)

---

## For Agents Implementing Code

**You should know**:
- [ARCHITECTURE_DEFINITIVE.md Part 6](./ARCHITECTURE_DEFINITIVE.md#part-6-agent-consumable-distilled-version) is your 1-page cheat sheet (start here)
- When you hit a blocker, check red flags in WORKING_GUIDE.md (escalate vs. proceed)
- When you need implementation steps, go to Part 4 of DEFINITIVE.md
- When you need design principles, go to Part 1 of DEFINITIVE.md
- When unsure, ask human rather than guessing

**You should NOT**:
- Modify design paradigms without architect approval
- Guess on architectural decisions
- Build something that violates Part 1 principles
- Make assumptions about what "70% complete" means (read Part 2)
- Assume old v3/ docs are current (use DEFINITIVE instead)

---

## Version History

**Version 1.0 - December 23, 2025**
- Created ARCHITECTURE_DEFINITIVE.md (6 parts, comprehensive state)
- Created ARCHITECTURE_WORKING_GUIDE.md (usage guide)
- Created CLARIFICATIONS_LOG.md (clarification tracking)
- Created README_ARCHITECTURE.md (this file)
- **Status**: Ready for use by developers and agents

**Future versions**:
- 1.1: After Phase 3 (knowledge injection implemented)
- 1.2: After Phase 4 (policy enforcement implemented)
- 2.0: After Phase 5 (distributed operations)

---

## Getting Help

**If you're confused about**:
- System architecture → Read Part 1 of ARCHITECTURE_DEFINITIVE.md
- Current state → Read Part 2 of ARCHITECTURE_DEFINITIVE.md
- How to implement something → Read Part 4 of ARCHITECTURE_DEFINITIVE.md
- How to use these docs → Read ARCHITECTURE_WORKING_GUIDE.md
- What's been clarified → Read CLARIFICATIONS_LOG.md

**If none of those help**:
- Check CLARIFICATIONS_LOG.md to see if it's a pending question
- If not documented yet, it's a gap worth surfacing

**To report errors**:
1. Check if it's a known gap (Part 3 of ARCHITECTURE_DEFINITIVE.md)
2. Check if it's listed as pending clarification (CLARIFICATIONS_LOG.md)
3. If neither, file bug with specific:
   - What the documentation says
   - What the actual code/behavior is
   - Where the conflict is

---

**Document Owner**: Human architect
**Last Updated**: December 23, 2025
**Format**: Living documentation (evolves as understanding improves)
**Authority**: ARCHITECTURE_DEFINITIVE.md supersedes all other architectural documentation

