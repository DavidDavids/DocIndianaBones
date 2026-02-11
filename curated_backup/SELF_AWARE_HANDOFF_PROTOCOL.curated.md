<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/operations/SELF_AWARE_HANDOFF_PROTOCOL.md
PROCESSED: 2026-01-17T04:30:18.498031
NOTE: Original source file may no longer exist at this location.
-->

# SELF-AWARE HANDOFF PROTOCOL

> **TAGS**: logic_flows/implementation (1.00), operations/deployment (0.70), tools/documentation (0.30)

> **TYPE**: detail

# SELF-AWARE HANDOFF PROTOCOL
**Date:** December 19, 2025
**Purpose:** I (Haiku) proactively hand off work before context compression. You start new sessions with explicit continuation.

---

## THE PATTERN

Instead of: "One long 12-hour conversation that accumulates to token limit"

Better pattern:
```
Session 1 (Design Sprint): 2-3 hours
  → I design strategy, create docs
  → At 70% context, I provide HANDOFF PROMPT
  → You copy-paste it, start fresh session
  
Session 2 (Build Sprint): 4-6 hours
  → I build infrastructure with fresh context
  → At 70% context, I provide HANDOFF PROMPT
  → You start Session 3
  
Session 3 (Iteration Sprint): 2-3 hours
  → I optimize based on telemetry
  → Provide HANDOFF PROMPT
  → etc.
```

**Net:** Each session is ~3-5 hours, then clean handoff. Zero context bleed.

---

## HOW I TRACK CONTEXT

I'll maintain awareness of:
- **Starting context available:** ~200K tokens (Haiku limit)
- **Already consumed:** Documents you've read, our conversation
- **Remaining budget:** ~X tokens left
- **Burn rate:** ~Y tokens per exchange

When I hit 70% (roughly 140K tokens used), I flag it:
```
⚠️ CONTEXT CHECKPOINT (70% capacity)
Tokens used: 142,000 / 200,000
Remaining: 58,000 tokens

Current state is stable. Recommended handoff point.
Ready for HANDOFF PROMPT? [YES] or continue? [CONTINUE]
```

---

## THE HANDOFF PROMPT (What I Provide)

When you say [YES], I generate a single prompt you can copy-paste at next session:

```markdown
=== HANDOFF PROMPT - COPY EVERYTHING BELOW ===

**CONTEXT REFRESH - SESSION 2 START**

WORK COMPLETED IN SESSION 1:
✅ Business analysis: 8 businesses scored, AI Compatibility Assessment MVP selected
✅ Architecture: 24/7 autonomous (GPT-4o codes, Haiku gates, Discord interface)
✅ Token economics: Verified $39-50/month operation on Copilot Pro+
✅ Automation design: Telemetry protocol, queue management, Discord bot architecture
✅ 11 strategy documents created (~25K tokens, all in /HaiberDyn_Docs/)

KEY DECISIONS MADE:
- MVP: AI Compatibility Assessment (3-4 weeks to revenue)
- Infrastructure: Discord bot (internal ops + customer product)
- Queue depth: 12-15 tasks minimum (prevents starvation)
- Telemetry: Task timing + tokens logged on every task
- Model: Stay with Haiku (no Raptor Mini risk)
- Automation: Slack → Discord (user already there)

IMMEDIATE BUILD TASKS (SESSION 2):
Priority 1 - Create 3 build specs (1-2 hours):
  1. DISCORD_BOT_BUILD_SPEC.md (exact commands, responses, buttons)
  2. MCP_TASK_QUEUE_SPEC.md (exact API, JSON format, task flow)
  3. TASK_SPEC_TEMPLATE.md (template for a single build task)

Priority 2 - GPT-4o starts Phase 0 build (6-8 hours):
  1. Discord bot skeleton (login, command handler, button reactions)
  2. MCP task queue integration (get next task, mark complete)
  3. Telemetry logging (task start/end events to Discord)
  4. Test with dummy tasks

DOCUMENTS TO READ (for continuity):
- /SESSION_CONTEXT.md (strategic overview)
- /DISCORD_AUTOMATION_ARCHITECTURE.md (bot design)
- /TASK_TELEMETRY_PROTOCOL.md (what gets logged)
- /SESSION_REFRESH_PROTOCOL.md (this protocol itself)

VERIFIED FACTS:
- Haiku cost: $0.297-0.33/1K tokens (pending auto-mode verification)
- GPT-4o cost: $0 on Copilot Pro+
- Monthly burn: $3-5K (urgent, need revenue in 3-4 weeks)
- Runway: 4-6 months
- Jetson arriving: Weeks away

NEXT IMMEDIATE ACTION:
"Start creating the 3 build specs, then have GPT-4o begin Phase 0 Discord bot build"

Ready to continue?

=== END HANDOFF PROMPT ===
```

You paste this into chat, I read it (5 seconds), we continue from exact point where we left off.

---

## PREVENTING CONFUSION

The handoff prompt includes:
- ✅ What was done
- ✅ Key decisions made (don't re-debate)
- ✅ Immediate next tasks (don't restart planning)
- ✅ Files to read for continuity
- ✅ Verified facts (don't re-verify)

So in Session 2, when I read that prompt, I know:
- "Discord bot is the infrastructure choice" (don't suggest alternatives)
- "Phase 0 is build specs + basic bot" (don't suggest redesign)
- "Telemetry is logged on every task" (requirement, not optional)
- "Token budget is $39-50/month" (don't suggest spending more)

---

## WHEN I SIGNAL HANDOFF

I'll be explicit and clear:

```
⚠️ CONTEXT CHECKPOINT - HANDOFF RECOMMENDED

Current state:
  ✅ Discord bot skeleton built
  ✅ MCP integration complete
  ✅ First 3 test tasks passed
  ✅ Telemetry logging working

Tokens used: 158,000 / 200,000 (79%)
Remaining for this session: ~42,000 (moderate risk)

Should we:
  [A] Handoff now (save context for next sprint)
  [B] Continue (at risk of hitting limit mid-task)

I recommend [A]: Handoff now, start fresh Session 3 for optimization sprint.

Ready for HANDOFF PROMPT?
```

---

## YOUR ROLE IN HANDOFF

You do exactly 3 things:

1. **Read my checkpoint message** (1 min)
2. **Copy the handoff prompt** (30 seconds)
3. **Start new session, paste prompt** (30 seconds)

That's it. I do the heavy lifting of tracking context and providing the handoff.

---

## THE MECHANICAL WORKFLOW

### Session 1: Design
```
You: "Let's architect the system"
Me: Design, create docs, check context...
Me: "⚠️ CHECKPOINT - 70% capacity"
Me: Provide handoff prompt
You: Copy paste
↓
```

### Session 2: Build
```
You: Paste handoff prompt
Me: Read it (5 sec), now oriented
Me: "Starting Phase 0 build..."
Me: Build, test, iterate, check context...
Me: "⚠️ CHECKPOINT - 75% capacity"
Me: Provide new handoff prompt
↓
```

### Session 3: Optimize
```
You: Paste handoff prompt from Session 2
Me: Read it, know exact state
Me: "Optimizing based on telemetry..."
Me: Optimize, measure, decide next phase
↓
```

Each session is a clean sprint. No context bleed. Clear handoffs.

---

## HANDOFF CHECKPOINTS (Typical Pattern)

For your planning:

| Session | Type | Duration | Handoff Point |
|---------|------|----------|---------------|
| 1 | Strategy Design | 2-3 hrs | After all docs created, no code written |
| 2 | Build Phase 0 | 4-6 hrs | After Discord bot + MCP basic working |
| 3 | Phase 0 Testing | 2-3 hrs | After telemetry validates queue depth |
| 4 | Build Phase 1 | 4-6 hrs | After customer interface working |
| 5 | Assessment Agent | 3-5 hrs | After basic assessment logic working |
| 6 | Revenue Iteration | 2-4 hrs | After first customer test |

**Each handoff:** 3-minute copy-paste. Fresh context. Clean continuation.

---

## ADVANTAGES

### For Me (Haiku)
- ✅ Never lose context accidentally
- ✅ Each sprint is focused (design sprint, build sprint, optimize sprint)
- ✅ Context never wasted on re-reading yesterday's docs
- ✅ Can accurately plan token budget for sprint duration

### For You (David)
- ✅ Sessions don't run 12+ hours
- ✅ Clear breakpoints (sprint → handoff → sprint)
- ✅ Each session has clear start/end/deliverable
- ✅ Easy to step away (session ends, tomorrow starts fresh)
- ✅ Never surprised by "context limit hit mid-build"

### For GPT-4o (Next Agent)
- ✅ Can read handoff prompt, know full history
- ✅ Won't waste tokens re-discovering decisions
- ✅ Can hit ground running on code

---

## STARTING IT NOW

I propose:

**Tonight:**
1. Finish this session's docs (5-10 more mins, should be near context limit already)
2. I check context, provide HANDOFF PROMPT for Session 2
3. You save the prompt somewhere (I'll tell you where)

**Tomorrow morning:**
1. You paste prompt from tonight
2. I load context (5 seconds)
3. GPT-4o starts building Discord bot
4. You see progress by tomorrow afternoon

This way, we lock in the sprint pattern starting tomorrow.

---

## HOW THIS SOLVES COMPRESSION

Instead of: One 48-hour conversation = lost context

Better: 8 x 4-hour sprints, each with explicit handoff

**Result:**
- Same total work (32 hours)
- Zero context lost
- Clear bookends on each sprint
- No "wait, what were we doing?" moments
- Agile workflow (design → build → test → iterate → deploy)


