<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/REENTRANT_PROCESS_TEMPLATE/REENTRY_STATE_TEMPLATE.md
PROCESSED: 2026-01-17T04:30:18.505237
NOTE: Original source file may no longer exist at this location.
-->

# [PROCESS NAME] - REENTRY STATE

> **TAGS**: logic_flows/architecture (1.00), state_management/implementation (0.80), operations/monitoring (0.20)

> **TYPE**: ambiguous

# [PROCESS NAME] - REENTRY STATE

**Purpose**: Maintain cursor position and top-of-mind context for long-running reentrant process.

**Working Directory**: `/mnt/c/HaiberDyn-Local/github/[your_process_folder]/`

---

## CURRENT STATUS

**Process**: [Name of process - e.g., "CHUNK_REVIEW", "FILE_CONSOLIDATION", "KNOWLEDGE_CAPTURE"]  
**Phase**: [Current phase - e.g., "1/5", "2/7"]  
**Status**: [State - e.g., "PROCESSING", "BLOCKED", "PAUSED"]  
**Session Started**: [ISO timestamp when session began]  
**Last Updated**: [ISO timestamp of last state update]  

---

## CURSOR POSITION

**Item Number**: [Current position in sequence - e.g., "CHUNK 3 of 8", "FILE 127 of 1228"]  
**Items Completed**: [Count completed so far]  
**Items Remaining**: [Count to go]  
**Progress**: [Percentage completion]  

**Current Item Details**:
- Name/ID: [What are we processing now?]
- Description: [What is this item?]
- Input source: [Where does input come from?]

---

## COMPLETED ITEMS

[List what's been finished. Examples:]

✅ CHUNK 1: Task Execution System  
✅ CHUNK 2: Agent Types & Specialization  
✅ FILE 1-100: Documentation files (categorized)  

---

## TOP OF MIND (REINJECT NEXT SESSION)

[Critical context to remember. These prevent context loss on reentry. Examples:]

**Key Learnings**:
- [Important insight 1]
- [Important insight 2]

**Active Assumptions**:
- [Assumption 1]
- [Assumption 2]

**Unresolved Questions**:
- [Question 1]
- [Question 2]

**Next Steps**:
1. [Action 1]
2. [Action 2]

---

## EXECUTION LOG

**Last Session**:
- Completed: [What finished]
- Blocked by: [What stopped us]
- Time spent: [Approximate duration]

**This Session**:
- Starting from: [Where we're resuming]
- Expected to complete: [Target for this session]

---

## WORKING FILES

**Input sources**:
- [Input file 1 - absolute path]
- [Input file 2 - absolute path]

**Output destinations**:
- Authoritative output: `/mnt/c/HaiberDyn-Local/github/[process_folder]/[OUTPUT_FILE].md`
- Checkpoint: `/mnt/c/HaiberDyn-Local/github/[process_folder]/[CHECKPOINT_FILE].md`

**This state file**: `/mnt/c/HaiberDyn-Local/github/[process_folder]/REENTRY_STATE.md`

---

## NEXT ITEM TO PROCESS

**ID**: [Next chunk/file ID]  
**Name**: [Description]  
**Input**: [Where to read it from]  
**Instructions**: [What to do with it]  

---

**Last checkpoint**: [Timestamp of last git commit]  
**Next checkpoint target**: [When to commit again]


