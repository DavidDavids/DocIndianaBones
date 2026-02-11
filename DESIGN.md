<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 DocIndianaBones. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# DocIndianaBones AID Design v0.1

## Overview

DocIndianaBones transforms markdown documents from scattered locations into organized, vision/detail-separated knowledge archives through excavation, classification, and curation.

**Input**: N markdown files (various locations, resolved via manifest)  
**Output**: Vision + Detail documents organized by subsystem/category folder structure (~5MB per file target)

---

## The Pipeline: Four Modules

### 1. Compass (Document Locator & Smart Manifest Builder)

**Purpose**: Discover and enumerate source documents via keyword search, deduplication, confidence scoring, and human validation

**Implementation**:

#### Phase A: Setup & Keyword Configuration
- User selects root directory (directory picker UI)
- System provides default keyword set: "Haiberdyn", "Echo", "Substrate", "Memory", "Task", "Agent", "Tool", "Business", "Vision", "AI", "System", "Intelligent", "Persona", "Natural", "Assist", "Auxilium", "Eve", "Troy", "cost", etc. (20+ terms)
- User can add/remove keywords (but additions require restart of entire process)
- Confirm to proceed

#### Phase B: File Discovery (Deep Scan)
1. Recursively scan root directory (all subdirectories)
2. **Filter**: Process only files matching configured patterns (e.g., `.md`, `.txt`, `.json`, `.rs`, `.py`).
3. For each matching file:
   - Extract filename + all path components (split on `/`, `_`, `-`, `.`)
   - **Deep Content Scan**: MUST read entire file using chunked streaming. NO truncation allowed. (Accumulate keyword counts across chunks).
   - Count occurrences of each keyword (case-insensitive, whole-word matching)
   - Record keyword frequencies: `{Substrate: 5, Memory: 37, Architecture: 2}`
4. Deduplication (same filename, different paths):
   - Group files by basename (e.g., "vision.md")
   - Hash identical content → keep 1 instance (instance where the **Parent Directory** has the newest creation date).
   - **Discard others immediately**. The Manifest must only contain the unique file candidates.
   - Different content on same name → keep all
5. **Junk Filtering (Consolidation Artifacts)**:
   - **Exclude** "High Confidence Junk" from previous processing runs:
     - Consolidation outputs (`consolidation_*.md`, `*_shard_*.md`).
     - Legacy concatenated files that duplicate source content.
   - *Rationale*: These files contain "everything" (creating high scores) but are just copies of the true source files. Remove them to prevent double-processing.

#### Phase C: Confidence Scoring
For each deduplicated file:
```
1. **Base Density Score**: Measures depth of coverage.
   - Formula: `Total Keyword Mentions / 10`
   - Example: 50 mentions = 5.0 base score.
   - Example: 5 mentions = 0.5 base score.

2. **Diversity Multiplier**: Measures breadth/intersection strength.
   - 1 term matched  = ×1.0 (No bonus)
   - 2 terms matched = ×1.3 (30% boost)
   - 3 terms matched = ×1.6 (60% boost)
   - 4+ terms matched = ×2.0 (Double strength)

3. **Final Confidence**: `min(Base Score * Multiplier, 1.0)`
   - Result Examples:
     - **High Density (Single Topic)**: 50x "Memory" * 1.0 = 5.0 → **1.0 (Auto-Approve)**.
     - **Mid Density (Multi Topic)**: 5x "Substrate" (0.5) * 1.3 (2 terms) = 0.65 → **0.65 (Auto-Approve)**.
     - **Low Density (Weak)**: 2x "AI" (0.2) * 1.0 = 0.2 → **0.2 (Pending Review)**.

Auto-approved: None (All files subject to review flow, sorted by risk)
```

#### Phase D: Human Review (Risk-Sorted Triage & Filtering)
User-driven review loop for **ALL** candidate files, sorted by Confidence (Ascending):

1.  **Sort Order**: Show **Lowest Confidence** (Most Uncertain) files first.
2.  **Review Actions**:
    *   **Keep**: Mark as approved.
    *   **Discard**: Mark as excluded.
    *   **Filter**: **(Dynamic Exclusion)** Create a rule via `/api/filters/add`.
        - **Preview**: User can see impact (count of files to be removed) before applying.
        - **Session**: Adds to `manifest.review_filters`.
        - **Persistent**: Option to add to `config.exclude_directories`.
3.  **Approve Remaining**:
    *   **Action**: User clicks when satisfyingly bored/confident.
    *   **Effect**: 
        *   Pauses Review.
        *   **CRITICAL**: Files **REMAIN PENDING** in the background (allowing true recovery/mind-changing).
        *   UI acts *as if* they are approved, enabling the **"Finalize"** Button.
    *   **Undo/Resume**: User can still hit "Resume Review" to disposition pending files manually.

4.  **Finalization (The Commit)**:
    *   User clicks **"Finalize Manifest"**.
    *   **Logic**:
        *   Remove all **Filtered** files.
        *   Remove all **Discarded** files.
        *   Mark all **Pending** files as **Approved**.
    *   **Result**: Valid, locked manifest containing ONLY the files to process.

#### Phase E: Output Manifest (Locked State)
1.  **Lockout**: Compass is locked. To change manifest, user must run with `--start-over` (UI Checkbox: **"Force Clean"**).
2.  **Structure**:
    ```json
    {
      "timestamp": "2025-12-31T...",
      "processing_state": "LOCKED",
      "files": [ 
          { "path": "...", "status": "approved" },
          ... 
      ] 
    }
    ```
For each flagged file:
  Display:
    - File path
    - Confidence score
    - Keyword frequencies
    - File preview (full content, scrollable)
  
  User chooses:
    [K]eep      → Add to final manifest
    [D]iscard   → Exclude from manifest
    [R]emaining → Keep all remaining low-confidence files
    [C]ancel    → Abort, restart process
```

#### Phase E: Output Manifest
Generate manifest JSON with structure:
```json
{
  "timestamp": "2025-12-31T...",
  "source_root": "/selected/root/directory",
  "total_files": 425,
  "keywords_used": ["Haiberdyn", "Echo", "Substrate", ...],
  "files": [
    {
      "path": "/absolute/path/to/file.md",
      "keyword_frequencies": {
        "Substrate": 5,
        "Memory": 37,
        "Architecture": 2
      },
      "status": "approved"  // approved|excluded
    },
    ...
  ]
}
```

**Output**: Clean, validated manifest ready for Excavator

---

#### Phase 3: Excavator (Structural Block Extraction)

**Purpose**: Break documents into atomic **Structural Blocks** at definitive syntactical boundaries.

**Logic (Decoupled Batch Processing)**:
1.  **Input**: Reads locked `manifest.json`.
2.  **Process**: Iterates through ALL approved files.
    - Identifies strict structural boundaries: Headers (`#`, `##`), Horizontal Rules (`---`), Code Fences (```).
    - **Granularity**: A Structural Block is the smallest unit of document structure (e.g., A Header and its immediate text content).
    - **Constraint**: A single block MUST NOT contain multiple Headers or Separators (unless nested in code/quote).
3.  **Persistence**:
    - Writes ALL extracted blocks to `2_excavator/all_blocks.json`.
    - **No Streaming**: This phase runs to completion before the next starts.
4.  **Rationale**:
    - Decouples fast I/O (parsing) from slow I/O (LLM Classification).
    - Prevents partial failure states (either we have blocks or we don't).

**Output**: `2_excavator/all_blocks.json` (The "Pile of Shreds").

---

#### Phase 4: Archeologist (Classification)

**Purpose**: Transform raw text shreds into Classified Blocks using the LLM.

**Logic (Sequential Batch Processing)**:
1.  **Ingest**: Loads `2_excavator/all_blocks.json`.
2.  **Classify**: Iterates through blocks, sending each to LLM (`Subsystem` + `Category`).
3.  **Review Logic**:
    *   **Confidence < 0.5**: Write to `queues/classification_queue.jsonl`.
    *   **Fallback**: If no category fits, assign `other`.
    *   **Active Learning Loop (The "Other" Trap)**:
        *   **Monitor**: Count sequential/accumulated items classified as `other`.
        *   **Trigger**: If Count(`other`) >= 20 -> **PAUSE Pipeline**.
        *   **Interface**: Present batch of 20 "other" items to User.
        *   **User Disposition**:
            - *Create New Category*: (e.g., "new_feature_x").
            - *Reassign*: (Mistake, belongs in "admin").
        *   **System Action**: Update Taxonomy/Examples based on decision. Eliminate "Other" bloat.
    *   **Confidence >= 0.5**: Write to `3_archeologist/classified_blocks.json`.

    > [!IMPORTANT]
    > **Implementation Note**: `src/archeologist.py` currently hardcodes "uncategorized". This MUST be updated to "other" to match the subsystems file. The 20-item batch monitor and Pause logic must be implemented in the main classification loop.

    4.  **Concept Formation**:
    - (Performed logic is currently "per Structural Block", but design goal is "Structural Block").

**Output**:
- `3_archeologist/classified_blocks.json` (Ready for Curator).
- `queues/classification_queue.jsonl` (Needs Human Review).

---

### Phase 5: Curator (Document Writer + Tag Merger)

**Purpose**: Receive classified blocks and intelligently write them to output files, managing block boundaries and metadata

**Logic**:

**File Initialization** (first block from a source):
- Create output file for source document
- Add comment block with:
  - Proprietary header
  - SOURCE: absolute path to original file
  - NOTE: Original source file may no longer exist
- If source doc has no headers anywhere, add tag block at top

**Subsequent Blocks** (Structural Block Rolling Up):
1.  **Ingest Chunk**: Receive classified structural chunk from Archeologist.
2.  **Structure Check**:
    - **Rollup Condition** (Must meet ALL):
        1.  **Same Source**: Chunk is from the same original file as the *immediately preceding* block.
        2.  **Same Topic**: Primary Subsystem + Category matches the preceding block.
        3.  **No Structural Break**: Chunk content does **NOT** start with a Markdown header (`#`, `##`, etc.) or Horizontal Rule (`---`).
    - **Else**: Start New Structural Block.
3.  **Update Logic (If Continuing Structure)**:
    - **Step 3a: Header Idempotency (Prevent Double Rollup)**:
        - Read existing Header.
        - **Check**: Does `> **LAST_CHUNK**: ...` match current chunk?
        - **If Match**: Header already updated. **Skip Phase**.
        - **If Mismatch**: 
            - Merge Tags.
            - Update `**LAST_CHUNK**` to current chunk hash.
            - Write Header (Seek 0). **Flush**.
    - **Step 3b: Content Idempotency (Prevent Duplicate Text)**:
        - Read tail of file.
        - **Check**: Does content match current chunk?
        - **If Match**: Content already appended. **Skip Phase**.
        - **If Mismatch**: 
            - Append Content (Seek EOF). **Flush**.
    - **Step 3c: Checkpoint**: Update state file.
    - *Rationale*: Two independent, idempotent transactions. Safe against any crash ordering.
4.  **New Logic (If New Structure)**:
    - Write fresh block with `**LAST_CHUNK**` initialized.

**Output Format**:
```markdown
<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 DocIndianaBones. All rights reserved.

SOURCE: /absolute/path/to/original_file.md
NOTE: Original source file may no longer exist at this location.
-->

# Header From Original Doc (if exists)

> **TAGS**: memory/architecture (0.85), admin/operations (0.10)
> **LAST_CHUNK**: a1b2c3d4...

Content block...
```
4.  **New Logic (If New Structure)**:
    - Check for file existence (Overwrite protection).
    - Write a fresh block to disk (Header + Tags + Content).



**Key Rules**:
- **Safety First**: Write/Update to disk immediately after disposition.
- **Roll-Up**: Updates the *header tags* of the active block while appending content.
- **Idempotency**: Operation must be safe to retry if interrupted.
- **Preservation**: Original content is appended exactly (no editing).
- **Lowercase Tags**: All tag names lowercase with `/` separator.

**Checkpointing**: 
- Log last processed chunk ID.
- Since every step is persisted to disk, recovery is simply "Start at Next Chunk".

**Output**: N documents (one per source file) with:
- Comment block (source provenance)
- Original headers + content
- Weighted tag blocks per logical section

---

#### Phase 6: Archivist (Integration, Resolution & Coherence)

**Purpose**: The "Brain" that transforms scattered **Structural Chunks** into **Authoritative "Gold Standard" Vision Documents and Detailed Implementation Designs** through a strict pipeline of Segregation, Deduplication, Semantic Merging, and Narrative Smoothing.

**Definition**: A **Structural Chunk** is an extraction of an original document (Header + Content).

**The "Minting" Process**:
1.  **Segregate**: Route chunks to their target subsystem/category file.
2.  **Deduplicate**: Eliminate exact duplicate chunks within the target scope.
3.  **Semantic Alignment**: Group chunks discussing the exact same concept.
4.  **Refine (The Semantic Diff)**:
    *   **Complementary**: Merge unique details.
    *   **Contradictory**: Prompt User to resolve specific assertions (A vs B).
5.  **Smooth**: Polish values into a cohesive narrative.

#### Pass 1: Separation & Primary Tag Routing

**Logic**:
1. Read all Curator-output documents from `4_curator`.
2. Extract vision + detail content.
3. For each **Structural Chunk** with tags:
   - Identify **primary tag**.
   - Route vision content to `subsystem/category/vision.md`.
   - Route detail content to `subsystem/category/detail.md`.
4. Create folder structure.

#### Pass 2: Synthesis, Resolution & Smoothing (The "Vision" Layer)

**Logic (The Semantic Merge)**:
1.  **Ingest**: Read all chunks routed to a specific target file (e.g., `memory/architecture/vision.md`).
2.  **Deduplication (Exact vs Fuzzy)**:
    *   **Exact Match (Hash)**: Auto-dedupe (Safe).
    *   **Near Match (Fuzzy) - Recommendation Mode**:
        *   **Action**: Always requires Human Disposition.
        *   **Learning Goal**: System learns to *suggest* (pre-select) the best action, but **NEVER auto-executes**.
        *   **Constraint**: **Auto-Discard is PROHIBITED** for fuzzy matches.
        *   **UI Actions**: `Keep Left`, `Keep Right`, `Keep Both`, `Merge`, `Discard`.
    *   *Philosophy*: **Knowledge Preservation > Automation**. Better to keep noise than lose signal.
3.  **Semantic Grouping**:
    *   Cluster chunks by specific sub-topic (e.g., "Vector Storage").
4.  **Conflict Resolution (The Semantic Diff)**:
    *   **Requirement**: Side-by-Side Interface significantly more granular than binary Keep/Discard.
    *   **UI Actions**:
        - `Choose Side A` / `Choose Side B`.
        - `Edit/Merge` (Manual text editor to resolve specific phrasing).
        - `Discard Conflict` (Ignore).
    *   **Logic**: Present specific assertions (Claim X vs Claim Not-X) for disposition.
5.  **Narrative Reordering**:
    *   Arrange merged concepts into logical flow.
6.  **Smoothing (The Polish)**:
    *   Rewrite transitions.
    *   **Governance**: Do not change facts. Only smooth style.
5.  **Hierarchical Indexing**:
    *   Generate a `INDEX.md` at the root and per-subsystem.
    *   Link to primary locations of concepts.
6.  **Persistence (IO Reliability)**:
    *   **Enforce Internal Idempotency**:
        *   Use **Atomic Header Update** (with `**LAST_CHUNK**` token).
        *   Use **Tail Check** before appending content.
        *   *Goal*: Safe crash recovery without duplicate knowledge.

#### Output Structure

```
output/
├── INDEX.md (Master Hierarchy)
├── memory/
│   ├── INDEX.md (Subsystem Index)
│   ├── architecture/
│   │   ├── vision.md    (Consolidated Strategic Vision)
│   │   └── detail.md    (Technical Implementation)
│   └── ...
└── ...
```

**Result**: A "Human-Readable" Knowledge Base that serves as the definitive Source of Truth for Agents.

---

## Key Design Decisions

| Decision | Status | Notes |
|----------|--------|-------|
| Compass defaults to Full Scan option | ✅ Update | 50KB limit removed for extensive discovery |
| Excavator finds logical breaks | ✅ Locked | Blocks, not chunks (Header + Content) |
| Archeologist creates **Structural Blocks** | ✅ Locked | Aggregated meaningful units |
| **Taxonomy Strictness** | ✅ Locked | 7 Core Categories only (`subsystems.txt` + `categories.txt`) |
| **Preservation Protocol** | ✅ Locked | **No Auto-Discard** on Fuzzy Matches. Recommendation Only. |
| **Learning Strategy** | ✅ Locked | Active Learning on "Other" (>20 items) and Fuzzy Dedup |
| Curator rolls up tags | ✅ Locked | One tag set per Concept |
| Archivist resolves Temporal Conflicts | ✅ New | Critical for evolving systems |
| **Smoothing Governance**: No Fact Changes | ✅ Locked | strict constraint |
| **IO Reliability**: Internal Idempotency | ✅ New | Data is its own Checkpoint (Header Token + Tail Check) |

---

## Data Flow Diagram

```
Compass (Deep Discovery)
  ↓
Excavator (Logical Boundary Detection)
  ↓
Archeologist (Classification + Concept Roll-up)
  ↓             (Learning Loop: If 'Other' count > 20 → PAUSE)
  ↓
Curator (Write Structural Blocks)
  ↓
Archivist Pipeline (6-Stage Minting)
  ├── 1. Segregate (Route to Target)
  ├── 2. Deduplicate (Exact=Auto, Fuzzy=Recommendation)
  ├── 3. Semantic Alignment (Grouping)
  ├── 4. Conflict Resolution (Semantic Diff: A vs B vs Edit)
  ├── 5. Narrative Reordering
  └── 6. Smoothing (Polish)
  ↓
Output: Authoritative Docs (Vision + Detail)
```

---

**Version**: 0.2-vision
**Status**: Vision Fully Documented - Ready for Implementation
**Next**: Audit code against this v0.2 spec

---

## Phase G: Manifest Review Architecture (Critical Configuration Step)

*Defined: January 3, 2026 - BLOCKING STEP in pipeline*

### What Manifest Review IS

- A **BLOCKING CONFIGURATION STEP** (not a background process)
- Part of the setup/configuration phase (like setting up Ollama endpoints)
- Atomic operation: Cannot proceed with pipeline until manifest is 100% approved
- Serial process: No parallelization, no concurrency needed

### What Manifest Review IS NOT

- A background task that runs while other stages execute
- A process that can handle partial manifest states
- Something that needs file locking or concurrent access protection (architecture prevents concurrency)
- Something user can skip or defer

### User Experience Flow (LOCKED Design)

**User starts pipeline:**
1. Compass runs, discovers all files, marks ALL as `status: pending_review`
2. System emits pause signal: `"status": "paused_for_review"`
3. Pipeline STOPS at this point (run() loop breaks)
4. UI shows manifest review card: "X files require approval"

**User enters review interface:**
1. **Sorted View**: Files are presented sorted by **Confidence Score (Ascending)**.
2. **Review Loop**: User sees the "Lowest Confidence" (Riskiest) files first.
2. User sees: file preview (first 5000 chars), metadata, confidence score
3. User clicks **Keep** or **Discard**
4. System saves decision (mark as `approved` or `excluded`) and **auto-advances to next pending file** (no manual "Next" needed)
5. **Undo/Correction**: User can click **Back** to revisit previous decision (essential for fixing accidental clicks).
6. User continues reviewing files in confidence order

**User reaches completion/confidence:**
1. User clicks **"Approve Remaining"**.
2. **State Change**:
   - System marks current queue state as "Review Paused".
   - **"Finalize" Button Enabled**.
3. **User Options**:
   - Can still click **Back** or **Resume** to check files.
   - Can inspect the "Implicitly Approved" list.

**User finalizes:**
1. User clicks **"Finalize Manifest"**.
2. **Commit Logic**:
   - **Filtered Files**: Hard removed.
   - **Discarded Files**: Hard removed.
   - **Pending Files**: Converted to `approved`.
3. **Lockout**:
   - Manifest marked `locked`.
   - Compass disabled (requires `--start-over` to reset).
4. UI switches to Process Dashboard (Excavator starts).

### Architecture Enforcement (Design-Level, Not Code-Level)

**The blocking constraint is enforced at ARCHITECTURE level (not file lock level):**

```
Compass completes
    ↓
Manifest has pending_review > 0
    ↓
run() method breaks from loop (STOPS PIPELINE)
    ↓
System waits for user (no timeout, no auto-proceed, indefinite)
    ↓
User makes decisions (Keep/Discard) via manifest_action
    ↓
When pending_review == 0, manifest is finalized
    ↓
User clicks "Begin Process"
    ↓
Excavator starts (NEXT PHASE)
    ↓
Phases are SERIAL - never any concurrent access
```

**Why file locking is NOT needed:**
- Single user, single instance
- Phases run serially (Compass → Excavator → Archeologist → Curator → Archivist)
- Manifest review is PHASE 0 (must complete before any other phase)
- Architecture design prevents the concurrency scenario from ever occurring

### Implementation Pattern: Decoupled CLI Architecture

**Philosophy**: "One Process, One Output, One Checkpoint."
Instead of a monolithic `main.py` loop, the system uses **5 Discrete, Deterministic CLI Stages**.

**The Pattern**:
1.  **Agent/UI** triggers a specific Stage CLI (e.g., `python src/excavator.py`).
2.  **Stage CLI** reads specific input artifact (e.g., `manifest_locked.json`).
3.  **Stage CLI** processes data deterministically.
4.  **Stage CLI** writes specific output artifact (e.g., `all_blocks.jsonl`) and **EXITS**.
5.  **Agent/UI** verifies exit code and output file existence before triggering next stage.

**Benefits**:
- **Zero Brittle State**: No complex in-memory state machines.
- **Crash Recovery**: "Resume" simply means re-running the last failed stage CLI.
- **Modularity**: Stages can be developed and tested in isolation.

**The 5 Stages**:
1.  **Stage 1: Compass** (`src/compass.py`) -> Produces `manifest.json`.
2.  **Stage 2: Review** (UI) -> Produces `manifest_locked.json`.
3.  **Stage 3: Excavator** (`src/excavator.py`) -> Produces `all_blocks.jsonl`.
4.  **Stage 4: Archeologist** (`src/archeologist.py`) -> Produces `classified_blocks.jsonl`.
5.  **Stage 5: Archivist** (`src/archivist.py`) -> Produces Final Output.

### Key Points (LOCKED)

1. **Lowest confidence first** — User starts with hardest decisions (most uncertain files)
2. **Auto-advance on decision** — No manual "Next" button; immediate progress
3. **Undo/Correction** — Mandatory ability to fix accidental clicks.
4. **Approve Remaining** — Efficiency feature when user stops excluding files
5. **100% mandatory** — Cannot proceed with Excavator until manifest is 100% approved
6. **Lock after Begin** — Once user clicks "Begin Process", manifest is immutable
7. **Immediate Excavator start** — No delay, no queue, proceeds directly to next stage
8. **No file locking** — Architecture prevents concurrent access; serial design is sufficient

### Why This Matters

This is not just a UI flow. It's the CONTRACT with the system:
- **User commitment**: "I will make decisions on every file before moving forward"
- **System commitment**: "I will not proceed to Excavator until manifest is 100% approved"
- **No parallel work**: Phases are inherently sequential by design
- **No background processing**: Pipeline blocks on manifest review; nothing else happens

**If implementation deviates from this design, it breaks the entire system.**

---

## Phase F: Control Panel UI

*Added: December 31, 2025*

The Control Panel transforms the CLI-based pipeline into a complete web application supporting configuration, execution, live monitoring, and concurrent review workflow. Designed for open-source release where any user can configure their own parameters.

### Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    DocIndianaBones Control Panel                │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────────┐│
│  │  Setup   │→ │ Pipeline │→ │ Monitor  │→ │      Review      ││
│  │  Wizard  │  │  Control │  │   Live   │  │  (concurrent)    ││
│  └──────────┘  └──────────┘  └──────────┘  └──────────────────┘│
├─────────────────────────────────────────────────────────────────┤
│  config.yaml ←→ Flask ←→ SSE ←→ File Watchers                  │
│                   ↓                                              │
│            Pipeline Process (subprocess)                         │
└─────────────────────────────────────────────────────────────────┘
```

### F.1 Configuration System

#### config.yaml

Location: `$OUTPUT_DIR/config.yaml` (persisted, user-editable)

```yaml
# Refer to config.yaml in the project root for the authoritative configuration schema and values.
# The design document does not maintain a copy to prevent drift.
```

#### Config Loading Priority

1. `$OUTPUT_DIR/config.yaml` (user-configured)
2. `src/data/default_config.yaml` (shipped defaults)
3. Hardcoded fallbacks in Python (last resort)

On first run, if no config.yaml exists, redirect to Setup Wizard.

#### Presets

Include preset templates for common use cases:
- **HaiberDyn** (current keywords/exclusions) - DEFAULT
- **Generic Docs** (minimal keywords, standard exclusions)
- **Custom** (blank slate)

### F.2 UI Routes

| Route | Method | Purpose |
|-------|--------|---------|
| `/` | GET | Dashboard - status overview |
| `/setup` | GET | Setup wizard (first run) |
| `/setup/source` | GET/POST | Configure source directory |
| `/setup/output` | GET/POST | Configure output directory |
| `/setup/keywords` | GET/POST | Add/remove keywords |
| `/setup/exclusions` | GET/POST | Add/remove exclusion dirs |
| `/setup/extensions` | GET/POST | Add/remove file extensions |
| `/setup/thresholds` | GET/POST | Configure confidence thresholds |
| `/setup/ollama` | GET/POST | Configure Ollama connection |
| `/setup/review` | GET | Review all settings before start |
| `/preview` | GET | Dry-run preview (what will be scanned) |
| `/pipeline/start` | POST | Start pipeline (background) |
| `/pipeline/stop` | POST | Stop pipeline |
| `/pipeline/pause` | POST | Pause pipeline |
| `/pipeline/status` | GET | Current pipeline status (JSON) |
| `/queue/<type>` | GET | List queue items |
| `/review/<type>/<idx>` | GET | Review single item |
| `/action/<type>/<idx>` | POST | Submit review action |
| `/bulk/<type>` | POST | Bulk action |
| `/api/stats` | GET | Queue statistics (JSON) |
| `/api/config` | GET/PUT | Read/update config (JSON) |
| `/api/events` | GET | SSE stream for live updates |
| `/api/filters/add` | POST | Add session/persistent filter |
| `/api/filters/remove` | POST | Remove session filter |
| `/api/bulk-exclude/preview` | POST | Preview filter impact |
| `/api/bulk-exclude/apply` | POST | Apply filter to pending files |

### F.3 Dashboard

**Pipeline Status Display:**
- Status: `Idle | Running | Paused | Complete | Error`
- Current stage: `Compass | Excavator | Archeologist | Curator | Archivist`
- Progress bar with stage breakdown

**Live Stats (auto-updating via SSE):**
- Files discovered: X
- Blocks extracted: X
- Blocks classified: X
- Awaiting review: X (clickable → queues)
- Reviewed: X
- Output files: X

**Quick Actions:**
- `Start Pipeline` (if idle)
- `Pause/Resume` (if running)
- `Stop` (if running)
- `Configure` → `/setup`

**Queue Cards:**
- Classification: X items
- Deduplication: X items
- Contradictions: X items
- (Live-updating counts)

### F.4 Setup Wizard

**Step 1: Source** (`/setup/source`)
- Directory path input
- Validate directory exists
- Show file count preview

**Step 2: Extensions** (`/setup/extensions`)
- Checkboxes for common types: `.md`, `.txt`, `.json`, `.jsonl`
- Add custom extension input

**Step 3: Exclusions** (`/setup/exclusions`)
- Tag-style list of excluded directories
- Add/remove buttons
- "Load defaults" button

**Step 4: Keywords** (`/setup/keywords`)
- Tag-style list of keywords
- Add/remove buttons
- Presets dropdown: HaiberDyn, Generic, Custom
- "Test keywords" → shows sample matches

**Step 5: Thresholds** (`/setup/thresholds`)
- Sliders with values:
  - Auto-approve threshold (0.0-1.0)
  - Dedup review threshold (0.0-1.0)
  - Dedup auto-merge threshold (0.0-1.0)

**Step 6: Ollama** (`/setup/ollama`)
- Host URL input
- Model selection (from `ollama list` if reachable)
- "Test Connection" button
- Status indicator

**Step 7: Output** (`/setup/output`)
- Output directory input
- Validate writable
- Show disk space available

**Step 8: Review** (`/setup/review`)
- Summary of all settings
- "Save & Start" button
- "Save Only" button

### F.5 Preview (Dry Run)

Shows results without processing:
- Total files found: X
- By extension breakdown
- Sample file list (first 50)
- Directories scanned
- Directories excluded
- Estimated processing time

Actions:
- "Start Pipeline" button
- "Back to Config" button

### F.6 Live Updates (Server-Sent Events)

#### Event Types

```typescript
interface PipelineEvent {
  type: "stage_started" | "stage_complete" | "progress" | 
        "file_processed" | "queue_updated" | "error" | "complete";
  stage?: string;
  data: {
    files_processed?: number;
    files_total?: number;
    blocks_processed?: number;
    queue_counts?: {
      classification: number;
      dedup: number;
      contradiction: number;
    };
    message?: string;
    error?: string;
  };
  timestamp: string;
}
```

#### File Watchers

Use `watchdog` library to monitor:

| File Pattern | Event | UI Update |
|--------------|-------|-----------|
| `*_review_queue.json` | Modified | Refresh queue count |
| `review_decisions.jsonl` | Modified | Update reviewed count |
| `pipeline_checkpoint.json` | Modified | Update stage/progress |
| `docindianabones.log` | Modified | Stream to log panel |

### F.7 Review UI Enhancements

#### Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `K` | Keep/Keep Both |
| `D` | Discard |
| `S` | Skip |
| `M` | Merge (dedup only) |
| `←` | Previous item |
| `→` | Next item |

#### Live Features

- Auto-updating queue count badges
- Auto-advance to next item after action
- Sound notification option for new items

### F.8 File Structure

```
reviewer_ui/
├── app.py                    # Main Flask app
├── config_manager.py         # Config loading/saving
├── pipeline_runner.py        # Pipeline subprocess management
├── file_watchers.py          # Watchdog file monitoring
├── events.py                 # SSE event handling
├── templates/
├── static/
│   ├── css/style.css
│   └── js/
│       ├── dashboard.js      # Live updates
│       ├── setup.js          # Wizard logic
│       └── review.js         # Keyboard shortcuts
├── Dockerfile
└── requirements.txt
```

### F.9 Dependencies

```
flask>=3.0
gunicorn>=21.0
pyyaml>=6.0
watchdog>=3.0
```

### F.10 Implementation Checklist

- [ ] Create `config_manager.py` - YAML load/save/validate
- [ ] Create `src/data/default_config.yaml` with HaiberDyn defaults
- [ ] **Implement Strict Deduplication Logic (Preservation > Speed)**
- [ ] **Implement 'Other' Trap & Active Learning Loop for Archeologist**
- [ ] **Implement Semantic Diff Interface (Side-by-Side Edit)**
- [ ] **Implement Phase B: Junk Filtering (Anti-Patterns)**
- [ ] **Implement Phase C: Hybrid Scoring (Density + Diversity)**
- [ ] **Implement Archivist Phase B: Synthesis & Smoothing Logic**
- [ ] Create base template with navigation
- [ ] Build setup wizard pages (8 templates)
- [ ] Create `/preview` dry-run page
- [ ] Create `pipeline_runner.py` - subprocess management
- [ ] Create `file_watchers.py` - file monitoring
- [ ] Create `events.py` - SSE streaming
- [ ] Enhance dashboard with live updates
- [ ] Add keyboard shortcuts to review templates
- [ ] Extract CSS to static file
- [ ] Create client-side JS for live updates
- [ ] Update Dockerfile with new dependencies
- [ ] Test full workflow end-to-end
- [ ] Update README with UI documentation
