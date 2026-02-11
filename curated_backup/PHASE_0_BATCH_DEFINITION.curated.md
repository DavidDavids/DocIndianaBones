<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/PHASE_0_BATCH_DEFINITION.md
PROCESSED: 2026-01-17T04:30:17.988002
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: memory/operations (1.00), technical_architecture/implementation (0.80), security/monitoring (0.20)

> **TYPE**: ambiguous

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# PHASE_0_BATCH_DEFINITION.md

**Project**: PHASE_0_ROOT_ASSESSMENT  
**Batch**: 2 of 5 (ROOT FILES EXHAUSTIVE READ)

---

## REENTRY CHECKPOINT (Verify Every Session)

When you load this batch definition, confirm:

```
✓ Reentry announcement made
✓ Know which batch: 2 of 5 (ROOT FILES BATCH 2/5)
✓ Know: READ EVERY LINE OF EVERY FILE - NO SAMPLING
✓ Assumptions = information loss (WORK_CONTRACT Rule 8)
✓ Hard stops at batch boundary even if on a roll
```

---

## Work Scope

**What This Batch Does**: 
- Read EVERY LINE of root files (no shortcuts, no sampling)
- Extract ALL information from each file
- Create detailed findings document in HaiberDyn-Authority/PHASE_0_SYNTHESIS/
- Document what can stay in root vs. archive
- Generate Level 1 summaries for user review

**Batch Sizing**: ~30K tokens per batch (not file count)
- If file is small: read multiple files until token budget
- If file is huge: read that one file, stop, commit findings, start new batch
- Stop at token boundary regardless of file progress

**Output Location**: 
- READ FROM: `/mnt/c/HaiberDyn-Local/github/` (root *.md files)
- WRITE TO: `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/PHASE_0_SYNTHESIS/PHASE_0_SYNTHESIS_BATCH_2.md`

**This Batch: Batch 2 (Token-based, ~30K tokens)**
- File 1: MASTER_CHECKPOINT_DEC23_2025.md ✅ READ
- File 2: DESIGN_STATE_CHECKPOINT_DEC23_2025.md ✅ READ
- File 3: ARCHITECTURE_RECOVERY_ANALYSIS_DEC23.md (continue reading)
- File 4+: Continue until ~30K tokens consumed, then STOP

**Stop Point**: When token budget ~30K is reached, STOP and present findings

## Expected Effort

**Token Budget**: ~30K tokens per batch  
**Time Estimate**: 1 session per batch  
**Complexity**: HIGH (full reads, zero sampling, synthesis writing)

---

## Success Criteria

- [ ] Read ENTIRE CONTENTS of files (no shortcuts)
- [ ] Document what EACH file contains (exact content, not inference)
- [ ] Extract any system-level design information 
- [ ] Identify which files MUST stay accessible vs. can archive
- [ ] Assess accuracy: does file match reality?
- [ ] Write Level 1 summaries for critical findings
- [ ] Create PHASE_0_SYNTHESIS_BATCH_2.md with all findings
- [ ] Present to user with clear disposition recommendations

---

## Work Steps (MANDATORY)

1. Load PHASE_0_REENTRY_STATE.md and PHASE_0_BATCH_DEFINITION.md ✓
2. Read File 1 (MASTER_CHECKPOINT) - EVERY LINE ✓
3. Read File 2 (DESIGN_STATE_CHECKPOINT) - EVERY LINE ✓
4. Read File 3 (ARCHITECTURE_RECOVERY_ANALYSIS) - EVERY LINE
5. Continue reading File 4, 5, ... until ~30K tokens consumed
6. For EACH file: Document findings in running synthesis file
7. Stop when token budget reached
8. Present PHASE_0_SYNTHESIS_BATCH_2.md to user

---

## Important Notes (NON-NEGOTIABLE)

- **READ EVERY LINE** - no sampling, no title-based assumptions
- **NO SHORTCUTS** - file name ≠ file content
- **TOKEN TRACKING** - stop at 30K budget even mid-file
- **SYNTHESIZE AS YOU GO** - write findings to synthesis file in real-time
- **LEVEL 1 SUMMARIES** - user doesn't read code/design details, gets executive summary
- **STOP AT BOUNDARY** - when token budget hits, stop and present
- **NEVER CREATE FILES IN ROOT** - only write to HaiberDyn-Authority/PHASE_0_SYNTHESIS/

---

## After This Batch

**Create**: HaiberDyn-Authority/PHASE_0_SYNTHESIS/PHASE_0_SYNTHESIS_BATCH_2.md
- One section per file read
- File name + line count + what it actually contains
- Level 1 summary (user-readable, not technical details)
- Recommendation: KEEP IN ROOT / ARCHIVE / ARCHIVE WITH EXTRACTION
- Any critical system info extracted

**Present to User**:
- "I read [N] files (~30K tokens). Here's what I found:"
- Summary per file
- Ask: "Approve disposition for each file?"

**Commit Message**: `Level 0: PHASE_0 Batch 2 - Synthesized root files 1-N (token-based)`

**Update Files**:
- [ ] PHASE_0_REENTRY_STATE.md (files read, token count, position for next batch)
- [ ] Git commit + push

**Next Batch Will**: Continue from file N+1 until all root files processed

---

**Created**: December 24, 2025

