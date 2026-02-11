<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/DOCUMENTATION_GOVERNANCE.md
PROCESSED: 2026-01-17T04:30:18.470261
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: security/governance (1.00), operations/implementation (0.80), technical_architecture/architecture (0.20)

> **TYPE**: vision

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Documentation Governance - 8 Official Documents

**Date:** December 19, 2025  
**Purpose:** Define the authoritative document set to prevent drift and duplication  
**Scope:** All HaiberDyn planning, strategy, and development coordination  
**Enforcement:** Before every session, load ONLY these 8 docs

---

## THE 8 LOCKED OFFICIAL DOCUMENTS

### 1. ✅ **MASTER_PLAN.md**
**Location:** `/HaiberDyn_Docs/MASTER_PLAN.md`  
**Purpose:** Single source of truth - All strategy, philosophy, and gates in one place  
**Content:** 
- Business strategy (3 products, 8-week timeline)
- Gate definitions and status
- Phase breakdown (Phase 0-3)
- Success/kill criteria
- Decision rationale
- All constraints and assumptions

**Who updates:** Haiku (after major decisions)  
**Update frequency:** After each gate completes  
**Size:** ~2000-3000 words (fits in single read)

**Lock Status:** ✅ LOCKED - Modifications only after explicit decision  
**Dependencies:** None - reads this first

---

### 2. ✅ **BUSINESS_PORTFOLIO.md**
**Location:** `/HaiberDyn_Docs/BUSINESS_PORTFOLIO.md`  
**Purpose:** All 9 businesses evaluated and scored (Gate 1 output)  
**Content:**
- Evaluation criteria
- All 9 businesses scored
- Selection rationale for top 3
- TAM analysis
- Revenue potential

**Who updates:** Haiku (research + analysis)  
**Update frequency:** Only when evaluating new businesses  
**Size:** ~1500-2000 words

**Lock Status:** ✅ LOCKED (Phase 1 selection finalized)  
**Dependencies:** MASTER_PLAN.md

---

### 3. ✅ **PHASE_1_SELECTION.md**
**Location:** `/HaiberDyn_Docs/PHASE_1_SELECTION.md`  
**Purpose:** Top 3 selected + 8-week sprint details (Gate 2 output)  
**Content:**
- Why these 3 products
- 8-week sprint timeline (week-by-week breakdown)
- Success metrics for each week
- Team requirements
- Budget allocation
- Constraint acknowledgment

**Who updates:** Haiku (planning)  
**Update frequency:** After selection locked  
**Size:** ~2000-2500 words

**Lock Status:** ✅ LOCKED (Auxilium primary confirmed Dec 19)  
**Dependencies:** MASTER_PLAN.md, BUSINESS_PORTFOLIO.md

---

### 4. ✅ **INFRASTRUCTURE_SPEC.md**
**Location:** `/HaiberDyn_Docs/INFRASTRUCTURE_SPEC.md`  
**Purpose:** Technical architecture for Phase 1 (Gate 3 output)  
**Content:**
- 15+ Discord commands (exact specifications)
- 6+ MCP endpoints (exact specifications)
- Telemetry events (every tracked metric)
- Stripe webhook flow
- SQLite schema
- Error handling (9 scenarios)
- Integration points

**Who updates:** Haiku (architecture design)  
**Update frequency:** When architecture changes  
**Size:** ~3000-4000 words

**Lock Status:** ✅ LOCKED (Architecture approved)  
**Dependencies:** MASTER_PLAN.md, PHASE_1_SELECTION.md

---

### 5. ✅ **PRODUCT_SPEC_1_AUXILIUM.md** (NEW - Gate 4 Output)
**Location:** `/HaiberDyn_Docs/PRODUCT_SPEC_1_AUXILIUM.md`  
**Purpose:** Auxilium (EVE Online voice assistant) complete specification  
**Content:**
- Executive summary
- Market gap analysis
- Features & use cases
- User stories
- Technical architecture
- Integration points
- Agent task breakdown (40+ specific tasks)
- Launch plan (6 subsections)
- Success criteria

**Who updates:** Haiku (product specification)  
**Update frequency:** After Gate 4 approval  
**Size:** ~4000-5000 words

**Lock Status:** ⏳ PENDING (Awaiting David approval Gate 5)  
**Dependencies:** INFRASTRUCTURE_SPEC.md

---

### 6. ⏳ **PRODUCT_SPEC_2.md** (Future)
**Location:** `/HaiberDyn_Docs/PRODUCT_SPEC_2.md`  
**Purpose:** Secondary product spec (post-Phase 1)  
**Content:** TBD after Phase 1 decision

**Who updates:** Haiku (Phase 2+ planning)  
**Update frequency:** Phase 2+  
**Status:** Not yet created

---

### 7. ⏳ **PRODUCT_SPEC_3.md** (Future)
**Location:** `/HaiberDyn_Docs/PRODUCT_SPEC_3.md`  
**Purpose:** Tertiary product spec (post-Phase 1)  
**Content:** TBD after Phase 1 decision

**Who updates:** Haiku (Phase 2+ planning)  
**Update frequency:** Phase 2+  
**Status:** Not yet created

---

### 8. ⏳ **BUILD_READY.md** (Gate 5 - Final Approval)
**Location:** `/HaiberDyn_Docs/BUILD_READY.md`  
**Purpose:** Gate 5 approval checklist + David's signature  
**Content:**
- All gates 0-4 verified complete
- All documentation ready
- Technical readiness confirmed
- Business readiness confirmed
- Outstanding decisions resolved
- David's approval signature

**Who updates:** Haiku (gate verification)  
**Update frequency:** Once per gate cycle  
**Status:** ⏳ DUE THIS WEEK

**Lock Status:** Pending creation  
**Dependencies:** All Gates 0-4

---

## SUPPORTING DOCUMENTS (NOT Official - Reference Only)

These exist for context/research but are NOT authoritative:

```
HaiberDyn_Docs/operations/
  ├── GATE_5_HANDOFF_READY.md (executive summary)
  ├── SESSION_CONTEXT.md (current status)
  ├── CONTEXT_LOADER.txt (this session's refresh)
  └── [other support docs]

HaiberDyn_Docs/ (research/analysis)
  ├── EVE_MARKET_ASSESSMENT.md
  ├── DISCORD_ECOSYSTEM_STRATEGY.md
  ├── CURRENT_STATE_DISCOVERY.md
  └── [other research docs]
```

**These are useful but NOT authoritative.**  
**Always defer to the 8 official docs when there's a conflict.**

---

## REFRESH PATTERN (Next Session)

**Paste this into chat:**
```
Read /HaiberDyn_Docs/MASTER_PLAN.md
Read /HaiberDyn_Docs/SESSION_CONTEXT.md

Tell me:
- What phase are we in?
- What gate are we at?
- What's blocking us?
```

**Result:**
- 30 seconds to load full context
- I know exactly where we are
- Zero re-explanation needed
- Continue building immediately

---

## DRIFT PREVENTION & GOVERNANCE RULES

**The Problem:** Without a defined official set, drift occurs:
- Multiple versions of the same thing
- Conflicting information
- Confusion about what's authoritative
- Time wasted re-debating decisions
- Proliferation of documents (knowledge fracture)

**The Solution:** These 8 docs + strict governance rules
- Single source of truth per topic
- Clear ownership
- Lock status on each
- Version control (git)
- Handoff protocol
- Explicit document creation rules

**The Pattern:**
1. Load MASTER_PLAN.md (strategy)
2. Check SESSION_CONTEXT.md (current state)
3. For any question: Search only the 8 official docs
4. If info not in official docs → Not decided yet
5. Propose decision → Haiku writes to official doc → Locked

---

## STRICT GOVERNANCE RULES (Non-Negotiable)

### Rule 1: Gate Modification Protocol

**Gates CANNOT be altered, reorganized, or renamed.**

Instead:
- ✅ ADD new sub-gates BELOW existing gate
- ✅ EXPAND existing gate with additional requirements
- ✅ ADD new gates to bottom only (never insert in middle)
- ❌ NEVER delete, rename, or reorder gates
- ❌ NEVER change gate numbers or definitions retroactively
- ❌ NEVER merge two gates without explicit decision + new gate numbering

**Example (allowed):**
```
Gate 4: Product Spec Locked ✅
  Sub-gate 4.1: Auxilium spec locked
  Sub-gate 4.2: Technical assessment complete
  Sub-gate 4.3: Cost analysis locked
  
Gate 5: Build Approval (NEW - added below)
```

**Example (NOT allowed):**
```
Gate 4 → Gate 3 (reordering) ❌
Gate 4 → "Product Decision" (renaming) ❌
Delete Gate 2 (retroactive) ❌
```

### Rule 2: Document Creation Protocol

**Before creating ANY new document, agent MUST:**

1. **Check REPOSITORY_ORGANIZATION_RULES.md**
   - Does it specify where this type of file goes?
   - Is it /HaiberDyn_Docs/, /operations/, or elsewhere?

2. **Search for existing content**
   - Does a file with similar content already exist?
   - Is information already in one of the 8 official docs?
   - Should an existing doc's scope be EXPANDED instead?

3. **Expand vs. Create decision**
   - ✅ If content fits in existing doc → Expand existing doc
   - ✅ If supporting doc in right location → Add to it
   - ❌ If new file just duplicates existing → Merge instead
   - ❌ Never create new file just because it's convenient

4. **Proliferation prevention**
   - ❌ NO "similar information in another file" allowed
   - ❌ NO "I'll create a new doc to explain this" without checking
   - ❌ NO document fragmentation
   - ✅ Single source of truth per topic

**Enforcement:**
- Violating this rule = knowledge fracture
- Knowledge fracture = drift (what we just prevented)
- Git commit will be rejected with explanation
- Agent must consolidate instead

### Rule 3: Official Docs vs. Supporting Docs

**Official Docs (8 only):**
- Single source of truth
- Locked (don't change without decision)
- Authoritative (people read this for answers)
- Git-tracked in main commits
- Updated only after decisions

**Supporting Docs:**
- Reference/research only
- Can be created more freely
- Must live in /HaiberDyn_Docs/operations/ or clearly marked
- Never source of truth (always defer to official)
- Can be deleted if consolidated into official

**When creating supporting doc:**
```
Location: HaiberDyn_Docs/operations/ or HaiberDyn_Docs/archive/
Header: "SUPPORTING DOCUMENTATION - Reference only, see [OFFICIAL_DOC.md] for authoritative version"
Purpose: Clear and limited
Lifetime: Understood to be temporary or supporting
```

### Rule 4: When to Expand vs. Create

**EXPAND official doc if:**
- Decision already partially documented
- Needs more detail added
- Scope needs to grow
- Related information belongs in same doc

**CREATE supporting doc if:**
- Research/analysis
- Temporary working notes
- Implementation details
- Not authoritative (always references official)

**Example:**
```
SITUATION: Need to document streamer list

WRONG: Create new file "STREAMER_TARGETS.md"
RIGHT: Expand PRODUCT_SPEC_1_AUXILIUM.md 
       → Add section "Streamer Outreach Strategy"
       → Reference in SESSION_CONTEXT.md

RESULT: One authoritative source, linked from context
```

### Rule 5: Documentation Locking

**Lock levels:**

| Level | When | How |
|-------|------|-----|
| LOCKED | After gate approval | No changes except sub-gates/expansion |
| OPEN | During development | Changes with git commits |
| REFERENCE | Supporting docs | Can be archived/deleted |

**LOCKED docs = immutable for that gate**
- Changes to locked gates require new gate
- Prevents accidentally invalidating decisions
- Maintains audit trail

### Rule 6: Git Discipline for Governance

**Every doc change must have commit explaining WHY:**

```bash
❌ WRONG:
git commit -m "Update MASTER_PLAN.md"

✅ RIGHT:
git commit -m "docs: Expand Gate 3 with cost analysis requirement

Gate 3 now includes sub-gate 3.2 (Cost Analysis).
Reason: Cost analysis needed before pricing decision in Gate 5.
Reference: Discussion with David on 2025-12-19"
```

**Commit message must:**
- Explain what changed
- Explain why it changed
- Cite any decision/discussion
- Be searchable (git log --grep="cost")

### Rule 7: No Summary-Doc Cruft (Anti-Pattern)

**THE PROBLEM:**
Agents often create "summary" or "review" docs to:
- Format markdown for readability
- Organize information temporarily
- Summarize existing content for overview
- Then these summary docs STAY in repo as permanent reference → cruft

Example of cruft pattern:
```
Session 1: Create detailed INFRASTRUCTURE_SPEC.md (authoritative)
Session 1: Create ARCHITECTURE_SUMMARY.md (to review/format it)
Session 2: ARCHITECTURE_SUMMARY.md still exists
Session 5: Two similar docs exist, confusion about which is source
Session 10: Consolidation required (knowledge fracture)
```

**THE RULE:**
- ❌ Do NOT create summary/review docs for internal formatting
- ❌ Do NOT leave temporary summary docs in repo
- ❌ Do NOT create "quick reference" versions of official docs
- ❌ Do NOT make copies to organize before committing
- ✅ Improve the original doc instead (better formatting, clearer structure)
- ✅ Delete review/summary docs immediately after using them
- ✅ Commit only the final authoritative version

**When tempted to create summary doc:**
1. STOP
2. Ask: "Does this duplicate existing content?"
3. If YES → Merge the two (don't create copy)
4. If NO → Expand the original doc with better organization
5. Commit the improved original, not a summary

**Example (WRONG):**
```
INFRASTRUCTURE_SPEC.md (detailed, technical)
    ↓ (create for review)
INFRASTRUCTURE_SUMMARY.md (simplified, "easier to read")
    ↓ (problem: now maintain 2 versions)
Result: Knowledge fragmentation
```

**Example (RIGHT):**
```
INFRASTRUCTURE_SPEC.md (detailed, technical)
    ↓ (improve formatting/structure in original)
    ├─ Add table of contents
    ├─ Organize sections better
    ├─ Add quick-reference at top
    ↓ (commit improved original)
Result: Single authoritative source, better organized
```

**Summary doc graveyard (will be consolidated):**
- ANALYSIS_SUMMARY.md → Delete (content in PHASE_1_SELECTION.md)
- ARCHITECTURE_SUMMARY.md → Delete (content in INFRASTRUCTURE_SPEC.md)
- EXECUTIVE_SUMMARY_AND_DECISION_PACKAGE.md → Delete (content in BUSINESS_PORTFOLIO.md)
- COMPLETE_DOCUMENTATION_RECONCILIATION.md → Delete (meta-document, no original content)

**Enforcement:**
- If summary doc created without original, it will be:
  1. Flagged in code review
  2. Consolidated into original
  3. Deleted
  4. Agent directed to improve original instead

### Rule 8: Document Lifecycle & Deletion Protocol

**THE PROBLEM:**
Administrative work-tracking documents (task queues, status logs, daily notes) accumulate:
- TASK_QUEUE.md (tracks 20 tasks, all completed)
- DAILY_STATUS_LOG.md (100 entries, work finished)
- SESSION_NOTES.md (historical record of completed work)
- All stay in repo as "reference" but nobody reads them
- Result: Dead documents + proliferation

**THE RULE:**
Operational documents have a lifecycle. Once work is complete, delete the tracking doc:

| Document State | Location | Action |
|----------------|----------|--------|
| **ACTIVE** (work in progress) | operations/ | Keep, update daily |
| **COMPLETED** (all tasks done) | operations/ | → DELETE source file |
| **EXCEPTION** (strategic summary) | archive/ | Move only if contains decisions |
| **Code changes** | CHANGELOG.md | Already tracked (authoritative) |

**What this means:**
- ❌ Do NOT keep completed TASK_QUEUE.md in repo
- ❌ Do NOT keep completed SESSION_NOTES.md as "reference"
- ❌ Do NOT create separate "final status" docs after work completes
- ✅ DELETE task tracking docs once work is done
- ✅ Use CHANGELOG.md as source of truth for code/feature changes
- ✅ Move only decision-bearing documents to archive/
- ✅ Administrative histories get pruned (not knowledge)

**When completing a work cycle:**
1. All tasks in TASK_QUEUE.md = done ✓
2. Check: Does this doc contain decisions/strategic value?
3. If NO → DELETE the doc (administrative only)
4. If YES → Archive it (final summary only)
5. CHANGELOG.md captures the actual code changes (that stays)
6. Result: Clean repo, valuable history in CHANGELOG

**Example (WRONG - keeps dead docs):**


<!-- BLOCK_SEPARATOR -->

# Rule 8: Document Lifecycle & Deletion Protocol

> **TAGS**: operations/documentation (1.00), technical_architecture/integration (0.20), ai_compatibility/requirements (0.10)

> **TYPE**: ambiguous

```
Session 1: Create TASK_QUEUE.md (track Phase 0 build tasks)
Sessions 1-5: Update TASK_QUEUE.md (tasks being done)
Session 5 end: All Phase 0 tasks complete ✅
Session 6+: TASK_QUEUE.md still in operations/ (historical record)
Result: Dead document + operational clutter
```

**Example (RIGHT - prunes after completion):**
```
Session 1: Create TASK_QUEUE.md (track Phase 0 build tasks)
Sessions 1-5: Update TASK_QUEUE.md (tasks being done)
Session 5 end: All Phase 0 tasks complete ✅
Session 6: DELETE TASK_QUEUE.md (work done, administrative doc no longer needed)
           CHANGELOG.md already has code changes from those 5 sessions
Result: Clean operations/, relevant history preserved in CHANGELOG
```

**Administrative vs. Strategic Documents:**
- **Delete after completion:** Task queues, daily status logs, session notes, work tracking, sprint boards
- **Archive if valuable:** Final sprint retrospective, decision logs (but only if they changed strategy)
- **Always keep in CHANGELOG.md:** Code changes, feature additions, bug fixes (authoritative)

**Enforcement:**
- When work cycle completes, check operations/ folder
- Dead documents (no active tasks, all completed) = DELETE
- Question: "Does this contain strategic value?"
  - If NO → DELETE
  - If YES → Move to archive/ with header "HISTORICAL - Strategic decisions from Phase X"
- CHANGELOG.md is never deleted (canonical history)

---

## DECISION TREE (Document Creation)

```
I want to document something new
         ↓
Is it a gate/decision? (major change)
    ├─ YES → Update MASTER_PLAN.md + SESSION_CONTEXT.md
    │
    └─ NO → Does similar content already exist?
         ├─ YES → Expand existing doc (don't duplicate)
         │
         └─ NO → Is it supporting research?
              ├─ YES → Create in HaiberDyn_Docs/operations/
              │        Mark as "Supporting" in header
              │
              └─ NO → Check REPOSITORY_ORGANIZATION_RULES.md
                   ├─ Rules say where it goes
                   │
                   └─ Create there with clear purpose/temporary status
```

---

## DECISION TREE (When You Need Information)

```
Do I need to know...?

"What's the strategy?"
  → Read: MASTER_PLAN.md

"Why these 3 products?"
  → Read: BUSINESS_PORTFOLIO.md + PHASE_1_SELECTION.md

"How many weeks for Phase 1?"
  → Read: PHASE_1_SELECTION.md

"What Discord commands are we building?"
  → Read: INFRASTRUCTURE_SPEC.md

"What's the Auxilium plan?"
  → Read: PRODUCT_SPEC_1_AUXILIUM.md

"Where are we in the gates?"
  → Read: MASTER_PLAN.md + SESSION_CONTEXT.md

"Is decision X made?"
  → Search the 8 official docs
  → If not found → Ask Haiku

"Should I do X?"
  → Check constraints in MASTER_PLAN.md
  → Check phase timeline in PHASE_1_SELECTION.md
  → If not explicitly allowed → Ask Haiku
```

---

## FILE SIZES & READING TIME

| Doc | Size | Read Time | Frequency |
|-----|------|-----------|-----------|
| MASTER_PLAN.md | ~3K | 8 min | Every session |
| SESSION_CONTEXT.md | ~3K | 5 min | Every session |
| BUSINESS_PORTFOLIO.md | ~2K | 5 min | When evaluating |
| PHASE_1_SELECTION.md | ~2.5K | 6 min | Weekly |
| INFRASTRUCTURE_SPEC.md | ~4K | 10 min | Reference |
| PRODUCT_SPEC_1.md | ~5K | 12 min | Reference |
| PRODUCT_SPEC_2.md | TBD | TBD | Phase 2+ |
| PRODUCT_SPEC_3.md | TBD | TBD | Phase 2+ |
| **Total** | **~22K** | **~40 min** | **Every session** |

**"Loading context takes 40 minutes?" No.**

**Real workflow:**
1. Skim MASTER_PLAN + SESSION_CONTEXT (5 min)
2. Search for what you need (2 min)
3. Continue working (immediately)

**Only read full docs when context says you should.**

---

## WHAT'S NOT ALLOWED

❌ Create new planning docs without it being one of these 8  
❌ Store decisions in scattered files  
❌ Use email/chat as authoritative (it's not)  
❌ Have conflicting information in different docs  
❌ Update an official doc without git commit  
❌ Debate settled decisions (check MASTER_PLAN.md)  
❌ Add "just for reference" docs to root directory

---

## GIT WORKFLOW FOR OFFICIAL DOCS

```bash
# Before updating an official doc:
git pull  # Get latest

# Edit the doc
nano HaiberDyn_Docs/MASTER_PLAN.md

# Verify changes make sense
git diff HaiberDyn_Docs/MASTER_PLAN.md

# Commit with clear message
git commit -m "docs: Update MASTER_PLAN.md - [what changed and why]"

# Push
git push

# Others pull to get latest
git pull
```

**Important:** Never edit official docs in multiple places.  
**Always pull before editing.**  
**Always commit with clear message.**

---

## WHEN TO CREATE NEW OFFICIAL DOCS

**Only add to the 8 if:**
1. It's a major gate output (like PRODUCT_SPEC_1)
2. It contains decisions that affect multiple teams
3. It will be referenced repeatedly (not one-time use)
4. It's locked (doesn't change frequently)

**Otherwise:** Put it in HaiberDyn_Docs/operations/ or reference section.

---

## VERSION HISTORY

| Date | Status | Change |
|------|--------|--------|
| 2025-12-19 | ✅ CREATED | Initial governance doc + 8-doc set defined |
| 2025-12-19 | ✅ UPDATED | After root cleanup + context reset |

---

## RELATED DOCUMENTS

**Session Refresh Protocol:**  
See `SESSION_REFRESH_PROTOCOL.md` for how to load context at session start.

**Repository Organization:**  
See `REPOSITORY_ORGANIZATION_RULES.md` for where files should live.

---

## SIGN-OFF

**This governance policy:**
- ✅ Defines 8 official documents (single source of truth)
- ✅ Establishes gate modification rules (prevents retroactive changes)
- ✅ Requires pre-creation checks (prevents proliferation)
- ✅ Enforces git discipline (maintains audit trail)
- ✅ Git-tracked and enforced before every session
- ✅ Reference for preventing drift

**When in doubt:**
1. Check DOCUMENTATION_GOVERNANCE.md (this file)
2. Refer to the 8 official documents
3. Use decision tree to determine if new doc needed
4. Search existing content before creating

**When making decisions:**
1. Add to appropriate official doc (with git commit)
2. Include "why" in commit message
3. Update SESSION_CONTEXT.md
4. Mark any supporting docs as temporary

**When next session starts:**
1. Run SESSION_REFRESH_PROTOCOL (5 minutes)
2. Load MASTER_PLAN.md + SESSION_CONTEXT.md
3. Continue from exactly where we left off

---

**Governance Status:** Active  
**Updated:** 2025-12-19  
**Authority:** Haiku (enforced by agents, validated by users)  
**Enforcement:** Git commits require adherence

