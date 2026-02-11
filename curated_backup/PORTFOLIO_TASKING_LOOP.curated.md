<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/PORTFOLIO_TASKING_LOOP.md
PROCESSED: 2026-01-17T04:30:18.472218
NOTE: Original source file may no longer exist at this location.
-->

# Portfolio Tasking & Execution Loop

> **TAGS**: business_vision/implementation (1.00), technical_architecture/architecture (0.20), operations/governance (0.40)

> **TYPE**: detail

# Portfolio Tasking & Execution Loop
**Status:** Extracted from MASTER_PLAN.md for cleanup & iteration  
**Date:** December 19, 2025  
**Purpose:** Reference for build execution phases, gates, and metrics (not strategic content)

---

## PART 4D: THE BUILD EXECUTION (What GPT-4o Does)

### Once BUILD_READY.md is approved, GPT-4o executes in order:

**For each of 3 products:**

1. **Phase 1: Infrastructure** (if first product)
   - Build shared Discord bot (if not done)
   - Build shared MCP queue (if not done)
   - Build telemetry system (if not done)

2. **Phase 2: Product-Specific Implementation**
   - For each TODO in PRODUCT_SPEC, create code
   - Write tests for each TODO
   - Integrate with Discord bot
   - Integrate with MCP queue

3. **Phase 3: End-to-End Testing**
   - Create 5 test scenarios
   - Run each end-to-end
   - Verify Discord posts work
   - Verify telemetry logs
   - Verify payment flow works (mock)

4. **Phase 4: Beta & Launch**
   - Invite 3 beta customers
   - Monitor telemetry
   - Iterate on feedback
   - Launch publicly

---

## PART 4E: SUCCESS CRITERIA (Product-Specific)

**For each MVP, success = all of these:**

At end of Phase 0 (Planning):
- ✅ BUSINESS_PORTFOLIO.md complete (all 9 evaluated)
- ✅ PHASE_1_SELECTION.md approved (top 3 picked)
- ✅ 3x PRODUCT_SPEC_[1-3].md complete and locked
- ✅ BUILD_READY.md approved

At end of Phase 1 (Build):
- ✅ Infrastructure running (Discord + MCP + telemetry)
- ✅ 3 products buildable (all TODOs clear)
- ✅ Zero ambiguity (GPT-4o never asks clarifying questions)

At end of Phase 2 (Beta):
- ✅ All 3 products live
- ✅ 3 beta customers per product
- ✅ Feedback integrated
- ✅ 1 product ready for paid launch

At end of Phase 3 (Revenue):
- ✅ At least 1 product generating revenue
- ✅ First $500 payment received
- ✅ Recurring revenue model proven
- ✅ Telemetry shows which product winning

---

## PART 5: DECISION GATES (The Plan References These)

### Gate 1: Business Portfolio Locked
**What:** All 9 businesses evaluated, scored, ranked
**Owner:** David + Haiku analysis
**Output:** BUSINESS_PORTFOLIO.md (locked)
**Timeline:** This week
**Blocker if missing:** Can't start building

### Gate 2: Phase 1 MVPs Selected (Top 3)
**What:** Pick 3 businesses to build in parallel
**Criteria:** Fastest to revenue + highest automation
**Output:** PHASE_1_SELECTION.md (locked)
**Timeline:** After Gate 1
**Blocker if missing:** Can't prioritize builds

### Gate 3: Discord Infrastructure Designed
**What:** Exact spec for Discord bot, MCP, telemetry
**Output:** INFRASTRUCTURE_SPEC.md (locked)
**Timeline:** After Gate 2
**Blocker if missing:** Can't build without ambiguity

### Gate 4: Product Specs Finalized (for Phase 1)
**What:** For each of 3 MVPs: exact task flow, agent behavior
**Output:** PRODUCT_SPEC_1.md, PRODUCT_SPEC_2.md, PRODUCT_SPEC_3.md (locked)
**Timeline:** After Gate 3
**Blocker if missing:** Agent doesn't know what to do

### Gate 5: Build Approved
**What:** David signs off: "Build these 3, in this order, with this infrastructure"
**Timeline:** After Gate 4
**Output:** BUILD_READY.md (locked)
**Then:** GPT-4o starts building

---

## PART 6: BUILD PHASES

### Phase 0 (This week): Planning & Gating
- Evaluate all 9 businesses
- Lock portfolio
- Select top 3
- Design infrastructure
- Write specs
- Gate 5 approval

### Phase 1 (Week 2-3): Build Infrastructure
- Discord bot skeleton
- MCP task queue
- Telemetry system
- Test with dummy tasks
- Deliverable: Infrastructure working, ready for products

### Phase 2 (Week 4-6): Build 3 MVPs in Parallel
- Product 1: Full flow (agent, Discord, payment)
- Product 2: Full flow
- Product 3: Full flow
- Test with 5-10 customer per product
- Deliverable: 3 products live, generating data

### Phase 3 (Week 7+): Optimize & Scale Winners
- Track: Which product is winning?
- Fund: If >$500/mo → expand features
- Kill: If no traction → zero out
- Build: Scale winning product with parallel agents

---

## PART 7: SUCCESS METRICS (How We Know We're Winning)

**By end of Phase 1 (Week 3):**
- ✅ Discord infrastructure working
- ✅ 3 MVPs live
- ✅ Zero manual copy-paste by David
- ✅ All tasks logged (telemetry flowing)
- ✅ $0 infrastructure cost

**By end of Phase 2 (Week 6):**
- ✅ At least 1 product generating revenue (target: $500+)
- ✅ First customers acquired without David involvement
- ✅ Recurring revenue (at least 1 subscription)
- ✅ Telemetry shows which product is winning
- ✅ David has spent <20 hours total

**By end of Phase 3 (Week 12):**
- ✅ 2+ products generating $500+/month each
- ✅ Total recurring revenue: $1000+/month
- ✅ Runway extended: No longer burning down
- ✅ Portfolio optimization data: Know what works
- ✅ Infrastructure proven: Ready for scaling

---

## PART 8: HOW THIS BEATS DRIFT

**The system prevents drift by:**

1. **One master document** (MASTER_PLAN.md)
   - Everything in one place
   - I reference it constantly
   - No scattered decisions

2. **Gating checks** (5 gates before build)
   - Each gate is a locked decision
   - Can't drift past a gate without approval
   - Clear "where are we?" at all times

3. **Portfolio approach** (not single bet)
   - If design drifts on Product 1, Products 2-3 still move forward
   - Diversity prevents total loss
   - If one product fails, portfolio survives

4. **Infrastructure first** (not products first)
   - Build Discord bot once
   - All 9 products use same infrastructure
   - Change infrastructure once, affects all 9
   - Prevents rework

5. **Telemetry everywhere** (what gets measured gets managed)
   - Every task logged
   - Every product tracked
   - Revenue per product visible
   - Can't hide drift (data shows it)

---

## NEXT IMMEDIATE ACTIONS

**To continue from here:**

1. **Evaluate the 9 businesses:**
   - Light market research (1-2 hours total)
   - Fill out evaluation matrix
   - Score each on: TAM, time to revenue, automation potential

2. **Select top 3 for Phase 1:**
   - Must meet all 5 criteria
   - Likely: AI Assessment, Discord Bot, and one of (RPG Optimizer, Clone Interviewer)

3. **Lock all gates 1-2:**
   - BUSINESS_PORTFOLIO.md (all 9, scored)
   - PHASE_1_SELECTION.md (top 3, approved)

4. **Then:** Design infrastructure (Gate 3)

**Timeline:** This should take 2-4 hours to complete Gates 1-2, then we're ready for infrastructure design.

---

## HOW TO CONTINUE IN NEXT SESSION

Paste this into chat:
```
Read /HaiberDyn_Docs/MASTER_PLAN.md

Then tell me: What phase are we in? Where are we in the gating process?
```

That's it. I'll know exactly where we are, zero drift.

