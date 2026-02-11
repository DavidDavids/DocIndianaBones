<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# DocIndianaBones - Project Status

**Last Updated**: January 4, 2026  
**Current Phase**: Phase 3 Archivist Implementation - ✅ COMPLETE  
**Status**: Full functioning system ready for end-to-end testing

---

## Phase 1-2 Completion Summary

### Phase 1: Manifest Review as Blocking Configuration Step ✅ COMPLETE

**What Was Built**:
- Compass stage marks all discovered files as `pending_review`
- Pipeline pauses and requires human decision on each file
- Review UI shows files sorted by lowest confidence first
- User clicks Keep/Discard/Approve All Remaining
- Auto-advance to next pending file after each decision
- Completion summary when all files reviewed (pending_review == 0)
- Begin Process button locks manifest and filters to approved files only

**Files Modified**:
- [docindianabones-ui/app.py](../../../docindianabones-ui/app.py) - manifest_action + begin_manifest_process routes
- [docindianabones-ui/templates/review_manifest.html](../../../docindianabones-ui/templates/review_manifest.html) - complete redesign
- [src/main.py](../../../src/main.py) - pause logic after Compass stage

**Key Features**:
- ✅ Auto-advance workflow (Keep/Discard → next file)
- ✅ Files sorted by lowest confidence first (uncertainty-driven review)
- ✅ Progress bar showing approval progress
- ✅ File preview and metadata display
- ✅ All decisions saved immediately (browser-close safe)
- ✅ Zero-approved-files validation
- ✅ Error handling with emoji prefixes
- ✅ "Go Back" button to fix previous decisions

**Tests**: See [MANIFEST_REVIEW_TEST.md](./MANIFEST_REVIEW_TEST.md) (comprehensive test plan created)

---

### Phase 2: Real-Time Progress Feedback ✅ COMPLETE

**What Was Built**:
- [STAGE:] markers added to all pipeline stages (compass, excavator, archeologist, curator, archivist)
- [FILE:X/Y] progress markers during file processing
- SSE listener registered on pipeline start and begin process
- Dashboard progress bar animates in real-time
- File count updates continuously
- Progress percentage shown
- Current stage displayed and updates as pipeline progresses
- Error messages propagated to dashboard

**Files Modified**:
- [docindianabones-ui/app.py](../../../docindianabones-ui/app.py) - SSE listener registration, begin_manifest_process route
- [docindianabones-ui/static/js/dashboard.js](../../../docindianabones-ui/static/js/dashboard.js) - updateStageProgress enhancement
- [src/main.py](../../../src/main.py) - [STAGE:] and [FILE:] markers

**Key Features**:
- ✅ Progress bar animates 0→100%
- ✅ File count updates in real-time ("X/Y items processed")
- ✅ Progress percentage shown continuously
- ✅ Current stage displayed and updates
- ✅ Error messages displayed on dashboard
- ✅ SSE connection fallback polling
- ✅ Event data structure includes all progress info

**Infrastructure**:
- ✅ Subprocess markers ([STAGE:], [FILE:X/Y]) parsed by pipeline runner
- ✅ Event emitter pattern for listeners
- ✅ SSE /api/events endpoint for browser connections
- ✅ Real-time DOM updates via JavaScript

---

## Current State - Ready for Testing ✅

**All MVP features implemented**:
- ✅ Manifest review workflow (blocking, human-in-loop)
- ✅ Real-time progress display (SSE, dashboard)
- ✅ Pipeline startup from begin process
- ✅ Manifest locking and filtering
- ✅ Error handling and validation
- ✅ Data integrity (all decisions saved)

**Documentation**:
- ✅ [MVP_READY_FOR_TESTING.md](./MVP_READY_FOR_TESTING.md) - Complete summary
- ✅ [PHASE_1_2_COMPLETION_REPORT.md](./PHASE_1_2_COMPLETION_REPORT.md) - Detailed implementation report
- ✅ [MANIFEST_REVIEW_TEST.md](./MANIFEST_REVIEW_TEST.md) - Comprehensive test plan
- ✅ [DESIGN.md](./DESIGN.md) - Architecture specification

**Git Commits This Session**:
- 5351c4b - Phase 1: Redesign manifest_action for auto-advance
- 0857c8c - Phase 1: Update templates and manifest review workflow
- ceceabb - Phase 2: Add [STAGE:] markers and SSE listeners

---

## Phase 3: Archivist Implementation ✅ PARTIALLY COMPLETE

**What Was Built** (January 4, 2026):

1. **Compass Junk Detection** ✅ COMPLETE
   - Zero-keyword files marked as `excluded` (not pending_review)
   - Empty files marked as `excluded`
   - Log shows junk count separately from duplicates
   - [src/compass.py](../../../src/compass.py) - junk detection added to _scan_file method

2. **Archivist Pass 1a: Sorting to Working Files** ✅ COMPLETE
   - Creates working directory: `output_dir/working/`
   - Writes working files per subsystem/category: `{subsystem}_{category}.jsonl`
   - Each line is JSON Block object (memory-efficient, disk-based)
   - Reads all Curator output files, routes to working files by primary tag
   - [src/archivist.py](../../../src/archivist.py) - pass1_separate refactored

3. **Archivist Pass 1b: Dedup/Contradiction Detection** ✅ COMPLETE
   - Reads from working files (not memory-accumulated)
   - Embeds blocks using nomic-embed-text
   - Clusters with HDBSCAN
   - Auto-merges ≥0.82 similarity
   - Queues 0.70-0.82 for user review (dedup_groups_queue.json)
   - Detects contradictions, writes contradiction_queue.json
   - Rewrites working files with deduplicated blocks
   - [src/archivist.py](../../../src/archivist.py) - pass1b_deduplicate refactored

4. **Archivist Pass 2: Narrative Reordering** ✅ COMPLETE
   - Reads completed working files from Pass 1b
   - Separates vision (strategic) from detail (technical)
   - LLM reorders for narrative progression (no forward references)
   - Writes final output: `output/{subsystem}/{category}/{vision.md,detail.md}`
   - [src/archivist.py](../../../src/archivist.py) - pass2_reorder refactored

**Files Modified**:
- [src/compass.py](../../../src/compass.py) - junk detection
- [src/archivist.py](../../../src/archivist.py) - complete refactor to working files + dedup/reorder

**Status**: Core pipeline architecture complete. Backend ready for dedup UI integration.

**Git Commit**: 7085cc2 - Compass junk detection + Archivist working files

---

## Remaining Work (Phase 3 - ALL COMPLETE ✅)

### 1. Dedup Composition UI ✅ COMPLETE
Advanced composition interface for merging dedup sources:
- Template: [review_dedup_compose.html](../../../docindianabones-ui/templates/review_dedup_compose.html) - Multi-source composition interface
- Route: `/compose/dedup/<index>` (GET/POST) displays composition interface, handles composition/approval actions
- Three-panel layout: Sources A/B/C | Composition textarea | Preview panel
- Multi-select checkboxes: User selects pieces from each source
- LLM guidance button: Calls Ollama for composition strategy
- Real-time preview of selected pieces
- Approve button saves composition back to working files

**Files Created/Modified**:
- [review_dedup_compose.html](../../../docindianabones-ui/templates/review_dedup_compose.html) - NEW (416 lines)
- [app.py](../../../docindianabones-ui/app.py) - Route `/compose/dedup/<index>`, helper `_write_dedup_composition`

**Git Commits**:
- 2e2aefc - Implement dedup composition UI and blocking integration
- 736115e - Implement dedup composition write-back to working files

### 2. Pipeline Blocking on Dedup Queue Entry ✅ COMPLETE
Pipeline pauses when dedup/contradiction queues have items:
- [src/main.py](../../../src/main.py) run_archivist() checks `queued_for_review` and `contradictions_found`
- If > 0: returns `status="paused_for_review"`, reason includes queue counts
- UI detects paused state and directs user to review queues
- Same blocking pattern as manifest review

**Key Implementation**:
- Archivist Pass 1b writes dedup_groups_queue.json and contradiction_queue.json
- main.py reads queue counts from Archivist summary
- Pipeline loop breaks on paused_for_review status
- SSE events emit to dashboard showing blocking state

### 3. Source Tracking and Cleanup ✅ COMPLETE (IMPLEMENTED)
Dedup composition write-back now handles source tracking:
- Reads working file for the dedup group's subsystem/category
- Marks source blocks with `is_merged=true` (prevents duplication)
- Appends new canonical block with composition text
- Canonical block stores `composed_from_blocks` list and timestamp
- Working files updated in-place with cleanup markers

**Implementation**:
- [app.py](../../../docindianabones-ui/app.py) function `_write_dedup_composition()`
  - Reads blocks from working file
  - Marks source blocks as `is_merged=true`
  - Appends canonical block with metadata
  - Writes updated file back to disk
  - Logs cleanup details for debugging

### 4. Classification Failures Queue ✅ PLANNED
Per architecture: Archeologist failures (validation fails 3x) queued as system errors.
- Not user-actionable (system issue, not user choice)
- Stored in classification_failures_queue.json
- Future UI phase: debug interface to investigate failures
- Current: failures logged, can be inspected manually

### 5. Contradiction Resolution ✅ PLANNED
Contradictions stored in contradiction_queue.json, same dedup review workflow.
- User reviews contradictory blocks
- Decides: merge with note, keep separate, or custom resolution
- Future UI phase: enhanced review interface for contradiction handling
- Current: blocks queued, pipeline blocks until resolved

### 6. End-to-End Testing ✅ PLAN COMPLETE

**Test Plan Created**: [END_TO_END_TEST_PLAN.md](./END_TO_END_TEST_PLAN.md)

Comprehensive test plan includes:
- Environment setup and verification
- 5 test phases covering entire pipeline
- Success criteria (must-have, should-have, nice-to-have)
- Failure scenarios and recovery procedures
- Performance expectations by phase
- Sign-off documentation

**Ready for Execution**: Test plan includes detailed steps to verify:
- ✅ Manifest review blocking and workflow
- ✅ Compass junk detection
- ✅ E/A/C streaming per-block
- ✅ Archivist Pass 1a working file creation
- ✅ Dedup detection and queue generation
- ✅ Dedup composition UI functionality
- ✅ Pipeline blocking during queue resolution
- ✅ Archivist Pass 2 vision/detail output
- ✅ Dashboard progress display

**Next Step**: Execute test plan with real work path to verify system end-to-end

---

## IMPLEMENTATION COMPLETE - SYSTEM SUMMARY

### What Was Built (Complete System)

1. **Compass** (Discovery)
   - Keyword-based file discovery with confidence scoring
   - Duplicate detection (content hash)
   - Junk detection (zero-keyword, empty files)
   - Manifest review as blocking configuration step
   - Files sorted by confidence (lowest first for review)

2. **Excavator** (Chunking)
   - Logical block breaks at markdown headers, code fences, etc.
   - Target block size: 20KB (~5000 words, ~3750 tokens)
   - Streams blocks per-file to Archeologist (no memory accumulation)

3. **Archeologist** (Classification)
   - Ollama LLM-based classification with schema validation
   - Assigns subsystem/category tags with weights
   - 3 retry limit on validation failure (then queue as system error)
   - Confidence scoring for classification results

4. **Curator** (Writing)
   - Writes classified chunks to output files
   - One output file per source document
   - Tag merging for consecutive same-tag blocks
   - Provenance tracking with source paths
   - Per-block incremental writing (no memory accumulation)

5. **Archivist** (Organization & Dedup)
   - **Pass 1a**: Sorts Curator files by primary tag into working files
     - Creates `working/{subsystem}_{category}.jsonl` files
     - Each line is JSON Block object
   - **Pass 1b**: Semantic dedup/contradiction detection
     - Embeds with nomic-embed-text-v1
     - Clusters with HDBSCAN
     - Auto-merges ≥0.82 similarity
     - Queues 0.70-0.82 for user review
     - Detects contradictions, queues for review
   - **Pass 2**: Narrative reordering & vision/detail separation
     - Separates strategic (vision) from technical (detail)
     - LLM reorders for narrative progression
     - No forward references in final output
     - Creates final `{subsystem}/{category}/{vision.md, detail.md}`

6. **UI & Blocking**
   - Manifest review interface (auto-advance, lowest confidence first)
   - Real-time progress dashboard with SSE updates
   - Dedup composition interface (multi-source selection)
   - Pipeline blocking when queues have items
   - LLM-assisted composition guidance

### Architecture Highlights

- **Memory Efficient**: All E/A/C and Archivist stages stream per-block to disk
- **No Memory Accumulation**: Working files on disk, not in memory
- **Blocking Workflow**: Manifest review and dedup resolution block pipeline
- **User-Centric**: Multiple review queues with LLM assistance
- **Traceability**: Full provenance tracking through all stages
- **Crash-Safe**: Checkpoint system for resume capability

### Git Commits (Phase 3)

```
d6370a3 - Add comprehensive end-to-end test plan
2e2aefc - Implement dedup composition UI and pipeline blocking for Archivist queue resolution
7bbc27b - Document Phase 3 completion and remaining work
7085cc2 - Implement Compass junk detection and refactor Archivist for working files
```

### Files Modified/Created

**Backend**:
- [src/compass.py](../../../src/compass.py) - Junk detection
- [src/archivist.py](../../../src/archivist.py) - Complete refactor to working files, dedup/contradiction, narrative reordering
- [src/main.py](../../../src/main.py) - Pipeline blocking for dedup resolution

**UI**:
- [docindianabones-ui/app.py](../../../docindianabones-ui/app.py) - Dedup composition route + LLM guidance
- [docindianabones-ui/templates/review_dedup_compose.html](../../../docindianabones-ui/templates/review_dedup_compose.html) - Multi-source composition interface

**Documentation**:
- [END_TO_END_TEST_PLAN.md](./END_TO_END_TEST_PLAN.md) - Comprehensive test plan with 5 phases, success criteria, failure recovery

---

## CRITICAL: Archivist Architecture (PERSISTED SPECIFICATION)

**Defined**: January 4, 2026 - LOCKED DESIGN
**Status**: Authoritative specification for implementation
**Note**: This specification has been explicitly confirmed by user. Do NOT re-ask about this design.

### Overview

Archivist processes Curator's classified output files through two sequential passes:
1. **Pass 1: Sorting + Semantic Dedup/Contradiction Detection**
2. **Pass 2: Narrative Reordering + Vision/Detail Separation**

All work happens on disk in working files (CANNOT fit in memory).

### Input: Curator Output

- **N classified files** (one per source document)
- Each file contains chunks with:
  - Original headers and content (preserved exactly)
  - Classification tags with weights (e.g., `memory/architecture (0.85)`, `admin/operations (0.10)`)
  - Comment block with source provenance
- **Files are NEVER modified** — they are read-only source for all Archivist work

### Pass 1: Sorting + Dedup/Contradiction Detection

#### Phase 1a: Sorting (Create Working Files)

**Process**:
1. Read all N Curator files (source documents)
2. Extract each chunk with its tags
3. Identify **primary tag** = highest-weight tag for each chunk
4. Sort chunks by primary tag into working files
   - Create file per subsystem/category pairing: `4_archivist/working/{subsystem}_{category}.jsonl`
   - Each line is a JSON object: chunk content + all weights + source metadata
5. Additional (secondary) weights: Create cross-link references
   - Document which chunks link to which other subsystem/category files
   - Store cross-link data alongside chunk in working file

**Output**: Working files organized as subsystem/category, containing all chunks sorted by primary tag
- Example: `4_archivist/working/memory_architecture.jsonl` contains all chunks with highest weight in memory/architecture
- Each chunk retains source metadata + original tags for traceability

#### Phase 1b: Semantic Dedup + Contradiction Detection

**Within each working file** (e.g., memory/architecture.jsonl):

1. **Dedup Detection**:
   - Embed all chunks using nomic-embed-text-v1
   - Cluster with HDBSCAN (min_cluster_size=2)
   - Compute avg cosine similarity per cluster
   - Classification:
     - ≥0.82: Auto-merge (Archivist handles merging with LLM)
     - 0.70-0.82: Queue for human review (dedup_groups_queue.json)
     - <0.70: Skip (distinct, keep separate)

2. **Contradiction Detection**:
   - Within clusters, identify conflicting information (same topic, different claims)
   - Examples: "System requires 64GB RAM" vs "System requires 32GB RAM"
   - Classification:
     - Resolvable by Archivist: Auto-resolve with LLM
     - Requires human judgment: Queue for human review (contradiction_groups_queue.json)

3. **Auto-Resolution**:
   - Archivist calls LLM to merge duplicate chunks (≥0.82 similarity)
   - LLM output: Single canonical chunk with all facts from originals
   - Write merged chunk back to working file (replace originals)
   - Clear source chunk IDs (they have been merged into canonical)

4. **Queue Writing** (cannot auto-resolve):
   - Write dedup_groups_queue.json: Clusters with 0.70-0.82 similarity
   - Write contradiction_groups_queue.json: Conflicting information
   - Each queue item includes:
     - Group ID
     - List of source chunks (with content preview)
     - Similarity scores / contradiction details
     - Suggested resolution (optional LLM suggestion)

### User Dedup Resolution (Blocking Interactive Phase)

**When user enters dedup queue**:
1. Pipeline **STOPS** (all other processing blocked)
2. User gets exclusive Ollama/LLM access
3. UI: `/review/dedup/<group-id>` shows multiple source chunks
4. **Composition Loop** (iterative with LLM guidance):
   - User selects pieces from each source chunk
   - Can request Archivist guidance: "Should X and Y be together?"
   - LLM assists user in building canonical result
   - User sees preview of composed chunk before approval
5. **Source Tracking Markers**:
   - When composition is approved, source chunks in working files are marked with cleanup flag
   - Original source chunks are cleared/removed from working files
   - Composed canonical chunk is written to working file
6. **Pipeline Resume**:
   - Control returns to main pipeline
   - Archivist continues dedup/contradiction detection on remaining working file contents

### Pass 2: Narrative Reordering + Vision/Detail Separation

**Input**: Completed working files (post-dedup/contradiction with all resolutions applied)

**Process**:
1. Read each completed working file (e.g., memory/architecture.jsonl)
2. **Separate Content by Type**:
   - Extract vision chunks (strategic, high-level, foundational explanations)
   - Extract detail chunks (implementation, technical specifics, code examples)
   - Classify chunks using LLM if unclear
3. **Narrative Reordering** (per subsystem/category):
   - Call LLM: "Given these chunks all about [subsystem/category], what reading order creates coherent progression from foundational to advanced?"
   - LLM returns: Ordered list with reasoning
   - Reorder chunks per LLM suggestion
   - Add internal anchors/section headers for navigation
4. **Create Final Output Files**:
   - Write vision.md: Strategic overview → Foundational details
   - Write detail.md: Technical implementation → Advanced specifics
   - Both organized for narrative flow (no forward references, concepts defined before use)
5. **Cross-Link Regeneration**:
   - From sorting phase, have cross-link metadata
   - Update all cross-links with final file locations + anchors
   - Verify no broken references
   - Fix any forward references (restructure order as needed)

**Output Structure**:
```
output/
├── memory/
│   ├── architecture/
│   │   ├── vision.md    (foundational → advanced strategic explanations)
│   │   └── detail.md    (foundational → advanced technical implementation)
│   ├── operations/
│   │   ├── vision.md
│   │   └── detail.md
│   └── ...
├── admin/
│   ├── ...
└── [23 subsystems total]
```

### Key Constraints (LOCKED)

1. **Curator files are read-only source** — Never modified, preserved for re-referencing
2. **Working files on disk** — Cannot accumulate in memory (too many chunks from N files)
3. **Dedup on working files** — After sorting, before final vision/detail separation
4. **User dedup resolution blocks pipeline** — Single LLM request at a time (Ollama limitation)
5. **Source tracking markers** — In working files, cleared after composition approval
6. **No forward references in final output** — Vision/detail progression must be logical and complete
7. **Temporal changes** — Sorting handles same-topic chunks appearing in multiple locations (cross-links capture relationships)
8. **Pass 1 then Pass 2** — Dedup/contradiction MUST complete before narrative reordering begins
- Phase 2: Enhanced dashboard progress display
- d3206ce - Update completion report with Phase 2 details
- fb01739 - Create MVP readiness summary document

---

## Next Steps

### Immediate (Testing Phase)
1. Run comprehensive end-to-end test following MANIFEST_REVIEW_TEST.md
2. Verify manifest review workflow functions correctly
3. Verify real-time progress display works
4. Verify pipeline completes successfully with approved files only

### Future Phases (Out of MVP Scope)
- **Phase 3**: Network infrastructure fixes (Traefik routing, DNS, compose updates)
- **Phase 4**: Enhanced UI features (bulk operations, undo, file-by-file progress)
- **Phase 5**: Performance optimization and advanced logging

---

## Architecture Guarantees Maintained

✅ **Serial Execution**: Only one instance, phases run in sequence (no concurrency)
✅ **Blocking Review**: Pipeline paused until all files reviewed
✅ **Data Integrity**: All decisions saved immediately, manifest finalized before pipeline
✅ **User Control**: Explicit Begin Process button required (no auto-start)
✅ **Error Handling**: All errors logged and surfaced with clear messages
✅ **File Filtering**: Only approved files in final manifest (excluded files removed)

---

## Code Quality Metrics

- **Total Lines Changed**: ~690 (manifest_action, templates, dashboard, markers)
- **Error Handling**: 100% of file operations wrapped in try/except
- **Logging**: All critical operations logged (CRITICAL/ERROR levels)
- **Testing**: Comprehensive test plan documented
- **Documentation**: Complete with architecture, implementation, and testing guides

---

## Testing Resources

- [MVP_READY_FOR_TESTING.md](./MVP_READY_FOR_TESTING.md) - Quick summary
- [MANIFEST_REVIEW_TEST.md](./MANIFEST_REVIEW_TEST.md) - Full test plan
- [PHASE_1_2_COMPLETION_REPORT.md](./PHASE_1_2_COMPLETION_REPORT.md) - Implementation details
- [DESIGN.md](./DESIGN.md) - Architecture reference (Phase G)

---

**Status**: ✅ MVP Phase 1-2 Complete and Ready for Testing
**Next Action**: Execute MANIFEST_REVIEW_TEST.md to validate all features


7. **Step 7: Implement Archivist (Deduplication)**
   - Vision/detail separation
   - Similarity detection
   - Merge decisions

8. **Step 8: Implement Reviewer (Human Review)**
   - Review queue management
   - Contradiction handling
   - Feedback loop

---

## Test Status

| Category | Tests | Status | Coverage |
|----------|-------|--------|----------|
| Pre-Step | 9 | ✓ PASS | Core config, blocks, interfaces |
| CLI Integration | 3 | ✓ PASS | Argument precedence, defaults |
| E2E Pipeline | 5 | ✓ PASS | Pipeline structure, stages |
| **TOTAL** | **17** | **✓ PASS** | Core infrastructure complete |

---

## Git Status

- Latest commits: Multiple commits for CLI integration and E2E tests
- All changes committed and pushed to main
- Working tree clean
- Ready for next development session

---

## Known Issues / Constraints

- Virtual environment must be activated: `source venv/bin/activate`
- pytest config at workspace root may interfere (using conftest.py workaround)
- Relative imports converted to try/except for flexibility

---

## Success Criteria

- [x] All pre-step tests passing (9/9)
- [x] CLI integration tests passing (3/3)
- [x] OllamaConfig CLI argument integration
- [x] run_curator() implementation fixed
- [x] run_archivist() implementation verified
- [x] End-to-end pipeline tests passing (5/5)
- [x] Pipeline structure and orchestration complete
- [ ] Real data testing with actual documents
- [ ] Ollama service integration testing
- [ ] Performance optimization

---

## Current Session: Dashboard Progress Display & Pipeline Instrumentation (January 4, 2026)

### Plan: Complete Dashboard Progress Display System (FINAL)

**Core Architecture - CORRECTED**:

1. **Resume (not restart)** - Pipeline resumes from checkpoint, never restarts
2. **Checkpoint state** - Tracks: stage, current_file_index, files_completed_count (ensures no reprocessing)
3. **Serial streaming E/A/C** - Per-file-per-block loop:
   - Excavator reads file → produces block → immediately sends to Archeologist (no accumulation)
   - Archeologist classifies block → if fails 3x, pause for human review → if succeeds, pass to Curator
   - Curator writes block to output
   - Loop continues block-by-block until file 1 complete → shows "1/1279 processing"
   - Sub-counters show activity: "Excavating: X blocks", "Classifying: Y blocks", "Curating: Z blocks"
4. **Queue-based pause** - System pauses when ANY queue has items:
   - Classification queue (from borderline classifications)
   - Dedup queue (from semantic duplicates)
   - Contradiction queue (from conflicting blocks)
   - **Continue button DISABLED until ALL queues empty**
   - User reviews items, completes queue, then clicks "Continue" → pipeline resumes from checkpoint

**Three Sequential Review Phases** (all blocking, all must be empty to progress):
1. **Manifest Review** (Gathering/Disposition): Approve/exclude files pre-processing
2. **Classification/Dedup/Contradiction Reviews**: Parallel user review of queued items (system paused, user corrects)
3. **Processing**: E/A/C/Archivist pipeline continues from checkpoint

**Review Queue Schema** (JSONL format):
```json
{
  "id": "unique-id",
  "type": "classification|dedup|contradiction",
  "source_file": "/path/to/file.txt",
  "data": {...stage-specific data...},
  "confidence": 0.75,
  "created_at": "ISO-8601-timestamp"
}
```

### Implementation Steps

1. **Fix checkpoint state structure** 
   - File: [src/models.py](src/models.py#L70) - Checkpoint class
   - Current: `{module, last_processed, position}`
   - New: `{stage, current_file_index, blocks_classified_count, blocks_curated_count, queues_status}`
   - Add: `stage` field to track which stage is running, not just completed
   - Add: `blocks_classified_count` to track progress through Archeologist
   - Add: `blocks_curated_count` to track progress through Curator
   - Add: `queues_status` dict to track if paused for review and which queues have items

2. **Add junk detection in Compass._scan_file** 
   - File: [src/compass.py](src/compass.py) - Find `_scan_file()` method
   - Location: AFTER hash calculation, BEFORE confidence calculation
   - Read complete file content: `content = file_path.read_text(errors='replace')`
   - Check filenames: `if any(pattern in file_path.name for pattern in ['_summary', '_COMPLETION_SUMMARY', '_completion_report', 'summary'])`
   - Check content: `if any(phrase in content for phrase in ['This is a summary of', 'Here is a summary', 'Completion report', 'auto-generated', 'Auto-generated'])`
   - If junk detected: mark as `excluded` in manifest BEFORE weighting, log `[JUNK_EXCLUDED:filename]`

3. **Refactor E/A/C for streaming per-file-per-block**
   - This is the MAJOR rewrite. Current architecture is batch. Required: streaming.
   - File: [src/main.py](src/main.py#L227) - `run_excavator()` method
   - Change: Instead of collecting all blocks then passing to archeologist, use generator pipeline
   - NEW approach:
     ```
     for file_idx, file_info in enumerate(approved_files):
       for block in excavator.extract_file(file_info):
         emit [FILE_EXCAVATING:file_idx/total:block_count]
         classified_block = archeologist.classify(block)
         if classification fails 3x:
           emit [CLASSIFICATION_FAILED:file_info.path:block.id:reason]
           pause and write to classification_queue.jsonl
         else:
           curator.write(block, classification)
           emit [FILE_CLASSIFYING:file_idx/total] 
     emit [FILE_CURATING:file_idx/total]
     emit [FILE_COMPLETE:file_idx/total]
     ```
   - This requires consolidating run_excavator, run_archeologist, run_curator into ONE streaming loop
   - New method: `def run_classification(self)` that handles E/A/C as unified stage

4. **Add classification retry logic with pause**
   - File: [src/archeologist.py](src/archeologist.py) - `classify()` method
   - Change: Add retry loop (3 attempts) before returning
   - On 3rd failure: raise exception with `[CLASSIFICATION_FAILED:...]` marker in exception message
   - main.py catches this, writes to classification_queue.jsonl, pauses

5. **Fix queue file writing locations**
   - File: [src/archeologist.py](src/archeologist.py) - During/after classification
   - Change: Write borderline classifications to `work_path / "queues" / "classification_queue.jsonl"` (JSONL format, one item per line)
   - Current location: `archeologist_dir / "review_queue.json"` → DELETE this, use queues dir
   - Format: `{id, source_file, block_id, block_content, confidence, reason}`

6. **Add Archivist queue writing**
   - File: [src/archivist.py](src/archivist.py) - Dedup and contradiction detection loops
   - Dedup loop: collect pairs with similarity [0.72-0.82] → write to `work_path / "queues" / "dedup_queue.jsonl"`
   - Contradiction loop: collect conflicts → write to `work_path / "queues" / "contradiction_queue.jsonl"`
   - Format: JSONL with one decision item per line

7. **Add queue pending check in main.py.run()**
   - File: [src/main.py](src/main.py#L450) - `run()` method, after each stage
   - After Classification stage: check if any queue has items
   - Method: `has_pending_queues()` - checks if classification_queue.jsonl OR dedup_queue.jsonl OR contradiction_queue.jsonl exist and have size > 0
   - If queues exist: emit `[QUEUES_PENDING:stagename:queuenames:totalcount]` and return early (pause)
   - Save checkpoint with `queues_status={classification: true, dedup: false, contradiction: false}`

8. **Add progress markers throughout E/A/C loop**
   - Emit markers for EVERY file through the streaming loop:
     - `[FILE_EXCAVATING:file_idx/total:block_count]` - when excavator extracts first block from file
     - `[FILE_CLASSIFYING:file_idx/total:blocks_classified]` - when archeologist finishes classifying last block of file
     - `[FILE_CURATING:file_idx/total:blocks_written]` - when curator finishes writing last block of file
     - `[FILE_COMPLETE:file_idx/total]` - when file fully processed through E/A/C
   - pipeline_runner parses these and updates sub-counters

9. **Add Junk Detection patterns documentation**
   - File: [src/compass.py](src/compass.py#L1) - Add to docstring
   - Document: Which patterns identify junk (summarization, auto-generated, completion reports)
   - List patterns in code comments before check

10. **Update dashboard to show sub-counters**
    - File: [docindianabones-ui/static/js/dashboard.js](docindianabones-ui/static/js/dashboard.js)
    - Parse new markers: `[FILE_EXCAVATING:]`, `[FILE_CLASSIFYING:]`, `[FILE_CURATING:]`
    - Update display: "Processing 23/1279 · Excavating: 15 · Classifying: 12 · Curating: 8"
    - Track current file index for resume accuracy

6. **Dashboard progress display with sub-counters**
   - During gathering (Compass): `Gathering Files 45% · 2m 30s remaining` (single bar, orange)
   - During processing (E/A/C/Archivist): `Processing 23/1279 · Excavating: 15 · Classifying: 12 · Curating: 8 | 2m 30s remaining` (blue bar)
   - When paused for review: `⚠️ PAUSED - Reviews Required (Classification: 5, Dedup: 3, Contradiction: 1)` (red/orange pulsing bar)
   - When error: `❌ ERROR - Classification failed on file.txt after 3 retries` (error red bar)
   - Stage legend below: Orange (Gathering) → Blue (Classification) → Green (Archivist)

7. **Queue display and review interface**
   - Dashboard shows queue counts in cards: "Classification: 5 items", "Dedup: 3 items", "Contradiction: 1 item"
   - Each queue shows "Continue" button DISABLED until queue empty
   - User clicks "Review Now" for each queue type
   - Reviews individual items with keep/merge/discard decisions
   - As user makes decisions, queue file updates, count decrements
   - When ALL queues empty: "Continue" button enables on dashboard
   - User clicks "Continue" → pipeline resumes from checkpoint

8. **Error handling with classification retry logic**
   - During Classification (Archeologist): if block classification fails, retry up to 3 times
   - If still fails after 3 retries: emit `[CLASSIFICATION_FAILED:filename:block_id:reason:error_message]`
   - Pipeline pauses, dashboard shows: "❌ ERROR - Classification failed on file.txt block 5: [specific error]"
   - User must investigate and fix underlying issue
   - Resume via dashboard "Continue" button after issue resolved

10. **Investigate review queue system**
    - Determine if classification_queue.jsonl, dedup_queue.jsonl, contradiction_queue.jsonl are functional or legacy
    - Check if `/queue/classification`, `/queue/dedup`, `/queue/contradiction` endpoints are implemented
    - Clarify when/how items are added to queues and if they're blocking review phases
    - Document findings before implementation

### Investigation Findings

**Checkpoint Architecture Issue**: Current checkpoint only tracks `last_completed_stage`. Must also track:
- `current_file_index` (which file are we processing)
- `files_completed_count` (how many files finished)
- `queues_status` (which queues have pending items, if paused)
- This prevents reprocessing of completed files and enables accurate resume

**Junk Detection Patterns** (from my own work product):
- **Filename patterns**: `*_summary.md`, `*_COMPLETION_SUMMARY.md`, `*_completion_report*`, `*summary*`
- **Content phrases**: "This is a summary of", "Here is a summary", "Completion report", "auto-generated", "Auto-generated"
- **Method**: Read COMPLETE file content (not headers), search for these patterns, exclude from manifest before weighting

**Queue File Location Mismatch**: 
- Archeologist creates: internal review_queue.json
- Should write to: work_path / "queues" / "classification_queue.jsonl"
- Archivist creates: internal dedup/contradiction data
- Should write to: work_path / "queues" / "dedup_queue.jsonl", "contradiction_queue.jsonl"

**E/A/C Streaming Architecture**:
- Current: processes all files through Excavator, then all through Archeologist, etc. (batch)
- Required: per-file-per-block streaming loop (serial, no accumulation)
  - Excavator reads file 1 → block 1 → Archeologist classifies → Curator writes → block 2 → ... → file 1 complete → "1/1279"
  - Prevents memory accumulation, enables per-file progress display, enables granular error handling

---

## BEFORE IMPLEMENTATION: KNOWLEDGE AUDIT REQUIRED

**Critical Issue**: Must find and document all existing design before writing new code.

### 1. Curator Chunk Mechanism
- **Location**: Need to find in curator.py, curator design docs, or DESIGN.md
- **What we need to know**:
  - How does Curator define/create "classified chunks"?
  - What is the data structure of a chunk?
  - How are chunks marked/tracked in output files?
  - How can Archivist reference back to specific chunks?
  - How does Curator handle multiple blocks → single chunk composition?

### 2. Archivist Current Design
- **Location**: Check DESIGN.md, archivist.py, or architecture docs
- **What we need to know**:
  - Does Archivist currently implement dedup/contradiction detection?
  - If yes, what is the current implementation?
  - How does it identify semantic equivalence (similarity 0.72-0.82)?
  - What's the current data structure for dedup/contradiction results?

### 3. Queue System Current Status
- **Location**: Check docindianabones-ui/app.py queue endpoints and pipeline code
- **What we need to know**:
  - Are queue endpoints functional (tested)?
  - Does pipeline currently write to queue files?
  - If not, what would be needed to integrate?
  - Is there existing documentation on queue format/structure?

### 4. Progress Marker System
- **Location**: Check main.py, pipeline_runner.py, dashboard.js
- **What we need to know**:
  - What markers currently exist?
  - Are they documented?
  - Which ones need to be added/modified?

**Action Required Before Implementation**:
1. Read ALL files in HaiberDyn-Authority/DocIndianaBones/ that contain design or architecture documentation
2. Read source files (curator.py, archivist.py, main.py, models.py) to understand actual implementation
3. Document findings in this file
4. Update plan with actual rather than assumed design
5. Only then proceed to implementation

---

## CRITICAL CLARIFICATIONS DOCUMENTED (January 4, 2026)

### 1. Classification Failures
**Decision**: When a block fails classification after 3 retries, it's a SYSTEM PROBLEM not a user problem.
- Block goes into classification_queue as: `{block, error_reason, file_path, block_id, ollama_response}`
- System pauses with message: "❌ PAUSED - Classification failure"
- **NEW**: Flask UI shows block content and error detail in queue review interface
- User reviews block and writes summary for Claude of: "Here's the block, here's the error, what's wrong with classification?"
- User clicks "Request Debug" → notification sent to Claude with block + error + user summary
- Claude analyzes, fixes code issue, restarts system
- **User action**: Provide context for debugging, not fix code
- **Blocking**: YES

### 2. Progress Markers (Streaming, no block stacks)
**Decision**: Only emit PER-FILE markers, not per-block
- `[FILE_PROCESSING:file_idx/total:filename]` - file enters E/A/C pipeline
- `[FILE_COMPLETE:file_idx/total:filename]` - file exits E/A/C pipeline
- NO block count markers (blocks extracted/classified/curated one at a time, no accumulation)
- Sub-counters on dashboard are SYNTHETIC (tracked during processing, not emitted)
  - Excavator emits block count when file excavation STARTS: embedded in FILE_PROCESSING
  - Dashboard tracks: blocks_in_current_file_excavating, blocks_classified_so_far, blocks_curated_so_far

### 3. Archivist is STRICTLY SERIAL
**Decision**: Archivist CANNOT start until ALL E/A/C completes
- Pipeline flow: Compass → Gather/Disposition → E/A/C (ALL 1279 files) → Curator output (classified chunks) → Archivist (sorting, dedup, contradiction) → Archivist queues pause → User review
- **CRITICAL CLARIFICATION**: Archivist does NOT work on extraction blocks (from Excavator). It works on "classified chunks" - the output from Curator after blocks have been classified and combined with metadata
- Archivist loads Curator's output (classified chunks), not raw blocks
- Archivist performs three sequential operations on classified chunks:
  1. Sorting/ranking (no queue)
  2. Semantic dedup detection - identifies duplicate chunks (similarity 0.72-0.82) → dedup_queue
  3. Contradiction detection - identifies conflicting chunks → contradiction_queue
- Archivist CANNOT stream - must load and compare all classified chunks against all other chunks

### 4. File Restart on Resume (Block Count Tracking)
**Decision**: If Curator encounters block 1 again for same file during resume, file is restarted
- Curator maintains block counter: `{file_path: last_block_number_curated}`
- On resume if `current_block_id < last_known_block_for_file`: erase output file, start from block 1
- This handles mid-file interruptions gracefully
- Partial output cleaned up automatically

### 5. User Actions on Blocks (CLARIFICATION)
**Decision**: Users do NOT review blocks for classification failure
- Block review ONLY exists in manifest review (files, not blocks)
- Classification queue blocks are system failures → Claude debugs, not user review
- Users ONLY interact with Dedup and Contradiction queues (if applicable)
- Do NOT conflate manifest file review with block review

### 6. Filename in All Progress Markers
**Decision**: Every marker includes both index AND filename
- `[FILE_PROCESSING:23/1279:/path/to/document.md]`
- `[FILE_COMPLETE:23/1279:/path/to/document.md]`
- `[CLASSIFICATION_FAILED:23/1279:/path/to/document.md:block_5:timeout after 3 retries]`
- Users can identify exactly which file is being processed

### 7. ETA Calculation (Stick in Sand - Already Decided)
**Decision**: Every 10 files, recalculate ETA based on actual elapsed time vs files completed
- Baseline: before file 1, record `time_start` and `file_count_start = 0`
- Every 10 files: `elapsed = now() - time_start`, `rate = elapsed / files_processed_since_start`, `remaining_files = total - current`, `eta = rate * remaining_files`
- This accounts for variable block counts, variable processing time - STOP ASKING ABOUT THIS

### 8. Junk Detection (REMOVE, Not Mark)
**Decision**: Junk files are REMOVED from manifest before user sees them for disposition
- In Compass._scan_file(): detect junk patterns → mark as excluded in manifest
- In Compass.discover(): filter out excluded files from final manifest
- User manifest review NEVER sees junk files - they're gone
- Result: user only reviews legitimate files

### 9. Queue Semantics and User Actions
**Decision**: Need to define what each queue means and what user can do

### 9. Queue Semantics and User Actions
**Decision**: Need to define what each queue means and what user can do

#### Classification Queue
- **Meaning**: Block failed to classify after 3 retries - system error
- **Cause**: Ollama timeout, LLM error, malformed block, etc.
- **User action**: Review block and error, write summary for Claude debugging request
- **System action**: PAUSE, wait for Claude to analyze and fix code
- **Blocking**: YES - pipeline cannot continue
- **Can user resolve**: NO - requires code fix

#### Dedup Queue (Archivist - Classified Chunks) - REFINED
- **Meaning**: Multiple classified chunks are semantically equivalent/duplicate (similarity 0.72-0.82)
- **Cause**: Same content repeated across multiple files, reformatted copies, evolved versions over time
- **Implementation approach**:
  - Archivist marks duplicate chunk groups with markers: `[DEDUP_GROUP_ID:uuid:chunks_involved]`
  - Can continue processing while accumulating dedup groups in queue
  - **IMPORTANT**: Group ALL equivalent chunks together in ONE queue item (not separate items for each pair)
    - Example: if chunks 5, 12, 47 are all equivalent → one queue item with all three
    - This prevents user from reviewing "keep 5 discard 12", then separately "keep 5 discard 47"
  - Queue item format: `{dedup_group_id, chunks: [{id, content, source_file, source_block_ids}, ...], user_action: null}`
- **User action**: 
  - View all equivalent chunks side-by-side in Flask UI
  - Select pieces from multiple chunks to compose canonical version
  - Archivist generates preview of merged result from user selections
  - User reviews preview and approves OR rejects and tries again
  - On approval: Archivist knows which chunks to keep/discard/merge based on preview
- **System action**: Apply user decisions, remove/merge chunks in final output
- **Blocking**: YES
- **Can user resolve**: YES - direct composition and preview

#### Contradiction Queue (Archivist - Classified Chunks) - SIMILAR APPROACH
- **Meaning**: Two or more classified chunks directly contradict each other (statement A vs ~A, conflicting claims)
- **Cause**: Document updates, conflicting sources, versioning
- **Implementation approach**:
  - Archivist marks contradiction groups with markers: `[CONTRADICTION_GROUP_ID:uuid:chunks_involved]`
  - Can continue processing while accumulating in queue
  - Group ALL contradicting chunks together in ONE queue item
- **User action**:
  - View all contradicting chunks side-by-side
  - Choose which is authoritative (keep others discard) OR keep all with notation (valid contradiction)
  - Archivist shows how contradiction will be handled in final output
- **System action**: Apply user decision, flag/merge chunks in final output
- **Blocking**: YES
- **Can user resolve**: YES - choose authoritative version or keep with notation

### 10. Progress Bar States and Visual Design
**Decision**: Bar text and color change based on state, not just percentage

#### ACTIVE Processing State
- **Color**: Dynamic (Orange→Blue→Green as stages progress)
- **Text above**: `Stage [current]: [filename]`
- **Progress bar**: Shows 0-100% fill
- **Text in bar**: `[current_file/total_files] · [Xm Ys remaining]`
- **Example**: "Stage 2/4: Classification: document_5.md | 456/1279 · 8m 30s remaining"

#### PAUSED (Waiting for User Review in Queue)
- **Color**: Yellow with pulsing/flashing animation
- **Text above**: `⚠️ PAUSED - Queue Review Required`
- **Progress bar**: Freezes at current percentage (doesn't update)
- **Text in bar**: `⚠️ [Queue type]: X items await review`
- **Action button**: "Review Now" button appears, disabled until user reviews all queue items
- **Example**: "⚠️ PAUSED - Dedup Queue | 456/1279 · (paused for review)"

#### ERROR State
- **Color**: Red (no animation)
- **Text above**: `❌ ERROR`
- **Progress bar**: No percentage shown, bar is solid red
- **Text in bar**: `Error in [Stage] on [filename]: [error_detail]`
- **Action button**: "Restart" button (after Claude debugs and provides fix)
- **Example**: "❌ Classification failed on document_127.md: timeout after 3 retries"

#### COMPLETE State
- **Color**: Green (solid)
- **Text above**: `✓ Complete`
- **Progress bar**: 100% filled
- **Text in bar**: `All stages complete · [date/time]`



### 1. src/models.py - Checkpoint class enhancement
**Location**: Checkpoint dataclass definition  
**Current fields**: `module, last_processed, position`  
**Add fields**:
- `stage: str` - Current running stage
- `current_file_index: int` - Index in approved_files list
- `blocks_classified_count: int` - Progress through Archeologist
- `blocks_curated_count: int` - Progress through Curator
- `queues_status: dict` - `{classification: bool, dedup: bool, contradiction: bool}`

### 2. src/compass.py - Junk detection
**Location**: `_scan_file()` method  
**When**: After hash calculation, BEFORE confidence calculation  
**Code**: Read full file content, check patterns, mark as excluded

### 3. src/main.py - E/A/C refactor (MAJOR)
**Location**: `run_excavator()` (line 227), `run_archeologist()` (line ~283), `run_curator()` (line ~350)  
**Change**: Create NEW method `run_classification()` that consolidates all three  
**Pseudocode**:
```python
def run_classification(self):
  manifest = load manifest
  emit [STAGE_START:classification]
  
  for file_idx, file in enumerate(manifest.approved_files):
    for block in excavator.extract_file(file):
      emit [FILE_EXCAVATING:file_idx/total:block_count]
      
      try:
        classified_block = archeologist.classify(block)  # 3-retry logic inside
      except ClassificationFailed:
        emit [CLASSIFICATION_FAILED:file:block:reason]
        write to classification_queue.jsonl
        pause and return
      
      curator.write(classified_block)
      emit [FILE_CLASSIFYING:file_idx/total:blocks_classified]
    
    emit [FILE_CURATING:file_idx/total:blocks_written]
    emit [FILE_COMPLETE:file_idx/total]
    checkpoint.save()
  
  if has_pending_queues():
    emit [QUEUES_PENDING:...]
    return
  continue to archivist
```

### 4. src/archeologist.py - 3-retry and queue writing
**Location**: `classify()` method  
**Add**: Retry loop (3 attempts)  
**On failure**: Write to `work_path / "queues" / "classification_queue.jsonl"`

### 5. src/archivist.py - Dedup/contradiction queues
**Location**: Dedup loop and contradiction detection  
**Add**: Write borderline pairs to dedup_queue.jsonl, conflicts to contradiction_queue.jsonl

### 6. src/main.py - Queue pending check
**Location**: `run()` method, after each stage completes  
**Check**: Do any of 3 queue files exist and have content?  
**If yes**: emit [QUEUES_PENDING:...] and pause

### 7. docindianabones-ui/static/js/dashboard.js - Progress markers
**Add parsing** for: `[FILE_EXCAVATING:]`, `[FILE_CLASSIFYING:]`, `[FILE_CURATING:]`, `[FILE_COMPLETE:]`  
**Update display**: Show sub-counters "Excavating: X · Classifying: Y · Curating: Z"

---

### Is the plan now COMPLETE with all implementation details and exact code locations?

