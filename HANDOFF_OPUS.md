<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# DocIndianaBones: Implementation Handoff Brief

**Date**: December 31, 2025  
**Purpose**: Complete context transfer for implementation planning and execution  
**Target**: Claude Opus 4.5 (fresh session)

---

## 🎯 START HERE

You are receiving a handoff for **DocIndianaBones**, a standalone Python project for document excavation and knowledge consolidation. Your task:

1. **Read all referenced files** in this brief
2. **Reassess** the three deduplication approach recommendations
3. **Plan the implementation** of the full 5-module pipeline
4. **Execute the implementation** after planning

The design phase is complete. Implementation is ready to begin.

---

## ⚠️ CRITICAL: Follow copilot-instructions.md

You should have received `/mnt/c/HaiberDyn-Local/github/.github/copilot-instructions.md` as part of your context. **Follow it.**

Key constraints that apply to this work:

- **WRITE_BASE_DIRECTORY** = `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/`
- All DocIndianaBones files go in: `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/`
- **NEVER write outside WRITE_BASE_DIRECTORY** without explicit approval
- Commit after each file change, push within 10 minutes
- Proprietary headers on ALL new files

If you see any conflict between these instructions and the copilot-instructions.md, or if anything is unclear: **ASK PERMISSION before making changes.** Do not assume or proceed without clarity.

---

## Project Overview

**DocIndianaBones** — "Professor of Archeological Interdocument Excavation (AID)"

A Python framework that transforms ~900 fragmented markdown documents into organized, vision/detail-separated knowledge archives through a 5-module pipeline.

**Input**: N markdown files (various locations, resolved via manifest)  
**Output**: Organized archive: `subsystem/category/{vision.md, detail.md}`

---

## File References (Read These)

### Core Design Documents

| File | Purpose | Read Priority |
|------|---------|---------------|
| `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/DESIGN.md` | Full pipeline specification, all 5 modules | 🔴 CRITICAL |
| `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/README.md` | Project overview, module descriptions | 🟡 RECOMMENDED |
| `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/subsystems.txt` | 23 subsystems for Archeologist classification | 🔴 CRITICAL |
| `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/categories.txt` | Categories for content type classification | 🔴 CRITICAL |

### Deduplication Recommendations (Reassess These)

| File | Approach | Key Features |
|------|----------|--------------|
| `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/GEMINI_DEDUPLICATION.md` | mxbai-embed-large + Hierarchical Agglomerative | 0.18 distance threshold, LLM merge only |
| `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/COPILOT_DEEPTHINK_DEDUPLICATION.md` | nomic-embed-text + FAISS + HDBSCAN | Confidence thresholds, review queue |
| `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/OPUS_DEDUPLICATION.md` | nomic-embed-text + Union-Find | LLM validation per pair, provenance |

### Prior Work (For Context)

| File | Purpose |
|------|---------|
| `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/semantic_dedup.py` | Existing Opus-approach implementation (787 lines, complete) |
| `/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/test_semantic_dedup.py` | Test suite for above |
| `/mnt/c/HaiberDyn-Local/github/Swamp_Cleanup/PHASE_2_CONSOLIDATION_EXECUTOR.py` | Prior GLUE attempt (7-category system) |
| `/mnt/c/HaiberDyn-Local/github/processing/PHASE_2_3_OPTIMIZED.py` | Prior fast dedup attempt (hash-based) |

---

## Pipeline Architecture

```
Compass (find files)
  ↓
Excavator (logical blocks)
  ↓
Archeologist (LLM classification)
  ↓
Curator (write with metadata + merging)
  ↓
Archivist Pass 1 (separate vision/detail by primary tag)
  ↓
Archivist Pass 1b (semantic deduplication) ← NEEDS DECISION
  ↓
Archivist Pass 2 (narrative reorder + cross-links)
  ↓
Output: subsystem/category/{vision.md, detail.md}
```

---

## The Five Modules

### 1. Compass (Document Locator & Smart Manifest Builder)
- **Input**: Root directory + keywords
- **Output**: Validated manifest JSON
- **Features**: 
  - Keyword-based file discovery (20+ terms)
  - Confidence scoring (frequency × intersection multiplier)
  - Hash deduplication for identical files
  - Human review UI for low-confidence files

### 2. Excavator (Logical Chunker)
- **Input**: Manifest from Compass
- **Output**: Stream of blocks to Archeologist
- **Block sizing**: 20KB target (~5000 words, ~3750 tokens)
- **Boundaries**: Headers, `---`, code fences, list transitions
- **Backoff**: 20KB → 10KB → 5KB on LLM timeout

### 3. Archeologist (Fragment Classifier)
- **Input**: Block from Excavator
- **Output**: Block + weighted tags
- **Method**: Ollama (Qwen 2.5 7B) with schema validation
- **Retries**: 3 max on validation failure
- **Output format**:
  ```json
  {
    "tags": [
      {"subsystem": "memory", "category": "architecture", "weight": 0.85},
      {"subsystem": "admin", "category": "operations", "weight": 0.10}
    ]
  }
  ```

### 4. Curator (Document Writer + Tag Merger)
- **Input**: (Block + weighted tags) from Archeologist
- **Output**: N documents (one per source file)
- **Features**:
  - Comment block with source provenance
  - Tag merging (same tags → combine weights)
  - Incremental writes (no memory accumulation)
  - Content integrity audit (byte count verification)

### 5. Archivist (Document Reorganizer)
- **Pass 1**: Separate content by primary tag → `subsystem/category/vision.md` + `detail.md`
- **Pass 1b**: Semantic deduplication within each file (NEEDS DECISION)
- **Pass 2**: LLM-assisted narrative reordering (foundational → advanced)
- **Cross-linking**: Secondary tags get reference links to primary location

---

## Critical Design Decisions (Locked)

| Decision | Value | Rationale |
|----------|-------|-----------|
| Block size target | 20KB | Qwen 2.5 7B has 128K context, 20KB = 4.4% usage |
| Block size backoff | 20→10→5KB | Matches 3-retry limit |
| Archeologist retries | 3 max | Hard fail after, escalate |
| Tag format | `subsystem/category` (lowercase) | Clean, parseable |
| Dedup scope | Within file only | Never cross vision.md/detail.md |
| LLM | Qwen 2.5 7B via Ollama | 7B max on laptop hardware |
| Embedding model | nomic-embed-text (8192 context) | Handles 20KB blocks |

---

## Deduplication Decision Needed

Three approaches were researched. You need to:

1. **Read all three recommendation files**
2. **Reassess** given the constraints:
   - Must run on laptop (7B 4-bit quantized max)
   - Must complete in hours, not days
   - Must be lossless (no information loss)
   - Deduplication is within-file only (~15-20 blocks per file)
3. **Choose one** (or synthesize best elements)
4. **Integrate into implementation**

### Quick Comparison

| Aspect | Gemini | Deepthink | Opus |
|--------|--------|-----------|------|
| Embedder | mxbai-embed-large | nomic-embed-text | nomic-embed-text |
| Clustering | Hierarchical Agglomerative | HDBSCAN | Union-Find |
| LLM validation | Merge only | Thresholds (0.82/0.70) | Per-candidate |
| Threshold | 0.18 distance (~0.85 cosine) | 0.82/0.70 cosine | 0.72 cosine |
| Transitive merge | Implicit | Implicit | Explicit (Union-Find) |
| Review queue | No | Yes (0.70-0.82 range) | No |
| Originals | Deleted | Kept | Rewritten |

### Existing Implementation

The `semantic_dedup.py` file (787 lines) implements the Opus approach:
- Block parsing from `# Header` + `> **TAGS**:` pattern
- nomic-embed-text via Ollama
- Pairwise cosine similarity matrix
- Union-Find for transitive closure
- LLM validation per candidate pair
- Parallel LLM support (multi-endpoint)
- Full test suite

This can be adopted as-is or modified based on your reassessment.

---

## Hardware Constraints

- **Platform**: Laptop (NOT Jetson)
- **Max model size**: 7B 4-bit quantized
- **LLM**: Qwen 2.5 7B via Ollama
- **Embedding**: nomic-embed-text via Ollama
- **Parallelization**: Multiple Ollama instances possible

---

## Source Files (~900 total)

Located across multiple directories in `/mnt/c/HaiberDyn-Local/github/`:
- `HaiberDyn-Authority/`
- `HaiberDyn_Docs/`
- `HaiberDyn_Docs_Reorganized/`
- `docs/`
- `planning/`
- `research/`
- `consolidation_output/`
- `phases/`
- Various other subdirectories

Compass will discover these via keyword search on project terms (Haiberdyn, Echo, Substrate, Memory, etc.).

---

## Prior Attempts (What Failed and Why)

### GLUE Attempt (December 2024)
- Created 10K+ git-tracked `.hkb` files from failed runs
- WSL bridge saturated when Qwen read large source files
- Fixed with throttling and file splitting
- **Lesson**: Stream blocks, don't accumulate

### Phase 2-3 Optimized (Fast Dedup)
- Hash-based exact dedup worked
- Fuzzy matching O(n²) explosion on large categories
- Simple word-overlap similarity insufficient
- **Lesson**: Need embeddings for semantic similarity

### 7-Category System
- Overly coarse categorization
- Pattern matching insufficient for nuanced classification
- **Lesson**: LLM classification with schema validation

---

## Implementation Order (Suggested)

1. **Compass** — File discovery and manifest generation
2. **Excavator** — Block extraction with logical boundaries
3. **Archeologist** — LLM classification with schema validation
4. **Curator** — Write output files with metadata
5. **Archivist Pass 1** — Vision/detail separation
6. **Archivist Pass 1b** — Semantic deduplication (pending decision)
7. **Archivist Pass 2** — Narrative reordering

Each module should be independently testable with its own test suite.

---

## Output Structure

```
output/
├── memory/
│   ├── architecture/
│   │   ├── vision.md    (strategic explanations)
│   │   └── detail.md    (technical implementation)
│   ├── operations/
│   │   ├── vision.md
│   │   └── detail.md
│   └── ...
├── admin/
│   ├── ...
└── [N subsystems total, dynamically created]
```

---

## Success Criteria

1. **No information loss** — Every byte of source content preserved
2. **Traceable provenance** — Every block tracks its source file and line
3. **Clean separation** — Vision vs detail clearly divided
4. **Semantic organization** — Related content grouped, duplicates merged
5. **Narrative flow** — Within each file, content reads coherently
6. **Hours not days** — Full pipeline completes in reasonable time

---

## Your Task

1. ✅ Read this handoff brief
2. ✅ Read [DESIGN.md](DESIGN.md) completely
3. ✅ Read all three deduplication recommendation files
4. ✅ Review `semantic_dedup.py` (existing implementation)
5. ⏳ **Reassess** deduplication approaches
6. ⏳ **Decide** on final approach (or synthesize)
7. ⏳ **Plan** the full implementation
8. ⏳ **Implement** all 5 modules with tests

---

## Questions to Consider

1. Is the existing `semantic_dedup.py` sufficient, or does it need modification?
2. Should we adopt the review queue from Deepthink for edge cases?
3. Is mxbai-embed-large worth trying vs nomic-embed-text?
4. Should Archivist Pass 1b run inline or as a post-processing step?
5. How should subsystem/category enum be defined (hardcoded vs discovered)?
6. What's the checkpointing strategy for crash recovery?

---

**Ready when you are. Begin by reading DESIGN.md.**

