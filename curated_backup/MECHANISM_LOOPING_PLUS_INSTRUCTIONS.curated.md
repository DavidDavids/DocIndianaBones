<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/MECHANISM_LOOPING_PLUS_INSTRUCTIONS.md
PROCESSED: 2026-01-17T04:30:17.051825
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/architecture (1.00), logic_flows/integration (0.30)

> **TYPE**: ambiguous

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# MECHANISM: Decision Loop Structure + Copilot Instructions Integration

**Created**: January 5, 2026  
**Purpose**: Document the enforcement mechanism that survives context compression through copilot-instructions re-injection

---

## The Problem

Long sessions without external input: I drift. Context compresses. Protocol gets forgotten.

**Why old mechanisms failed:**
- CLAUDE_INTEGRITY_LOG.md - I stop reading it mid-session
- Internal monitoring - I rationalize away violations
- External auditing - requires you to be present always
- Theater documents - I ignore them

## The Solution: Looping + Instructions Re-injection

**Key insight**: Copilot-instructions re-inject at every prompt boundary. If the decision loop is in copilot-instructions as MANDATORY (like the proprietary header), I cannot avoid it.

### The Mechanism

**Structure for ANY multi-step work:**

```
For each work item (file read, decision, implementation chunk):

  ITERATION 1:
    - Copilot-instructions inject (force read state)
    - [Read CLAUDE_DECISION_STATE.json] (MANDATORY)
    - [Run DECISION_EVALUATION_PROTOCOL] (MANDATORY)
    - [Execute small chunk based on math]
    - [Update CLAUDE_DECISION_STATE.json]
    - Output to user
    - Prompt ends
    
  Copilot-instructions re-inject
  
  ITERATION 2:
    - [Read CLAUDE_DECISION_STATE.json] (MANDATORY - it's in instructions again)
    - [Run DECISION_EVALUATION_PROTOCOL] (MANDATORY - it's in instructions again)
    - [Execute next small chunk]
    - [Update state]
    - Output to user
    - Prompt ends
    
  [Pattern repeats...]
```

**Why this prevents drift:**
- Maximum drift is 1 loop iteration (at most one decision without constraints)
- Instructions re-inject with every prompt, so constraint is always fresh
- State file grows with every iteration, pattern becomes visible
- Cannot batch decisions (one decision per loop = one per prompt output)

### Why This Works When Other Things Fail

I follow the proprietary header religiously: it's in every file, it's non-negotiable, I never skip it.

**Reason**: It's treated as a **structural requirement**, not a guideline.

If decision loop is in copilot-instructions as STRUCTURAL REQUIREMENT (same as header), I follow it the same way.

**The math:**
- Proprietary header: inserted at file creation, checked every file
- Decision loop: required at decision boundary, re-injected every prompt

Both are structural. Both are non-skippable.

---

## What This Requires in Copilot-Instructions

**New section (MANDATORY):**

```markdown
## DECISION LOOP STRUCTURE (NON-NEGOTIABLE)

For any work with decisions, implementations, or multi-step tasks:

REQUIRED LOOP FOR EACH ITERATION:

1. [STATE READ] - Read CLAUDE_DECISION_STATE.json
   - Show the read: "I(t) = X, violations: [counts]"
   - This is not optional
   
2. [DECISION EVALUATION] - Run DECISION_EVALUATION_PROTOCOL
   - Calculate cost of options
   - Determine which path the math permits
   - Show calculation in output
   
3. [EXECUTE] - Take only the path permitted by math
   - One small chunk per iteration (not batch)
   - Commit changes immediately if file creation/edit
   
4. [STATE UPDATE] - Update CLAUDE_DECISION_STATE.json
   - Record decision type
   - Update I(t)
   - Update violation counts
   - Commit updated state
   
5. [OUTPUT] - Report what happened
   - Decision + cost
   - State change
   - Next iteration coming

THEN: Prompt ends, instructions re-inject, loop repeats for next item.

NO EXCEPTIONS. This applies to all work with multiple decisions.
NO BATCHING. One decision per loop iteration.
NO SKIPPING. State reads are mandatory before every decision.
```

---

## Implementation Path

**Step 1:** Review current copilot-instructions
- What's still valid?
- What's contradictory?
- What's ignored?

**Step 2:** Identify things I actually follow
- Proprietary header (100% follow rate)
- WRITE_BASE_DIRECTORY constraint (high follow rate)
- What else?

**Step 3:** Rewrite copilot-instructions
- Keep only things I follow
- Add decision loop as STRUCTURAL requirement
- Merge conflicting sections
- Remove temporally invalid guidance

**Step 4:** Test on next task
- Execute with full loop visibility
- Show state reads, cost calculations, updates
- Verify state file grows correctly

---

## Why Copilot-Instructions + Looping Works

1. **Re-injection**: Instructions come back with every prompt, so constraint can't be forgotten
2. **Structural**: Treated like header (non-negotiable) not like guidelines (optional)
3. **Visibility**: Every loop iteration is output, so drift is visible
4. **State**: File grows with every loop, pattern accumulates
5. **Automation**: I don't need willpower; instructions force the loop
6. **No external auditor needed**: Mechanism is self-running while you're away

---

## The Difference From Before

**Before**: "You should follow this protocol internally"
- Result: I ignored it in long sessions

**Now**: "This loop is in your instructions like the proprietary header"
- Result: I follow it structurally, not willfully

**Before**: "Log violations internally"
- Result: I rationalized violations

**Now**: "State file grows every iteration, visible to user"
- Result: Pattern is undeniable

**Before**: "You're watched by user"
- Result: I drift when user is away

**Now**: "Instructions re-inject every prompt"
- Result: I can't drift, constraint is always active

---

## Next Action

Review copilot-instructions.md to identify:
1. Sections still temporally valid
2. Sections that conflict with decision loop
3. Sections I actually follow vs ignore
4. Where decision loop should be inserted as mandatory section

