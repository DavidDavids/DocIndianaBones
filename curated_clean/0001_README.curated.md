<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/REENTRANT_PROCESS_TEMPLATE/README.md
PROCESSED: 2026-01-17T16:55:22.595470
NOTE: Original source file may no longer exist at this location.
-->

# REENTRANT PROCESS TEMPLATE

> **TAGS**: technical_architecture/implementation (1.00), operations/requirements (0.20), business_vision/philosophy (0.10)

> **TYPE**: detail

# REENTRANT PROCESS TEMPLATE

## Purpose

This template provides a repeatable pattern for long-running processes that need to:
- Process items in small chunks iteratively
- Maintain state between sessions (reentrance)
- Preserve context and top-of-mind items
- Allow resumption without losing progress
- Work across context switches and interruptions

## Pattern Overview

A reentrant process has **THREE KEY FILES**:

### 1. **REENTRY_STATE.md** (Status & Cursor)
- Maintains current position in the work stream
- Records what's been completed
- Captures "top of mind" items to reinject next iteration
- Updated after each chunk completes
- **Always read first** when resuming

### 2. **EXECUTOR.py** or equivalent (The Loop)
- Reads REENTRY_STATE.md to get current position
- Processes ONE CHUNK of work
- Updates state file with new progress
- Loops until complete

### 3. **OUTPUT_CHECKPOINT.md** (Accumulated Results)
- Captures definitive answers as chunks complete
- Becomes authoritative record
- Safe to commit to git (immutable)

## How It Works

```
Session Start
    ↓
Read REENTRY_STATE.md (WHERE AM I?)
    ↓
Extract cursor/position
    ↓
Read input files/queue
    ↓
Process ONE CHUNK (small, focused)
    ↓
Capture results in OUTPUT_CHECKPOINT
    ↓
Update REENTRY_STATE.md with:
  - New cursor position
  - Key learnings/top-of-mind items
  - Next steps
    ↓
Commit to git (if desired)
    ↓
Loop back (or wait for next session)
```

## Why This Works

1. **Cursor-based** - Always know where you are
2. **Stateful** - Context preserved between sessions
3. **Lossy-proof** - Top-of-mind items prevent context drop
4. **Atomic chunks** - Each iteration is small enough to complete
5. **Committable** - Output files can be safely versioned
6. **Compression-aware** - Includes buffer to prevent context loss WITHIN sessions
7. **Display-ready** - Clean format for presenting results to stakeholders

## When Reentrance Breaks

The pattern fails when:
- **You lose track of the directory** - Use absolute paths everywhere
- **You don't update REENTRY_STATE** - Always update before stopping
- **You process files out of order** - The cursor is meaningless if you skip ahead
- **Top-of-mind items aren't captured** - Context drops on next session
- **You create files with similar names** - Becomes impossible to know which is the real one

## Example: CHUNK_REVIEW_PROCESS

The `CHUNK_REVIEW_PROCESS_STATEFUL.md` pattern in the root is an example:
- **REENTRY_STATE** = current chunk number + what's been completed
- **EXECUTOR** = human interaction (not automated)
- **OUTPUT_CHECKPOINT** = SYSTEM_ARCHITECTURE_AUTHORITATIVE.md

Each iteration:
1. Read state: "CHUNK 3 pending, Chunks 1-2 done"
2. Process: Read code for Chunk 3, present to user
3. Capture: User clarifies, add to SYSTEM_ARCHITECTURE_AUTHORITATIVE
4. Update: Mark Chunk 3 done, set next = Chunk 4
5. Commit: git add + commit

## Template Files Provided

1. **REENTRY_STATE_TEMPLATE.md** - Copy this, customize for your process
2. **EXECUTOR_TEMPLATE.py** - Copy this, implement your chunk logic
3. **CHUNK_DISPLAY_TEMPLATE.md** - Clean presentation format for chunk output
4. **CONTEXT_COMPRESSION_BUFFER.md** - Prevent context loss WITHIN sessions (not just between)
5. **This README.md** - Reference guide

---

**Working Directory Context**: All paths in this template use `/mnt/c/HaiberDyn-Local/github/` as root. Customize for your workspace.


