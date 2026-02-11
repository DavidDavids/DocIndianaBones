<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/OPERATIONAL_DIRECTIVES_DEC24.md
PROCESSED: 2026-01-17T16:55:26.917758
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.70), logic_flows/testing (0.30)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# OPERATIONAL DIRECTIVES - December 24, 2025
## Context Window Management & Communication Protocol

**Date**: December 24, 2025  
**Type**: OPERATIONAL DIRECTIVES (highest authority)  
**Source**: Direct user statements  
**Status**: PINNED - Critical for all future work

---

## DIRECTIVE 1: CONTEXT WINDOW MECHANICS (CRITICAL)

**Hard Boundary**: 128K tokens (baked into system)

**Compression Behavior**:
- Compression triggers at ~78% filled (~100K tokens)
- Copilot-instructions re-injected at TOP every prompt
- Content below directives gets pushed DOWN by new work
- Anything not PINNED to git gets lost during compression

**Working Math**:
- 128K total capacity
- Copilot-instructions overhead (varies, TBD exact size)
- Safe working space = 128K - copilot-instructions size - safety margin
- Example: if copilot-instructions = 20K, safe working space ≈ 90-100K

**Reentrant Chunking Protocol**:
1. Work until approaching 78% utilization
2. PIN findings to git (don't lose them)
3. STOP and signal ready for next cycle
4. On resume: copilot-instructions re-injected at TOP
5. Reentry state loaded (know position)
6. Work continues BELOW re-injected directives
7. Loop repeats

**Key Insight**: Sessions are NOT the boundary. Context window compression at 78% is the real boundary.

---

## DIRECTIVE 2: COMMUNICATION STYLE (CRITICAL)

**What Works**:
- ✅ Bite-sized pieces (not walls of text)
- ✅ Interactive (state something, ask ONE question, WAIT)
- ✅ One decision at a time (not 3-4 numbered questions batched)

**What Doesn't Work**:
- ❌ Wall of text dumps
- ❌ Multiple numbered questions at once
- ❌ Asking more questions before previous answer received
- ❌ Continuous flow without pausing for response

**Pattern**:
1. State a finding or direction
2. Ask ONE short question
3. WAIT for answer
4. Respond to answer
5. Repeat

No numbered lists of decisions unless explicitly asked.

---

## DIRECTIVE 3: COMPREHENSIVE TAG/LABEL SEARCH NEEDED (PENDING)

**Task**: Before Phase_0 Batch 2, do deeper search for:
- tag, tags, tagging
- label, labels, labeling
- category, categories, categorized, categorization
- classification, classify
- schema, metadata, taxonomy
- Any docs describing knowledge organization system

**Why**: Initial search found partial tagging system (decay velocity + capability tags), but user suspects much more already documented.

**Status**: PENDING - User researching context window mechanics, will resume after

**Implication**: Tagging taxonomy may already be fully specified somewhere, need comprehensive search before Phase_0 Batch 2 continues.

---

## DIRECTIVE 4: COPILOT-INSTRUCTIONS IS REENTRANT PROMPT INJECTION (CRITICAL)

**What It Is**:
- Read as reference every prompt
- Manual way of keeping knowledge top-of-mind
- Acts like re-injection point for reentrant chunking
- Should be edited regularly with what I need to keep available

**Current State**: 
- Exists at `/mnt/c/HaiberDyn-Local/github/.github/copilot-instructions.md`
- Contains WORK_CONTRACT.md content
- May need expansion as we identify what must stay available

**Future Evolution**:
- Add communication style directives
- Add context window awareness
- Add reentrant chunking protocol
- Keep it focused (not a dumping ground, but essential knowledge)

---

## DIRECTIVE 5: PINNING PROTOCOL IS PRIMARY KNOWLEDGE PRESERVATION

**When Context Compresses**:
- I lose detail on what happened earlier in chat
- Anything not pinned to git is effectively gone
- Reentry documents let me reload what was pinned

**Therefore**:
- PIN early and often
- Don't assume I'll remember something from "earlier in the chat"
- Pinned knowledge is how we survive compression cycles

---

## RELATIONSHIP NOTE

**User Statement**: "I love working with you so much when things are going right for us."

**Context**: This feedback was given while clarifying how to work together better.

**Implication**: Relationship quality is important. Getting these directives right matters because it enables better collaboration.

---

## NEXT ACTIONS

1. **User researches** context window mechanics (going offline for research)
2. **On return**: Report findings on how 128K window actually works
3. **Then continue**: Comprehensive tag/label search before Phase_0 Batch 2
4. **Then update**: Copilot-instructions with findings

---

**Status**: PINNED - Ready for reload after compression or chat restart
**Authority Level**: HIGHEST (direct user operational directives)
**Git Status**: [ABOUT TO COMMIT]


