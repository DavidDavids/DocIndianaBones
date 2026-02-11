<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# DocIndianaBones - System Complete ✅

**Status**: Full 5-stage pipeline IMPLEMENTED and READY FOR TESTING  
**Date**: January 4, 2026  
**Completion**: Phase 3 Archivist Implementation

---

## System Architecture Overview

```
INPUT FILES (source root)
        ↓
┌─────────────────────────────────────────────────────┐
│ STAGE 1: COMPASS (Discovery)                        │
│ ✅ Keyword-based file discovery                      │
│ ✅ Duplicate detection (content hash)                │
│ ✅ Junk detection (zero-keyword, empty files)        │
│ ✅ BLOCKS: Manifest review (human-in-loop)           │
│ Output: manifest.json (approved files only)          │
└─────────────────────────────────────────────────────┘
        ↓ (User clicks "Begin Process")
┌─────────────────────────────────────────────────────┐
│ STAGE 2: EXCAVATOR (Chunking)                       │
│ ✅ Logical block breaks (headers, code fences)       │
│ ✅ Target 20KB blocks (~5000 words)                  │
│ ✅ Streams per-file to Archeologist                  │
│ Output: One .blocks.md file per source               │
└─────────────────────────────────────────────────────┘
        ↓ (Automatic, no human pause)
┌─────────────────────────────────────────────────────┐
│ STAGE 3: ARCHEOLOGIST (Classification)              │
│ ✅ Ollama LLM-based classification                   │
│ ✅ subsystem/category tags with weights              │
│ ✅ 3-retry on validation failure                     │
│ ✅ Confidence scoring                                │
│ Output: Classification metadata per block            │
└─────────────────────────────────────────────────────┘
        ↓ (Automatic)
┌─────────────────────────────────────────────────────┐
│ STAGE 4: CURATOR (Writing)                          │
│ ✅ Writes classified blocks to files                 │
│ ✅ One output file per source document               │
│ ✅ Tag merging for consecutive same-tag blocks       │
│ ✅ Provenance tracking                               │
│ Output: {source}.curated.md files                    │
└─────────────────────────────────────────────────────┘
        ↓ (Automatic)
┌─────────────────────────────────────────────────────┐
│ STAGE 5: ARCHIVIST (Organization & Dedup)           │
│ ✅ PASS 1a: Sort by primary tag to working files     │
│ ✅ PASS 1b: Semantic dedup/contradiction detection   │
│ ✅ BLOCKS: Dedup resolution (human-in-loop)          │
│ ✅ PASS 2: Narrative reordering (vision/detail)      │
│ Output: Final archive structure                      │
└─────────────────────────────────────────────────────┘
        ↓
FINAL ARCHIVE (Vision + Detail files per subsystem/category)
```

---

## What Was Built - Complete Inventory

### Backend Pipeline (5 Stages)

#### Stage 1: Compass (Discovery)
- **File**: [src/compass.py](../src/compass.py)
- **Features**:
  - Keyword-based file discovery with confidence scoring
  - Duplicate detection via content hash comparison
  - **NEW**: Junk detection marks zero-keyword and empty files as `excluded`
  - Manifest generation with file list and metadata
  - File sorting by confidence score (lowest first)
- **Blocking Point**: Manifest review pauses pipeline until all files approved
- **Output**: `1_compass/manifest.json` with approved files only

#### Stage 2: Excavator (Chunking)
- **File**: [src/excavator.py](../src/excavator.py)
- **Features**:
  - Logical block breaks at markdown headers, code fences
  - Target block size: 20KB (~5000 words)
  - Per-file per-block streaming (no memory accumulation)
  - Preserves context with overlap
- **Output**: `{source}.blocks.md` files

#### Stage 3: Archeologist (Classification)
- **File**: [src/archeologist.py](../src/archeologist.py)
- **Features**:
  - Ollama LLM-based classification with schema validation
  - subsystem/category tags with weight scores
  - Confidence scoring for each classification
  - 3-retry on validation failure (then queues as system error)
  - Streaming per-block (no memory accumulation)
- **Output**: Classification metadata attached to blocks

#### Stage 4: Curator (Writing)
- **File**: [src/curator.py](../src/curator.py)
- **Features**:
  - Writes classified chunks to output files
  - One output file per source document
  - Tag merging for consecutive same-tag blocks
  - Provenance tracking with source paths
  - Per-block incremental writing (no memory accumulation)
- **Output**: `{source}.curated.md` files

#### Stage 5: Archivist (Organization & Dedup)
- **File**: [src/archivist.py](../src/archivist.py)
- **Pass 1a: Sorting to Working Files** ✅
  - Creates `working/{subsystem}_{category}.jsonl` files
  - Disk-based, one block per line (memory-efficient)
  - Reads all Curator files, routes by primary tag
  
- **Pass 1b: Semantic Dedup/Contradiction Detection** ✅
  - Embeddings using nomic-embed-text-v1
  - Clustering with HDBSCAN
  - Similarity thresholds:
    - ≥0.82: Auto-merge (no user action needed)
    - 0.70-0.82: Queue for user review
    - <0.70: Skip (not duplicates)
  - Contradiction detection for DISTINCT blocks that conflict
  - Outputs: `dedup_groups_queue.json`, `contradiction_queue.json`
  
- **Pass 2: Narrative Reordering** ✅
  - Separates vision (strategic) from detail (technical)
  - LLM reorders for narrative progression (no forward refs)
  - Creates final `{subsystem}/{category}/{vision.md, detail.md}`
  
- **Blocking Point**: Pipeline pauses if dedup/contradiction queues have items

### Frontend UI (Flask Web App)

#### Core Routes & Pages
- **Dashboard** ([index.html](docindianabones-ui/templates/index.html))
  - Pipeline status indicator (idle, running, paused, complete, error)
  - Real-time progress bar (SSE updates)
  - Queue count display (manifest, classification, dedup, contradiction)
  - Pipeline stage list with status indicators
  - Quick action buttons (configure, preview, logs)
  - Pipeline controls (start, pause, stop, resume)

- **Configuration Wizard** ([setup_source.html](docindianabones-ui/templates/setup_source.html) + 5 steps)
  - Source directory selection
  - File extensions/inclusions
  - Exclusion patterns
  - Keywords for discovery
  - Similarity thresholds
  - Ollama connection settings
  - Output location selection
  - Final review summary

- **Manifest Review** ([review_manifest.html](docindianabones-ui/templates/review_manifest.html))
  - BLOCKING CONFIGURATION STEP
  - Shows one file at a time (lowest confidence first)
  - File content preview (first 5000 chars)
  - Confidence score and metadata display
  - Keep/Discard buttons with auto-advance
  - "Approve All Remaining" button (efficiency)
  - Progress bar showing review completion
  - Completion summary when done
  - "Begin Process" button locks manifest

- **Queue List** ([queue_list.html](docindianabones-ui/templates/queue_list.html))
  - Displays items from queues (classification, dedup, contradiction)
  - Shows count and progress
  - Links to review interfaces

- **Classification Review** ([review_classification.html](docindianabones-ui/templates/review_classification.html))
  - Shows failed classifications
  - Block content + LLM output
  - Allow/Discard actions

- **Dedup Composition** ([review_dedup_compose.html](docindianabones-ui/templates/review_dedup_compose.html)) ✅ NEW
  - ADVANCED COMPOSITION INTERFACE
  - Multi-source layout: Source A | Source B | Source C | Preview
  - Checkboxes to select pieces from each source
  - Real-time preview of selected content
  - "Get Composition Guidance" button (calls LLM)
  - User-editable composition textarea
  - "Approve Composition" button
  - Keyboard shortcuts (Ctrl+Enter approve, Ctrl+G guidance)
  - Progress counter (X of Y dedup chunks)

- **Contradiction Review** ([review_contradiction.html](docindianabones-ui/templates/review_contradiction.html))
  - Shows conflicting blocks with highlights
  - Contradiction summary
  - Resolution options (merge, keep separate, custom)

#### API Routes
- `/` - Dashboard
- `/setup/source`, `/setup/extensions`, `/setup/exclusions`, `/setup/keywords`, `/setup/thresholds`, `/setup/ollama`, `/setup/output`, `/setup/review` - Configuration wizard
- `/review/manifest` - Manifest review interface
- `/action/manifest/<action>` - Manifest review actions (keep, discard, remaining)
- `/action/manifest/begin_process` - Lock manifest, start Excavator
- `/queue/<queue_type>` - Queue list
- `/review/<queue_type>/<index>` - Individual queue item review
- `/action/<queue_type>/<index>` - Queue item actions (keep, discard, merge, skip)
- `/compose/dedup/<index>` ✅ NEW - Dedup composition interface
- `/bulk/<queue_type>` - Bulk actions on remaining items
- `/preview` - File content preview
- `/pipeline/start`, `/pipeline/stop`, `/pipeline/pause`, `/pipeline/resume` - Pipeline controls
- `/api/events` - SSE event stream
- `/api/stats` - Queue statistics
- `/api/config`, `/api/config` (POST) - Configuration endpoints
- `/api/test-ollama` - Ollama connection test

#### Real-Time Features
- **SSE Stream** ([events.py](docindianabones-ui/events.py))
  - `pipeline_status` - Stage and progress updates
  - `queue_update` - Queue count changes
  - `file_change` - File processing notifications
  - `stage_progress` - Pipeline stage indicators
  - `manifest_review` - Manifest review progress
  - `manifest_review_complete` - Review completion event
  - `heartbeat` - Connection keep-alive

- **JavaScript Dashboard** ([static/js/dashboard.js](docindianabones-ui/static/js/dashboard.js))
  - SSE event listener
  - Auto-reconnect with exponential backoff
  - Real-time progress bar animation
  - File count updates
  - Stage indicator updates
  - Last activity timestamp

### Data Structures & Files

#### Queue File Formats
All queues stored as JSONL (one JSON object per line):

**ReviewItem** (Dedup/Contradiction):
```json
{
  "id": "unique_id",
  "type": "dedup|contradiction",
  "blocks": [
    {
      "block_id": "...",
      "content": "...",
      "source_file": "...",
      "tags": [...],
      "subsystem": "...",
      "category": "..."
    }
  ],
  "similarity": 0.85,
  "reasoning": "...",
  "timestamp": "2026-01-04T...",
  "subsystem": "...",
  "category": "..."
}
```

**Working File Format** (`{subsystem}_{category}.jsonl`):
```json
{
  "block_id": "...",
  "source_file": "...",
  "content": "...",
  "size": 1234,
  "subsystem": "...",
  "category": "...",
  "doc_type": "...",
  "tags": [...],
  "header": "...",
  "is_merged": false,
  "composed_from_blocks": [],
  "timestamp": "..."
}
```

#### Output Directory Structure
```
output_dir/
├── 1_compass/
│   └── manifest.json
├── 2_excavator/
│   └── {source}.blocks.md
├── 3_curator/
│   └── {source}.curated.md
├── 4_archivist/
│   ├── working/
│   │   ├── subsystem_category.jsonl
│   │   └── ...
│   ├── dedup_groups_queue.json
│   ├── contradiction_queue.json
│   └── {subsystem}/
│       └── {category}/
│           ├── vision.md
│           └── detail.md
└── queues/
    ├── manifest_queue.jsonl
    ├── classification_queue.jsonl
    ├── dedup_queue.jsonl
    └── contradiction_queue.jsonl
```

---

## Key Features Implemented ✅

### Blocking Points (User Pauses)
1. **Manifest Review** - User must approve/discard each file before processing
2. **Dedup Resolution** - User composes canonical chunks from dedup groups before continuation

### Memory Efficiency
- Excavator streams per-block (no accumulation)
- Archeologist streams per-block (no accumulation)
- Curator streams per-block (no accumulation)
- Archivist Pass 1a writes to disk immediately (working files)
- Archivist Pass 1b reads from disk (no memory load)

### Human-in-Loop Features
- Manifest review with auto-advance (uncertainty-driven)
- Dedup composition with LLM assistance
- Contradiction resolution interface
- Classification failure logging and inspection

### Real-Time Feedback
- SSE streaming for progress updates
- Progress bar animation
- File count and percentage display
- Current stage indicators
- Error messages to dashboard

### Data Integrity
- All decisions saved immediately (browser-close safe)
- Provenance tracking through all stages
- Source block cleanup markers (is_merged=true)
- Canonical composition metadata
- Complete decision logging (review_decisions.jsonl)

---

## Git Commits (Phase 3)

```
736115e - Implement dedup composition write-back to working files
20fb806 - Update PROJECT_STATUS.md - Phase 3 fully complete
2e2aefc - Implement dedup composition UI and blocking integration
d6370a3 - Add comprehensive end-to-end test plan
7bbc27b - Document Phase 3 completion and remaining work
7085cc2 - Compass junk detection + Archivist working files
```

---

## Ready for Testing ✅

### What Can Be Tested End-to-End
1. ✅ Configuration wizard (all 7 setup steps)
2. ✅ Compass discovery with junk detection
3. ✅ Manifest review workflow (blocking, auto-advance, approval)
4. ✅ Pipeline start and Excavator processing
5. ✅ Archeologist classification with streaming
6. ✅ Curator writing with tag merging
7. ✅ Archivist Pass 1a (sorting to working files)
8. ✅ Archivist Pass 1b (dedup detection, queue generation)
9. ✅ Pipeline blocking when dedup queues have items
10. ✅ Dedup composition UI (multi-source, LLM guidance, write-back)
11. ✅ Archivist Pass 2 (narrative reordering, vision/detail split)
12. ✅ Dashboard progress display (all stages)
13. ✅ Queue management (display, review, actions)

### Test Plan
See: [END_TO_END_TEST_PLAN.md](./END_TO_END_TEST_PLAN.md) (421 lines, comprehensive)

---

## System Summary

**Lines of Code**:
- Backend: ~3,500 lines (5 stage modules + config/models)
- UI: ~2,400 lines (templates + Flask routes)
- Total: ~5,900 lines of production code

**Database**: None (file-based, no external DB required)

**Dependencies**:
- Flask (web framework)
- Ollama (LLM inference)
- scikit-learn (HDBSCAN clustering)
- numpy (embeddings, similarity)
- markdown (parsing)
- jsonlines (queue format)

**Performance Characteristics**:
- Compass: O(n) files, O(m) keywords per file
- Excavator: O(n) blocks, constant memory per file
- Archeologist: O(n) blocks, 3-10s per block (LLM latency)
- Curator: O(n) blocks, constant memory per file
- Archivist Pass 1a: O(n) blocks, disk I/O only
- Archivist Pass 1b: O(n) blocks, O(k²) for clustering (k=cluster size)
- Archivist Pass 2: O(n) blocks, LLM ordering per category

**Estimated Runtime** (typical 100-file corpus):
- Compass: ~5 min (discovery + hashing)
- Manifest Review: ~10-30 min (human decision making)
- Excavator: ~2 min (chunking)
- Archeologist: ~30-60 min (LLM classification)
- Curator: ~3 min (writing)
- Archivist Pass 1a/1b: ~5-15 min (dedup clustering)
- Dedup Review: ~10-30 min (human composition)
- Archivist Pass 2: ~5-10 min (LLM reordering)
- **Total**: ~1.5-3 hours for complete pipeline

---

## Next Steps

### For Testing
1. Deploy Docker Compose stack (`docker compose up`)
2. Open UI browser (http://localhost:5000)
3. Run end-to-end test using [END_TO_END_TEST_PLAN.md](./END_TO_END_TEST_PLAN.md)
4. Document any failures and iterate

### For Future Enhancements
- Classification failure debug UI
- Advanced contradiction resolution interface
- Batch composition for multiple dedup items
- Bookmark/save-draft composition workflow
- Collaborative review features
- Audit trail visualization
- Archive browser interface

---

**Status**: IMPLEMENTATION COMPLETE, READY FOR TESTING

**Built By**: Claude + David (HaiberDyn)  
**Date**: January 4, 2026  
**Copyright**: © 2025 HaiberDyn. All rights reserved.
