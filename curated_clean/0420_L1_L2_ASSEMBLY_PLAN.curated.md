<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/L1_L2_ASSEMBLY_PLAN.md
PROCESSED: 2026-01-17T16:55:26.808860
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/implementation (1.00), state_management/requirements (0.50)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# L1_L2_ASSEMBLY_PLAN.md

**Date**: December 30, 2025  
**Status**: PHASE 1 COMPLETE - Modified GLUE code. Ready for Phase 2 execution.  
**Objective**: Assemble navigable L1 (Vision) and L2 (Architecture) documents from fragmented HKB output

---

## Current Problem

- GLUE C-E produced 4,800-6,000 fragmented files (one per source document, hashed naming)
- Unusable for authoring and review
- Git tracking 10k+ file changes due to fragmentation
- Need consolidated, semantically-named, concept-driven structure

## Solution Approach

**Concept-Driven Splitting**: Break on natural topic/header boundaries, not arbitrary size limits.

Each file contains ONE coherent concept. Slight overruns acceptable where concept naturally warrants it.

---

## Target Structure: ~26-31 Files Total (23 Subsystems)

### Subsystem Breakdown

#### Core Platform (12 subsystems) → ~28 files
Memory, Security, Agent, Technical_Architecture, Operations, State_Management, Task, Business_Vision, Admin, Logic_Flows, Polaris, Tools

#### Products (1 subsystem, 3 components) → ~2 files
NaturalAssistant (Core: Voice Assistant + Addons: Auxilium, Senior Health, Mental Health, Fitness)

#### Discord Application (1 subsystem) → ~1 file
Discord_Assistant (reuses NaturalAssistant tech)

#### Original Projects (7 subsystems) → ~7 files
AI_Compatibility, AI_Deception, AI_vs_AI, Clone_Interviewer, RPG_Optimizer, Video_Analysis, Innovation_Engine

#### UNCATEGORIZED (1 subsystem) → ~1 file
Miscellaneous content to be reclassified

**Total**: 12 + 1 + 1 + 7 + 1 = **23 subsystems → 26-31 HKB files**

### L1/L2 Structure (FINAL TARGET)

---

## Complete Assembly Workflow: 5 Phases

### Phase 0: Clean Previous Run & Reset
**Goal**: Remove fragmented output, prepare for fresh GLUE C-E execution

- **Delete doubled path**: `rm -rf HaiberDyn-Authority/HaiberDyn-Authority/HKB/`
- **Delete original HKB**: `rm -rf HaiberDyn-Authority/HKB/`
- **Clean git tracking**: `git status` to verify state, then `git clean -fd` or selective discard
- **Verify doubled path deleted**: `ls HaiberDyn-Authority/ | grep HaiberDyn-Authority` should return empty
- **Create fresh HKB directory**: `mkdir -p HaiberDyn-Authority/HKB`

**Output**: Clean slate, no fragmented files, git state cleared

---

### Phase 1: Modify GLUE Code for Consolidated Output
**Goal**: Update GLUE pipeline to output semantic-named consolidated files by category, not per-document fragments

**Output Design (Critical)**:
```
HaiberDyn-Authority/HKB/
├── {subsystem}/
│   ├── {category}.vision.md      (consolidates ALL source docs in this category)
│   └── {category}.detail.md      (full provenance + details)
```

**Example**:
```
Memory/ARCHITECTURE.vision.md     ← Single file contains ALL architecture source docs merged
Memory/ARCHITECTURE.detail.md     ← Same, with full provenance tables
Memory/PHILOSOPHY.vision.md
Memory/PHILOSOPHY.detail.md
```

**Files to modify**:

1. **glue_writer.py**
   - Current: Writes to `HKB/{subsystem}/{category}/{vision|detail}/doc_{filename}_{hash}.{vision|detail}.md` (per-document)
   - Target: Writes to `HKB/{subsystem}/{category}.vision.md` + `HKB/{subsystem}/{category}.detail.md` (per-category)
   - Change: Consolidate all source documents within a category into 1 vision + 1 detail file pair
   - Implementation: Group source documents by subsystem → category, merge content, write single files

2. **glue_recomposer.py**
   - Current: Generates document IDs with hash suffix (`doc_{filename}_{hash8}`)
   - Target: Remove hash suffix entirely
   - Change: File naming becomes **semantic only** — category name replaces document ID
   - Implementation: Filenames are `{category}.vision.md` and `{category}.detail.md`, not hash-based
   - Provenance: Track source document boundaries INSIDE files (section headers with source markers)

3. **glue_vision.py & glue_detail.py**
   - Verify: Ensure "preserve full content" mode is active (no truncation, no summarization)
   - Verify: Provenance tables include source document names
   - No changes needed if compression gates already fixed

**Code Review Points**:
- ✅ Confirm write paths use absolute paths (no relative path bugs)
- ✅ Ensure vision + detail files contain full knowledge (no compression)
- ✅ Verify provenance tracking marks source document boundaries within consolidated files
- ✅ Verify no per-document file splitting — one file per category maximum

**Output**: Modified GLUE pipeline ready for fresh run (26-31 consolidated files across 23 subsystems)

---

### Phase 2: Execute GLUE C-E with Modified Code
**Goal**: Generate consolidated, semantically-named HKB output (26-31 files target)

**Execution steps**:

1. **Fix shell script path** (if using run_remaining_subsystems.sh)
   - Change: `--hkb-root HaiberDyn-Authority/HKB` → `--hkb-root "$BASEDIR/HKB"` (absolute path)

2. **Run GLUE on all 13 subsystems**:
   - Business_Vision, Admin, Agent, Logic_Flows, Memory, Operations, Polaris, Security, State_Management, Task, Technical_Architecture, Tools, UNCATEGORIZED
   - Command: `python glue_main.py --subsystem {subsystem} --mode c-e --substrate-root /path --hkb-root /path/HKB`
   - Redirect output to file: `> /tmp/glue_{subsystem}.log 2>&1`

3. **Monitor output**:
   - Verify no WSL crashes (logs written to files, not terminal)
   - Verify files appear in `HaiberDyn-Authority/HKB/` (correct path, not doubled)
   - Verify file count approaches target (~26-31 files, not 4,800+)

4. **Validate output structure**:
   - List HKB directory: Should show {subsystem}/{category}.vision.md and {subsystem}/{category}.detail.md files
   - Sample one consolidated file: Verify it contains multiple source documents merged with clear boundaries
   - Check file sizes: Reasonable consolidation (not 1KB fragments, not 100MB+ monsters)

**Output**: Clean, consolidated HKB ready for L1/L2 assembly

---

### Phase 3: Load & Consolidate for L1/L2
**Goal**: If Phase 2 produces acceptable output, prepare for L1/L2 assembly

- Read consolidated files from `HaiberDyn-Authority/HKB/`
- Group by subsystem (already done by GLUE)
- Identify natural topic boundaries within each category (may already be clear from consolidated structure)

**Output**: Subsystem-level knowledge consolidated and ready for L1/L2 hierarchy

---

### Phase 4: Build L1 Root & L2 Documents
**Goal**: Create navigable, concept-driven L1/L2 structure with topic-based splitting

1. **Build L1_SYSTEM_VISION.md**
   - Introduction to entire system
   - Table of contents with links to all 23 L2 subsystem docs
   - High-level strategic overview

2. **Build L2 Subsystem Documents** (23 total):
   - Read each subsystem's consolidated category files from HKB
   - Identify natural topic/header breaks WITHIN categories
   - Create topic-driven files (e.g., Memory_Temporal.md, Memory_Storage.md)
   - Include backlinks to L1 and forward-links to related L2 docs
   
   **Example - Memory subsystem breaks into topics**:
   ```
   L2/Memory_Temporal.md          ← Topic: Temporal awareness (from Memory/PHILOSOPHY + ARCHITECTURE)
   L2/Memory_Storage.md            ← Topic: Storage architecture (from Memory/ARCHITECTURE + OPERATIONS)
   L2/Memory_Grounding.md          ← Topic: Grounding memories (from Memory/PHILOSOPHY + RESEARCH)
   L2/Memory_Integration.md        ← Topic: Cross-domain integration (from Memory/ARCHITECTURE)
   ```
   
   All 23 subsystems similarly broken by natural topic boundaries.

**Key Difference from Phase 2**:
- Phase 2 consolidates at CATEGORY level (`Memory/ARCHITECTURE.vision.md`)
- Phase 4 further breaks at TOPIC level (`Memory_Temporal.md`, `Memory_Storage.md`) for L1/L2 navigation

**Output**: L1 root + 23-30 L2 concept-driven docs with clear navigation

---

### Phase 5: Cross-Link & Validate
**Goal**: Ensure navigation integrity and completeness

- Verify all backlinks work (L1 → L2, L2 → L2 cross-references)
- Check for orphaned content (nothing excluded)
- Validate navigation flow (hierarchical, intuitive)
- Build cross-reference index (optional: topic cross-index, glossary)
- Test reading paths (start from L1, navigate to specific topic, verify clarity)

**Output**: Complete, validated L1/L2 knowledge structure

---

## Key Design Decisions

✅ **Concept-first naming**: Files named for content, not sequence or hash
✅ **Natural boundaries**: Split where topics naturally end, allow overruns where warranted
✅ **Semantic navigation**: L1 → L2 subsystem → L2 concept docs with clear linking
✅ **Consolidated subsystems**: 23 subsystems total (12 core + 3 products + 8 projects/original)
✅ **Minimal files**: Target ~25-30 files (vs 4,800+) for manageability
✅ **Human readable**: No hash identifiers, clear hierarchy

---

## Inputs

- Source: `HaiberDyn-Authority/HaiberDyn-Authority/HKB/` (fragmented, hashed files)
- Guidance: GLUE A-B outputs (spans_index.json, conceptual_groups.json per subsystem)
- Context: Project definitions, original 9 projects list, product ecosystem documentation

## Outputs

- `HaiberDyn-Authority/L1_SYSTEM_VISION.md` (1 root)
- `HaiberDyn-Authority/L2/` directory (~23-25 concept-driven docs)
- Navigation index with cross-references
- Backlink validation report

---

## Known Issues to Resolve Before Execution

1. **Doubled HKB path**: GLUE wrote to `HaiberDyn-Authority/HaiberDyn-Authority/HKB/` due to relative path bug
   - Must consolidate from doubled location
   - Do NOT delete doubled location until verified content is extracted

2. **Fragmented source**: 4,800+ files to consolidate
   - Requires smart grouping (subsystem → category → concept)
   - Cannot manually process; need consolidation algorithm

3. **Git state**: 10k+ tracked changes from fragmentation
   - Will need cleanup after consolidation
   - Or: move consolidated output to new location, clean up old fragmented files

4. **Missing subsystem buckets**: Original UNCATEGORIZED data needs reclassification
   - NaturalAssistant + addons (product family)
   - Discord Assistant (product application)
   - 7 original projects (archived/reference projects)

---

## Next Steps

When ready to proceed from PLAN MODE:

**Phase 0**: Clean previous fragmented output and reset git state
**Phase 1**: Modify GLUE code to consolidate at category level instead of per-document
**Phase 2**: Execute GLUE C-E on all 13 subsystems with consolidated output
**Phase 3**: Load consolidated HKB and prepare for L1/L2 assembly
**Phase 4**: Build L1 root and 23 L2 subsystem documents
**Phase 5**: Validate cross-links and complete navigation

---

**Status**: Ready for review and approval before execution begins.

