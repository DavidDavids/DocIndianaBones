<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/PHASE_2_OPTIMIZATION_STATUS.md
PROCESSED: 2026-01-17T04:30:17.989601
NOTE: Original source file may no longer exist at this location.
-->

# Phase 2 Optimization Status - December 30, 2025

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), security/philosophy (0.20)

> **TYPE**: ambiguous

# Phase 2 Optimization Status - December 30, 2025

## Problem Identified
WSL crashes during GLUE Phase 2 execution after ~6 subsystems. Root cause: **Qwen 2.5 7B LLM reads source file paths from document metadata and fetches them across Windows bridge**, causing saturation when files are large (13MB+ files detected).

## Architecture Insight
1. GLUE loads spans from shards (Linux-compatible)
2. Recomposer adds source_file metadata: `/mnt/c/.../Old_Sources/filename.md`
3. Qwen sees this path and autonomously reads the original file for better context
4. Large files (CONSOLIDATION_CATEGORIES_4_ARCHITECTURE.md = 13MB) cause bridge saturation
5. WSL crashes from sustained high I/O across Windows bridge

## Changes Implemented

### 1. Linux Workspace Migration
- **Created**: `/home/ddavids/glue_workspace/`
- **Copied**: Substrate (173 files, 60MB) to `/home/ddavids/glue_workspace/Substrate/`
- **Created**: `/home/ddavids/glue_workspace/HKB/` for output
- **Benefit**: Separates read-phase I/O from Windows bridge

### 2. Script Updates (`run_remaining_subsystems.sh`)
- **Changed**: `--substrate-root` from relative `Substrate` → absolute `/home/ddavids/glue_workspace/Substrate`
- **Changed**: `--hkb-root` from `$BASEDIR/HKB` → `/home/ddavids/glue_workspace/HKB`
- **Changed**: Logging from `>>` append to `tee` (immediate output)
- **Updated**: Per-subsystem throttle from 10s → **5 seconds**
- **Rationale**: Subsystem boundaries weren't the crash point; file size is

### 3. GLUE Main Processing (`glue_main.py`)
- **Added**: `import time` for throttling
- **Updated**: Per-document sleep from 50ms → **1000ms (1 second)**
  - Gives Qwen time to read source file across bridge and complete processing
  - Reduces peak I/O on bridge to single-file-per-second rate
- **Added**: File size checking before LLM processing
  - Check: `if os.path.getsize(source_file) > 5_000_000` (5MB threshold)
  - Action: Skip document, log to oversized_files list
  - Prevents bridge saturation from giant files
- **Added**: `oversized_log` tracking for post-processing
  - Captures: filename, size_mb for each skipped file
  - Logged to result dict as `oversized_files`
  - **Note**: This prevents GLUE from processing, but doesn't stop Qwen from trying to read

## Files Affected
1. `/home/ddavids/glue_workspace/` - NEW (Linux workspace)
2. `run_remaining_subsystems.sh` - MODIFIED (paths, throttles)
3. `glue_main.py` - MODIFIED (throttle, file size check, logging)
4. `.wslconfig` - CREATED (memory/CPU tuning)

## Known Limitations
**File Size Skip Logic**: Skipping in GLUE doesn't prevent Qwen from attempting to read the file autonomously. The file size check prevents GLUE processing but may not fully prevent bridge access if Qwen still tries to fetch.

## Large Files Identified
- CONSOLIDATION_CATEGORIES_4_ARCHITECTURE.md: 13MB (PRIMARY BLOCKER)
- semantic_searched/AGENT_OS_LANDSCAPE_2025_RESEARCH.md: 83KB
- MASTER_PLAN.md: 51KB
- Others: 20-50KB range

## Next Decision Point
**Option A**: Run with current changes (1s throttle + 5MB skip)
- Pros: Simple, avoids largest file
- Cons: Doesn't stop Qwen from attempting bridge reads on other files

**Option B**: Pre-load large files into document payload
- Pros: Qwen gets content without bridge fetches, respects its behavior
- Cons: More complex implementation

**Status**: Awaiting user decision before proceeding.

