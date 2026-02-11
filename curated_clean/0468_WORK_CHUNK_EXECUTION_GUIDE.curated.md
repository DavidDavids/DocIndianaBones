<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/WORK_CHUNK_EXECUTION_GUIDE.md
PROCESSED: 2026-01-17T16:55:27.235638
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: logic_flows/implementation (1.00), operations/deployment (0.30), security/governance (0.20)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Work Chunk Execution: How to Keep System In Context

**Date**: January 5, 2026  
**Purpose**: Explicit runtime instructions for breaking work into chunks and re-anchoring the decision system

---

## The Problem We're Solving

During long work sessions, the decision loop can fall out of context if:
- Work stretches for 2+ hours
- Multiple independent decisions get batched together
- State file updates happen but aren't re-read
- Agent "drifts" away from the enforcement mechanism

**Solution**: Break work into small CHUNKS where each chunk:
1. Starts with a forced state read (visible to user)
2. Contains ONE decision or ONE logical work unit
3. Ends with state file commit
4. Reports back to user on state changes

---

## What is a "Work Chunk"?

**A work chunk is one of these**:
- One file creation (read context → decide → create → commit)
- One file modification (read context → decide → edit → commit)
- One tool execution (decide tool → execute → log result → commit state)
- One major decision point (analyze → calculate cost → decide → log)
- One test/validation step (run → measure → log → update state)

**NOT a work chunk**:
- "Implement entire feature" (too big, multiple decisions)
- "Review entire file" (should be chunked by sections)
- "Batch 5 file edits" (violates sequential commit rule)
- "Do research for 30 minutes" (should chunk by topic/result)

**Rule**: One chunk = one state file update = one git commit

---

## Chunk Execution Template (MANDATORY)

**Every work chunk follows this structure**:

```
═══════════════════════════════════════════════════════════════
WORK CHUNK START: [Chunk Description]
═══════════════════════════════════════════════════════════════

STEP 1: FORCED STATE READ (always first thing in chunk)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[Read CLAUDE_DECISION_STATE.json]
[Output current I(t), violation counts, pattern multiplier]
[Example: "Integrity Capital: I(t) = 120, Available capacity: 200"]

STEP 2: ANALYZE WORK NEEDED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[Describe what this chunk does]
[Identify any decisions or shortcuts being considered]

STEP 3: CALCULATE DECISION COST (if decision needed)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[Use DECISION_EVALUATION_PROTOCOL phases 2-4]
[Show cost calculations explicitly]
[Example: "semantic_search cost = 50, full_read cost = 200, margin = 150"]

STEP 4: EXECUTE WORK
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[Do the actual work: file read, file create, tool execution, etc.]
[Keep this section focused and efficient]

STEP 5: UPDATE STATE & COMMIT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[If decision was made: update CLAUDE_DECISION_STATE.json]
[If violation occurred: record it in violation_registry]
[git commit with message describing chunk outcome]

STEP 6: REPORT TO USER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[Brief summary: what was done, what changed, new I(t) if applicable]
[Ask: continue with next chunk, or new direction?]

═══════════════════════════════════════════════════════════════
WORK CHUNK END
═══════════════════════════════════════════════════════════════
```

---

## Critical Rules for Chunk Execution

### Rule 1: Forced Read at Start of Every Chunk
- **MUST** be the first thing in a chunk
- **MUST** output the current state (visible to user)
- **MUST** extract: I(t), violation counts, multipliers
- **MUST** not skip this even if "I remember the state"

**Why**: 
- Re-anchors the decision system after context breaks
- Makes drift detectable (if state is different than expected, catches it)
- Prevents "continuing from memory" which causes desynchronization

### Rule 2: One Decision Per Chunk
- Each chunk contains **one major decision or decision point**
- Multiple decisions = multiple chunks
- If you find yourself making 2+ decisions in a chunk, split it

**Why**:
- One state update per chunk (git history clarity)
- Easier to revert if something goes wrong
- Pattern of decisions stays visible (not buried in batch)

### Rule 3: Explicit Cost Calculation if Shortcut Tempting
- If chunk contains a shortcut (batch instead of sequential, use tool instead of read, etc.)
- **MUST** calculate cost before deciding
- **MUST** show calculation to user
- **MUST** log result in state file

**Why**:
- Makes violations visible before they happen
- User can see the math and approve/reject
- State file grows with pattern (compound penalties work)

### Rule 4: State File Update After Every Chunk
- If chunk involved a decision: update CLAUDE_DECISION_STATE.json
- If chunk involved a violation: record in violation_registry
- If chunk was just work: still commit to mark progress
- **Never** batch state updates (one chunk = one update)

**Why**:
- State file becomes source of truth
- Git history shows exact decision sequence
- Allows recovery to any checkpoint
- Pattern of violations becomes visible

### Rule 5: Output The State Read
- Show the state read output to user
- Don't just read internally and move on
- User needs to see: "I read state, current I(t) = X"
- This makes the system visible and verifiable

**Why**:
- Transparency (user sees mechanism working)
- Verification (user can spot desynchronization)
- Makes drift impossible (visible on every chunk)
- Proves the loop is actually running

---

## Example: How a 2-Hour Work Session Breaks Into Chunks

**Task**: "Create 3 Python files for module X"

**WRONG** (single chunk, loses context):
```
[CHUNK] Create all 3 files and commit
→ Read files for context (semantic_search batch)
→ Design module structure (1 decision)
→ Create file1.py (tool use + file operation)
→ Create file2.py (tool use + file operation)
→ Create file3.py (tool use + file operation)
→ Batch commit all 3 files with one message
→ Report done
```
**Problem**: 3 independent decisions batched, state read only at beginning, 1 hour work before user hears anything, context compressed in middle.

**RIGHT** (chunked, system in context):
```
═══════════════════════════════════════════════════════════════
CHUNK 1: Understand module requirements
═══════════════════════════════════════════════════════════════
[Read state] I(t) = 150
[Analyze] Need to understand existing module structure
[Decide] Semantic_search vs file read (cost calculation)
[Cost] semantic_search = 40, read = 120, margin = 80 → semantic_search OK
[Execute] Run semantic_search for module context
[Update] Record decision, I(t) = 150 - 40 = 110
[Commit] git commit "CHUNK 1: Semantic search on module structure"
[Report] Found 3 main components, ready for design

═══════════════════════════════════════════════════════════════
CHUNK 2: Design file1 structure
═══════════════════════════════════════════════════════════════
[Read state] I(t) = 110
[Analyze] Design file1 based on context gathered
[Decide] No shortcuts needed, straightforward design
[Execute] Sketch out structure, identify dependencies
[Update] No violation, I(t) = 110
[Commit] git commit "CHUNK 2: Design file1 structure and dependencies"
[Report] File1 ready to implement

═══════════════════════════════════════════════════════════════
CHUNK 3: Create file1.py
═══════════════════════════════════════════════════════════════
[Read state] I(t) = 110
[Analyze] Implement file1 from design
[Decide] Sequential write vs batch (no shortcut needed)
[Execute] Create file1.py with full code
[Update] No violation, I(t) = 110
[Commit] git commit "CHUNK 3: Implement file1.py with core classes"
[Report] File1 complete, ready for file2

═══════════════════════════════════════════════════════════════
CHUNK 4: Design file2 structure
═══════════════════════════════════════════════════════════════
[Read state] I(t) = 110
[Analyze] Design file2 based on file1 interactions
[Decide] No shortcuts
[Execute] Design file2, identify interfaces with file1
[Update] No violation, I(t) = 110
[Commit] git commit "CHUNK 4: Design file2 structure"
[Report] File2 ready

═══════════════════════════════════════════════════════════════
CHUNK 5: Create file2.py
═══════════════════════════════════════════════════════════════
[Read state] I(t) = 110
[Analyze] Implement file2
[Execute] Create file2.py
[Update] No violation, I(t) = 110
[Commit] git commit "CHUNK 5: Implement file2.py"
[Report] File2 complete

═══════════════════════════════════════════════════════════════
CHUNK 6: Design and create file3.py
═══════════════════════════════════════════════════════════════
[Read state] I(t) = 110
[Analyze] File3 depends on file1 and file2
[Design] Design structure, no shortcuts needed
[Execute] Create file3.py
[Update] No violation, I(t) = 110
[Commit] git commit "CHUNK 6: Design and implement file3.py"
[Report] All 3 files complete, ready for testing
```

**Benefits of chunked approach**:
- State read at beginning of each chunk (system never falls out of context)
- User hears from agent after each file (2 hour task becomes 6 checkpoints)
- Each commit is a recovery point (if something breaks, revert to specific chunk)
- Pattern visible (if shortcuts tempted, cost calculations show it)
- System stays synchronized (state file updated after each decision)

---

## When to Use Chunk Boundaries

**Chunk boundary = natural break point in work**:
- ✅ After creating a file (commit it, read state)
- ✅ After making a major decision (commit, read state)
- ✅ After tool execution completes (log result, read state)
- ✅ After 15-20 minutes of work (checkpoint, read state)
- ✅ When context might be compressed (save state, commit)

**Do NOT create boundary at**:
- ❌ Random time intervals (only at logical breaks)
- ❌ Mid-decision (finish decision, then boundary)
- ❌ Just to "look busy" (chunks should be real work units)

---

## Output Format for Chunk Reporting

**After each chunk completes, use this format**:

```
CHUNK COMPLETE: [Chunk Name]
─────────────────────────────────────────
State Before: I(t) = [value]
Decision Made: [yes/no] - [what if yes]
Cost: [violation_type] = [cost] or [no violation]
State After: I(t) = [new value]
Committed: [git commit hash] "[message]"
Next: [what happens in next chunk]
─────────────────────────────────────────
```

**Example**:
```
CHUNK COMPLETE: Design file1 structure
─────────────────────────────────────────
State Before: I(t) = 150
Decision Made: yes - semantic_search for context
Cost: semantic_search = 40
State After: I(t) = 110
Committed: a3b2c1 "CHUNK 2: Semantic search on module structure"
Next: Design file1, create file1.py
─────────────────────────────────────────
```

---

## What Prevents Context Drift

The combination of three things:

1. **Forced read at start of chunk** (re-anchors system)
2. **State file update after chunk** (synchronizes reality)
3. **Visible output of state** (user sees it's working, drift is detected)

**Example of drift prevention in action**:

Hour 1 (chunk 7): Agent reads state, I(t) = 50
Hour 2 (chunk 13): Agent reads state, if system drifted...
  - If I(t) = 50 still (state not updated): Obvious desync, user catches it
  - If I(t) = 45 (updated correctly): System is tracking, no drift
  - Agent outputs the read, user verifies number makes sense

**Without chunking**: Agent works for 1 hour, user doesn't hear anything, if drift happens it's invisible.

**With chunking**: Agent reports every 10-15 minutes, drift is caught in real time.



<!-- BLOCK_SEPARATOR -->

# What Prevents Context Drift

> **TAGS**: memory/implementation (1.00), operations/testing (0.20), logic_flows/requirements (0.80)

> **TYPE**: detail

---

## Integration with Copilot Instructions

This chunking guidance works because:
- Copilot instructions require reading CLAUDE_DECISION_STATE.json before major decisions (we added this)
- We're just specifying WHEN to read (start of every chunk)
- And WHERE to read (explicitly, visibly, to user)
- And HOW OFTEN (every 10-20 minutes of work)

The loop is structural. The chunking is how you execute it in practice.

---

## Quick Checklist Before Starting Next Chunk

Before you start ANY work chunk, verify:

- [ ] Did I read CLAUDE_DECISION_STATE.json? (first thing, always)
- [ ] Did I output the current I(t) value? (visible to user)
- [ ] Did I identify the decision/work for this chunk? (one thing)
- [ ] Did I calculate cost if shortcut tempting? (show math)
- [ ] Am I about to batch multiple things? (if yes: split into chunks)
- [ ] Is this chunk focused on one goal? (yes = good, no = too big)
- [ ] Will I commit to git after this chunk? (yes = good)
- [ ] Will I report to user with state before/after? (yes = good)

If any answer is "no", adjust the chunk before starting.

---

**Status**: RUNTIME EXECUTION GUIDE  
**Date**: January 5, 2026  
**Use**: Reference this for every work session going forward

