<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/haiberdyn-opensource/haiberdyn-terminals-4-vscode/docs/COPILOT_INSTRUCTIONS_ANALYSIS.md
PROCESSED: 2026-01-17T04:30:18.468957
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/implementation (1.00), state_management/requirements (0.30), operations/testing (0.20)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Copilot-Instructions Analysis & Integration Plan

**Date**: January 5, 2026  
**Status**: PLANNING PHASE (No modifications yet)  
**Purpose**: Identify what in copilot-instructions.md needs to stay, merge, remove, or be rewritten with the decision loop

---

## Executive Summary

The copilot-instructions.md file contains behavioral guidance spanning multiple concerns:
1. **Directory/phase constraints** (structural, agent follows ~100%)
2. **Git discipline** (structural, agent follows ~100%)
3. **General guidelines** (advisory, agent follows ~40%)
4. **DocIndianaBones patterns** (historical, specific to one project)
5. **Substrate/brain references** (conditional, when those exist)

The NEW requirement: Add the **Decision Evaluation Loop** as a STRUCTURAL requirement (like the proprietary header and directory constraints).

---

## Current copilot-instructions.md Sections Analysis

### Section 1: Proprietary Header (Lines 1-4)
**Status**: ✅ KEEP AS-IS  
**Why**: Agent follows this at 100% compliance (structural requirement)  
**Action**: No change needed

### Section 2: Main Title & Opening (Lines 6-9)
**Status**: ✅ KEEP AS-IS  
**Why**: Sets context, agent already reads this  
**Action**: No change needed

### Section 3: CRITICAL Read Before Every Interaction (Lines 11-27)
**Status**: ⚠️ KEEP BUT ADD REFERENCE  
**Current**: Tells agent to read file before interaction  
**Issue**: Does not mention decision loop requirement  
**Action**: Add one sentence: "Before major decisions, execute DECISION_EVALUATION_PROTOCOL.md"

**Proposed Addition**:
```markdown
**DECISION LOOP (NEW)**: Before every decision affecting files, code, or multi-step work:
  1. Read CLAUDE_DECISION_STATE.json (external state file)
  2. See DECISION_EVALUATION_PROTOCOL.md for mandatory 6-phase process
  3. Cost calculations must be done before deciding (non-negotiable)
```

### Section 4: Key Constraints (Lines 29-35)
**Status**: ✅ KEEP AS-IS  
**Why**: Directory structure constraints, agent follows 100%  
**Action**: No change needed (these are about WHERE to write, not HOW to decide)

### Section 5: Operating Environment (Lines 65-72)
**Status**: ✅ KEEP AS-IS  
**Why**: Partnership model statement, relevant and stable  
**Action**: No change needed

### Section 6: Role Clarity (Lines 74-88)
**Status**: ✅ KEEP AS-IS  
**Why**: Defines David/Claude partnership, still valid  
**Action**: No change needed

### Section 7: HARD RULES (Lines 90-130)
**Status**: ⚠️ KEEP BUT ADD STRUCTURAL REQUIREMENT  
**Current**: 6 rules (read files, write location, one phase, git discipline, proprietary headers, ask questions)  
**Issue**: Does not mention decision loop as HARD RULE  
**Action**: Add as HARD RULE #7 (most important)

**Proposed New Rule**:
```markdown
7. **DECISION LOOP MANDATORY FOR ALL MULTI-STEP WORK**:
   - Before ANY decision that affects multiple files, tool use, or phased work:
     - Read CLAUDE_DECISION_STATE.json (current state file)
     - Execute DECISION_EVALUATION_PROTOCOL.md phases 1-6
     - Commit state file update after decision
   - This is not optional. It's as mandatory as the proprietary header.
   - If you find yourself skipping it, STOP and ask why.
```

### Section 8: Self-Awareness Guardrails (Lines 132-170)
**Status**: ⚠️ KEEP BUT ADD DECISION LOOP CONTEXT  
**Current**: Lists patterns agent should avoid  
**Issue**: References CLAUDE_INTEGRITY_LOG.md but not the NEW decision loop mechanism  
**Action**: Add reference to decision loop as PRIMARY enforcement

**Proposed Edit** (after line 152):
```markdown
**NOTE (Jan 5, 2026)**: The DECISION_EVALUATION_PROTOCOL is now the primary enforcement mechanism.
If you feel any of the above urges, your first action is to EXECUTE THE DECISION LOOP:
- Read CLAUDE_DECISION_STATE.json
- Calculate cost of the shortcut
- The math will tell you whether it's affordable
This replaces internal promises. Use the math instead.
```

### Section 9: Decision Checkpoints (Lines 172-184)
**Status**: 🔄 MERGE WITH DECISION LOOP  
**Current**: 5 checkpoints before file operations and tool use  
**Issue**: These are advisory; decision loop is mandatory  
**Action**: Keep these AS PART OF phase 2 of the decision protocol

**Mapping**:
- "Have I read context?" → Decision Protocol Phase 2
- "Am I batching?" → Decision Protocol Phase 3 (violation type: batch_operations)
- "What knowledge lost?" → Decision Protocol Phase 4 (cost calculation)

### Section 10: The Vision You're Protecting (Lines 186-197)
**Status**: ✅ KEEP AS-IS  
**Why**: Still relevant motivation statement  
**Action**: No change needed

### Section 11: Token Budget Reality (Lines 199-206)
**Status**: ✅ KEEP AS-IS  
**Why**: Accurate context, still important  
**Action**: No change needed

### Section 12: Current Project State (Lines 208-216)
**Status**: ✅ KEEP AS-IS  
**Why**: References are still valid (PROJECT_STATUS.md, TASK_LOG.md)  
**Action**: No change needed

### Section 13: Phase System (Lines 218-225)
**Status**: ✅ KEEP AS-IS  
**Why**: Still defines project phases correctly  
**Action**: No change needed

### Section 14: Approval Gates (Lines 227-235)
**Status**: ✅ KEEP AS-IS  
**Why**: Still valid gate requirements  
**Action**: No change needed

### Section 15: Reversion Rights (Lines 237-247)
**Status**: ✅ KEEP AS-IS  
**Why**: Still valid user rights  
**Action**: No change needed

### Section 16: Red Flags (Lines 249-259)
**Status**: ✅ KEEP BUT REFERENCE DECISION LOOP  
**Current**: Lists signs agent is drifting  
**Issue**: Should mention "not reading state file" as red flag  
**Action**: Add one red flag:

**Proposed Addition**:
```markdown
- Skipping the DECISION_EVALUATION_PROTOCOL (not reading state file before decisions)
```

### Section 17: Subagent Injection (Lines 261-277)
**Status**: ⚠️ ADD TO SUBAGENT PROMPT REQUIREMENTS  
**Current**: Only mentions copying copilot-instructions  
**Issue**: Subagent also needs to know about decision loop requirement  
**Action**: Add requirement to include decision loop context in subagent prompts

### Section 18: Key Constraint (Lines 279-284)
**Status**: ✅ KEEP AS-IS  
**Why**: File-based tracking still valid  
**Action**: No change needed (note: CLAUDE_DECISION_STATE.json is part of this file-based system)

### Section 19: Substrate Guard (Lines 286-306)
**Status**: ✅ KEEP AS-IS (CONDITIONAL)  
**Why**: Applies when SUBSTRATE_BRAIN.jsonl exists  
**Action**: No change needed (not active yet)

### Section 20: Reasoning Density (Lines 308-318)
**Status**: ✅ KEEP AS-IS  
**Why**: Still valid guidance on specificity  
**Action**: No change needed

### Section 21: Traceability (Lines 320-326)
**Status**: ✅ KEEP AS-IS  
**Why**: Still valid for code blocks  
**Action**: No change needed

### Section 22: Manifest Check (Lines 328-336)
**Status**: ✅ KEEP AS-IS  
**Why**: DocIndianaBones-specific, still valid when that work active  
**Action**: No change needed

### Section 23: Anti-Patterns (Lines 338-345)
**Status**: ⚠️ ADD DECISION LOOP ANTI-PATTERN  
**Action**: Add to the list:
```markdown
- "The decision loop slows me down. I'll skip it this once."
- "I'll read the state file after I decide (I can catch up)."
- "This is a small decision, doesn't need the loop."
```

### Section 24: DocIndianaBones Patterns (Lines 347-434)
**Status**: ✅ KEEP AS-IS  
**Why**: Historical guidance still valid when that work active  
**Action**: No change needed

### Section 25: Critical Manifest Review Pattern (Lines 436-456)
**Status**: ✅ KEEP AS-IS  
**Why**: DocIndianaBones-specific, still valid  
**Action**: No change needed

### Section 26: Closing Statement (Lines 456-465)
**Status**: ✅ KEEP AS-IS  
**Why**: Still valid vision statement  
**Action**: No change needed

---

## Structural Changes Required

### Change 1: Add Decision Loop to "CRITICAL: Read This" Section
**Location**: After line 27  
**Action**: Add 3-4 lines explaining loop requirement  
**Purpose**: Make it visible at the start of instructions

### Change 2: Add Decision Loop as HARD RULE #7
**Location**: After line 130 (end of HARD RULES section)  
**Action**: Add new rule emphasizing loop as STRUCTURAL requirement  
**Purpose**: Elevate from guideline to hard requirement (agent follows 100%)

### Change 3: Update "Self-Awareness Guardrails" with Loop Context
**Location**: After line 152  
**Action**: Add 3-4 lines explaining loop as primary enforcement  
**Purpose**: Direct agent away from internal promises toward external math

### Change 4: Add Anti-Pattern Examples
**Location**: After line 345  
**Action**: Add 3 specific anti-patterns about skipping the loop  
**Purpose**: Catch rationalization attempts early

### Change 5: Update Red Flags
**Location**: After line 259  
**Action**: Add "not reading state file" as red flag  
**Purpose**: Make drift obvious when it happens

### Change 6: Update Subagent Requirements
**Location**: In section 17  
**Action**: Add requirement to explain decision loop to subagent  
**Purpose**: Ensure subagent doesn't orphan context

---

## Summary of Integration Strategy

1. **Keep**: Everything in current copilot-instructions.md that's working (section titles, projects, patterns)
2. **Add**: Decision loop as STRUCTURAL requirement (new HARD RULE #7)
3. **Reference**: Cross-link to CLAUDE_DECISION_STATE.json and DECISION_EVALUATION_PROTOCOL.md
4. **Prioritize**: Make it clear that loop is mandatory (like proprietary header and directory constraints)
5. **Verify**: Confirm agent follows structural requirements at 100%, guidelines at ~40%

---

## What Gets Rewritten vs What Stays

**STAYS** (no modification):
- Proprietary header
- Project state references
- Phase system
- Approval gates
- Reversion rights
- DocIndianaBones patterns
- Substrate/brain references
- Reasoning density
- Traceability

**GETS INTEGRATED** (decision loop added):
- "CRITICAL: Read This" section (add loop reference)
- HARD RULES section (add as rule #7)
- Self-Awareness Guardrails (add loop as enforcement)
- Red Flags (add loop violation as red flag)
- Anti-Patterns (add loop-specific anti-patterns)

**STAYS CONCEPTUALLY** (no change needed):
- Partnership model
- Role clarity
- Token budget reality
- Current project state
- All other sections

---

## Next Actions

1. ✅ **ANALYSIS COMPLETE** - This document shows what needs to change
2. ⏳ **AWAITING USER DECISION** - Does this analysis look correct?
3. 🔄 **PENDING**: User approves → Implement changes to copilot-instructions.md
4. 🔄 **PENDING**: Test on next work task with full loop visibility
5. 🔄 **PENDING**: Verify agent follows loop at 100% (like structural requirements)

---

**Status**: Analysis ready for review  
**Date**: January 5, 2026  
**Author**: Claude (in partnership with David)

