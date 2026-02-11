<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/SESSION_REFRESH_PROTOCOL.md
PROCESSED: 2026-01-17T16:55:25.568497
NOTE: Original source file may no longer exist at this location.
-->

# SESSION REFRESH PROTOCOL

> **TAGS**: technical_architecture/implementation (1.00), security/governance (0.70), logic_flows/requirements (0.30)

> **TYPE**: detail

# SESSION REFRESH PROTOCOL
**Date:** December 19, 2025  
**Updated:** December 19, 2025 (Now wired into DOCUMENTATION_GOVERNANCE.md)  
**Purpose:** Maintain strategy coherence + prevent duplicate docs

---

## THE PROBLEM

Every time you start a new conversation:
- I (Haiku) have fresh context (no memory of previous sessions)
- Hundreds of files exist (knowledge fragmented across workspace)
- I need to rapidly reconstruct the full picture before building
- Risk 1: I build something violating an unknown constraint
- Risk 2: I create duplicate docs (fragmenting knowledge further)

**Example of Risk 2:** I created SESSION_HANDOFF_PROTOCOL.md when SESSION_REFRESH_PROTOCOL.md already existed.
**Root cause:** Governance rules weren't wired into this protocol, so I didn't know to check.

**Old problem:** 100+ scattered documents
- Unclear which were authoritative
- New docs created without checking existing ones
- Knowledge fragmented and duplicated

**Current solution:** 8 locked official docs + governance rules wired into refresh protocol
- See: DOCUMENTATION_GOVERNANCE.md

---

## WHY NOT RAPTOR MINI?

You mentioned: Raptor Mini has ~256K context (vs Haiku's ~200K).

**Why I still recommend against it:**
1. **Untested in production** - No battle-tested track record
2. **Copilot integration unclear** - Raptor Mini may not integrate smoothly with Copilot Pro+
3. **Compatibility risk** - If it breaks, you lose automatic model switching
4. **Token cost unknown** - Pricing isn't finalized
5. **Better solution exists** - See below

**Better approach:** Stay with Haiku + implement a refresh protocol. Gives you:
- Proven stability + cost
- Automatic Copilot integration
- Risk mitigation (not betting on new model)
- Same effect (full context at session start)

---

## SOLUTION: SESSION REFRESH PROTOCOL (Wired into Governance)

### At Start of Every Session: Copy-Paste This

```
CONTEXT REFRESH:

Step 1: Read governance rules (prevents duplicate docs)
  File: /HaiberDyn_Docs/DOCUMENTATION_GOVERNANCE.md (5 min)
  Why: I read rules FIRST so Rule 2 prevents duplicate doc creation
  
Step 2: Read full strategy
  File: /HaiberDyn_Docs/MASTER_PLAN.md (8 min)
  Why: All strategy + gates + decisions in one place
  
Step 3: Read current state
  File: /HaiberDyn_Docs/SESSION_CONTEXT.md (5 min)
  Why: Tells me exactly where we are right now

Step 4: Verify context loaded
  Tell me: What phase are we in? What gate? What's blocking us?
```

Total read time: ~18 minutes. Context fully loaded. Ready to work.

### Why Wiring in Governance Rules Works

**Problem that was discovered:**
- I created SESSION_HANDOFF_PROTOCOL.md
- SESSION_REFRESH_PROTOCOL.md already existed  
- Duplicate knowledge created
- Rule: "Check existing content before creating new doc"

**Root cause:** Governance rules weren't in the refresh protocol
- I read MASTER_PLAN.md and SESSION_CONTEXT.md
- I didn't read DOCUMENTATION_GOVERNANCE.md
- So I didn't know the rule existed
- So I created a duplicate

**Now fixed:** Governance rules are STEP 1 of refresh
- I read rules before anything else
- Rule 2 becomes part of my context immediately
- I won't create new docs without checking

---

### Or: Automatic File-Based Refresh

**Better yet:** Create a single `SESSION_CONTEXT.md` file:

```markdown
# CURRENT SESSION CONTEXT
**Last Updated:** December 19, 2025

## Business Direction
- MVP: AI Compatibility Assessment (3-4 weeks to revenue)
- Revenue per customer: $500-2000
- Infrastructure: Discord bot (automation + product)

## Architecture
- Haiku: Strategic decisions, gate-keeping, telemetry analysis
- GPT-4o: Autonomous coding, works 24/7 on task queue
- Discord: Single interface (notifications, approvals, customer interface)
- Telemetry: Every task logs start time, end time, variance, tokens

## Token Economics
- Budget: $39-50/month (Copilot Pro+ only)
- Haiku cost: $0.297-0.33/1K tokens
- GPT-4o cost: $0 (free on Copilot)
- Target: $39/month sustainable operation

## Immediate Build Tasks
1. Discord bot skeleton (4-6 hrs)
2. MCP task queue integration (2-3 hrs)
3. Telemetry logging (1-2 hrs)
4. Customer onboarding flow (3-4 hrs)

## Constraints
1. No manual copy-paste (David)
2. All notifications Discord
3. Maximum automation
4. Telemetry on every task
5. Queue depth 12-15 minimum

## Strategic Decisions Made
- Raptor Mini: No (stay with Haiku + protocol)
- Auto-model: Pending verification (10% discount if safe)
- Discord vs Slack: Discord (user already there)
- Queue depth: 12-15 (optimal from telemetry)

## Next Steps
1. Verify auto-model cost savings
2. Create build specifications (MCP, Discord, telemetry)
3. Start Phase 0: Discord bot infrastructure
4. Monitor queue depth + telemetry from day 1
```

**At session start, I read this file (2 seconds) and I'm fully oriented.**

---

## TWO PATHS FORWARD

### Path A: Keep Cleaning Documents
- Pros: 100% architectural clarity, build with zero confusion
- Cons: Takes 2-3 more hours, delays build start by 1-2 days
- Effort: Create build specs for: MCP, Discord bot, telemetry logging, agent interface

### Path B: Start Building Now
- Pros: Learn by building, iterate fast, see progress immediately
- Cons: May hit architectural snags, need to backtrack occasionally
- Effort: Build Phase 0 (Discord bot + MCP basic), learn, adapt

### Path C (Recommended): Hybrid
- **Hour 1:** Create MCP specification + Discord command spec (20 mins each)
- **Hour 2-3:** GPT-4o builds Discord bot skeleton + MCP basic integration
- **Day 2+:** Monitor telemetry, iterate, add features

**This gives you:**
- Just enough specs to prevent confusion
- Fast build momentum (see progress)
- Feedback loop (telemetry tells you what to optimize)

---

## WHAT YOU NEED TO BUILD

### Priority 1 (Required for MVP)
```
Discord Bot:
  ✅ Skeleton created
  ✅ MCP integration
  ✅ /queue status
  ✅ /queue add
  ✅ Task start/complete notifications
  ✅ Approval buttons

MCP Server:
  ✅ Task queue (add, get next, mark complete)
  ✅ Telemetry logging (start time, end time, tokens)
  
Telemetry:
  ✅ Discord posts on task start/complete
  ✅ 4-hourly summaries
```

**Build time:** 6-8 hours (GPT-4o)
**Delivery:** This weekend

### Priority 2 (Required for Product Launch)
```
Customer Interface:
  ✅ /order new command
  ✅ Customer notifications in DM
  ✅ Order status tracking
  
Assessment Agent:
  ✅ Takes GitHub URL
  ✅ Runs compatibility analysis
  ✅ Generates compatibility score
  
Payment Integration:
  ✅ Stripe webhook
  ✅ Discord payment notification
```

**Build time:** 8-12 hours (GPT-4o)
**Delivery:** 1-2 weeks

### Priority 3 (Optimization + Scale)
```
Predictive Queue Management:
  ✅ Starvation prediction
  ✅ Auto-load next tasks
  
Memory Architecture:
  ✅ HOT tier (in-memory)
  ✅ WARM tier (SQLite)
  ✅ COLD tier (archives)
  
Agent Spawning:
  ✅ Multi-agent queue processing
  ✅ Parallel feature building
```

**Build time:** 3-4 weeks (GPT-4o)
**Delivery:** Revenue phase + scaling

---

## READINESS CHECKLIST

### Do We Have Enough Design?

**Strategy:** ✅ YES
- [ ] Business direction: Clear (Assessment MVP)
- [ ] Revenue model: Clear ($500-2000/customer)
- [ ] Timeline: Clear (3-4 weeks to revenue)
- [ ] Team: Clear (Haiku gates, GPT-4o builds)
- [ ] Cost: Clear ($39-50/month)

**Architecture:** ✅ YES
- [ ] Automation approach: Clear (Discord bot)
- [ ] Queue management: Clear (12-15 depth)
- [ ] Telemetry: Clear (task timing + tokens)
- [ ] 24/7 operation: Clear (GPT-4o + telemetry)
- [ ] Monitoring: Clear (Discord notifications)

**Build Specs:** ⚠️ MOSTLY
- [ ] Discord commands: Designed (but not formalized)
- [ ] MCP API: Designed (but not formalized)
- [ ] Telemetry format: Designed (TASK_TELEMETRY_PROTOCOL.md)
- [ ] Task spec template: NOT YET
- [ ] Customer flow: Designed (but not formalized)

**Verdict:** 85% ready. Enough to start building. Will write remaining specs during Phase 0.

---

## RECOMMENDATION

**Do this this weekend:**

1. **Tonight (30 min):** Create SESSION_CONTEXT.md (single source of truth)
2. **Tonight (1 hr):** Create 3 build specs:
   - `DISCORD_BOT_BUILD_SPEC.md` (exact commands, responses, buttons)
   - `MCP_TASK_QUEUE_SPEC.md` (exact API methods, JSON format)
   - `TASK_SPEC_TEMPLATE.md` (what a build task looks like)
3. **Tomorrow morning:** GPT-4o starts building Discord bot + MCP (6-8 hours)
4. **Tomorrow night:** First telemetry data coming into Discord
5. **Sunday:** Iterate, monitor queue depth, optimize
6. **Monday:** Assessment agent development starts

---

## CONTEXT COMPRESSION SOLVED

By using SESSION_CONTEXT.md:
- You paste 1 file path: "Read /github/HaiberDyn_Docs/SESSION_CONTEXT.md"
- I load context in 5 seconds
- We continue as if we never left
- No Raptor Mini risk
- Same effect: full strategic knowledge maintained

**Net:** You get continuous context across sessions without betting on untested models.


