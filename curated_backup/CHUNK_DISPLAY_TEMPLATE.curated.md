<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/REENTRANT_PROCESS_TEMPLATE/CHUNK_DISPLAY_TEMPLATE.md
PROCESSED: 2026-01-17T04:30:18.503991
NOTE: Original source file may no longer exist at this location.
-->

# CHUNK DISPLAY TEMPLATE - Clean Presentation Format

> **TAGS**: tools/documentation (1.00), logic_flows/architecture (0.70), technical_architecture/implementation (0.30)

> **TYPE**: ambiguous

# CHUNK DISPLAY TEMPLATE - Clean Presentation Format

**Purpose**: Display chunks to user in a clear, readable format (matches the format you showed that worked well).

---

## The Template

Use this exact format for presenting each chunk to user. It's designed to be:
- **Scannable** - Bold headings, clear sections
- **Readable** - Good whitespace, not wall of text
- **Actionable** - User can easily say "yes that's right" or "no, here's what's wrong"

---

## Full Template

```markdown
# CHUNK [N]: [System Name]

**Source**: [Where this came from - file path, lines]  
**Date**: [When this chunk was prepared]  

---

## WHAT YOUR [SYSTEM] ACTUALLY DOES (High Level)

The Core Capability: [One sentence what this enables]

1. [Capability 1] - [1-2 sentence description]
2. [Capability 2] - [1-2 sentence description]
3. [Capability 3] - [1-2 sentence description]
4. [Capability 4] - [1-2 sentence description]

---

## What You Get:

• [Benefit 1]
• [Benefit 2]
• [Benefit 3]
• [Benefit 4]

---

## WHAT'S WORKING:

✅ [Component/Feature 1]
✅ [Component/Feature 2]
✅ [Component/Feature 3]
✅ [Component/Feature 4]

---

## WHAT'S BROKEN/INCOMPLETE:

🟡 [Issue 1] - [Brief description]
🟡 [Issue 2] - [Brief description]
🟡 [Issue 3] - [Brief description]

---

## WHAT'S COMPLETELY MISSING:

❌ [Missing 1] - [What should be there]
❌ [Missing 2] - [What should be there]
❌ [Missing 3] - [What should be there]

---

## THE BOTTOM LINE:

[One strong summary sentence that captures the essence of this system]

---

## YOUR FEEDBACK NEEDED:

**Question 1**: [Is this accurate for your system?]

**Question 2**: [Which parts are you relying on?]

**Question 3**: [Which parts are currently broken?]

**Question 4**: [What's the priority to fix/build?]

**Question 5**: [Anything I missed or misunderstood?]

```

---

## How to Fill It In

### Header
- **[N]** = chunk number (1, 3, 4, etc.)
- **[System Name]** = what this chunk covers (e.g., "Task Execution", "Tools & Capabilities")
- **Source** = where you read the code/docs (file path + line range)
- **Date** = when you analyzed it

### Core Capability
- One sentence that explains what this system DOES
- Not what it's supposed to do - what it ACTUALLY does
- Example: "Provides a control interface for agents to receive and execute work as part of a coordinated team."

### Capabilities List (4 items, adjust if needed)
- These are the main things the system does
- Keep each to 1-2 sentences
- Make them specific, not vague
- Example (not vague):
  - ✅ "Task Queue Management - External systems submit tasks; system persists and logs them"
  - ❌ "Task Management - Handles tasks" (too vague)

### What You Get (4 bullets)
- Benefits to the user/operator
- What becomes possible because of this system
- Example:
  - "Agents can be assigned work without losing progress on team tasks"
  - "Work-in-progress is preserved when agent context switches"

### What's Working (4 checkmarks)
- Things that actually function
- Be specific about what's proven to work
- Example:
  - ✅ Task queue implementation (creation, persistence, logging)
  - ✅ Agent pickup and status tracking

### What's Broken/Incomplete (3-4 items)
- Things that exist but don't fully work
- Use 🟡 (yellow circle = in-progress/broken)
- Example:
  - 🟡 Queue pinning mechanism - partially implemented but not tested
  - 🟡 Admin UI - shell exists but backend APIs missing

### What's Missing (3-4 items)
- Things that should exist but don't
- Use ❌ (X = missing)
- Example:
  - ❌ Knowledge injection - agents don't get relevant docs loaded
  - ❌ Policy enforcement - governance rules defined but not enforced

### Bottom Line
- One powerful sentence
- Summarize the essence of the system
- What would user remember about this system?
- Example: "The task system is sophisticated AI-first design that enables multi-agent coordination without human micromanagement."

### Questions
- Ask 5 things you need user to clarify
- Make them yes/no or specific answerable questions
- Don't ask vague questions

---

## Real Example: CHUNK 1 (from your session)

```markdown
# CHUNK 1: Task Execution System

**Source**: HaiberDyn/Substrate/docs/v3/CURRENT_ARCHITECTURE_INVENTORY.md (lines 1-160)  
**Date**: December 23, 2025  

---

## WHAT YOUR TASK EXECUTION SYSTEM ACTUALLY DOES (High Level)

The Core Capability: Provides a control interface for agents to receive and execute work as part of a coordinated team.

1. Task Queue Management - External systems submit tasks; system persists and logs them
2. Agent Work Selection - Agents poll queue and select available work
3. Team Queue Pinning - When agent gets assigned personal task, it saves team queue state before switching
4. Multi-Level Task Handling - Agents handle both optional team work and priority personal assignments without losing progress

---

## What You Get:

• Agents can be assigned work without losing progress on team tasks
• Work-in-progress is preserved (pinned) when agent context switches
• Multi-agent coordination without requiring human micromanagement
• Rich tasking system designed specifically for autonomous superintelligent agents

---

## WHAT'S WORKING:

✅ Task queue implementation (creation, persistence, logging)
✅ Agent pickup and status tracking
✅ Queue pinning mechanism for context switching
✅ Event logging (audit trail of all task operations)

---

## WHAT'S BROKEN/INCOMPLETE:

🟡 Task dependencies - Can't say "task B waits for task A"
🟡 Pause/resume - Agents don't know how to save state mid-execution
🟡 Task cancellation - Can mark BLOCKED but no graceful shutdown

---

## WHAT'S COMPLETELY MISSING:

❌ Knowledge injection - Agents don't get relevant context docs
❌ Rate limiting/quotas - No request throttling or cost control
❌ Distributed queue - Single machine only, not distributed

---

## THE BOTTOM LINE:

Your task system is sophisticated AI-first design that enables multi-agent coordination and priority handling - way more powerful than typical job queues.

---

## YOUR FEEDBACK NEEDED:

**Question 1**: Is this accurate for your system?

**Question 2**: Which of these broken/missing items are blocking you most?

**Question 3**: Are the working items actually being used in production?

**Question 4**: What should we prioritize - fix broken, or add missing?

**Question 5**: Did I miss any major capabilities or issues?
```

---

## Why This Format Works

✅ **Scannable** - Users can quickly read section headers and understand  
✅ **Specific** - No vague "system is complex" statements  
✅ **Honest** - Clearly marks what works, breaks, missing  
✅ **Interactive** - Questions at end prompt user to engage  
✅ **Visual** - Icons (✅, 🟡, ❌) make status obvious  
✅ **Completable** - Not overwhelming, 4-5 items per section  

---

## Tips for Using This Template

1. **Read actual code** before filling it in - Don't guess
2. **Be specific** - "Task storage uses SQLite" not "storage system exists"
3. **Match user's understanding** - If they said something contradicts docs, note it
4. **Ask clarifying questions** - That's the whole point
5. **Keep it to one page** - If it doesn't fit, you're too detailed
6. **Use proper punctuation** - Readability matters (user's point about text size)

---

## For Screen Display

When presenting to user:
- Use readable font size (12-14pt minimum)
- Use good contrast (dark text on light, or light text on dark)
- Use monospace for code/paths
- Space sections clearly
- Checkmarks/circles should be visible

The format above already does this - just make sure display settings are right when showing it.

---

## For Future Chunks in Swamp_Cleanup

Use this template for:
- CHUNK 3: Tools & Capabilities
- CHUNK 4: Memory System
- CHUNK 5: Temporal Reasoning
- CHUNK 6: Governance & Policy
- CHUNK 7: Event/Audit System
- CHUNK 8: Polaris Integration

Each one gets filled in the same way, same structure, same questions.


