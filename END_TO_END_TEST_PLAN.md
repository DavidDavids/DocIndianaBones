<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# DocIndianaBones End-to-End Test Plan

**Objective**: Verify full pipeline from Compass discovery through Archivist output

**Status**: Ready for execution

**Date Created**: January 4, 2026

---

## Test Environment Setup

### Prerequisites
- DIB service running with Docker Compose
- Work path configured: `$HOME/.dib_work` 
- Ollama service accessible at `http://localhost:11434`
- Keyword list loaded (from config or environment)
- Test document corpus available

### Starting Services
```bash
cd c:\HaiberDyn-Local\github\HaiberDyn-Authority\DocIndianaBones
export DIB_WORK_PATH=$HOME/.dib_work
docker-compose up -d
sleep 10  # Wait for services to start
```

### Verify Services
```bash
# Check all services running
docker-compose ps
# Should show: dib-ui (running), Traefik (running), Ollama (running)

# Test UI accessibility
curl -I http://dib.haiberdyn.local/
# Should return 200 OK
```

---

## Test Phases

### Phase 1: Compass Discovery & Manifest Review

**Objective**: Verify Compass finds relevant files and user can approve/reject them

**Test Steps**:
1. Navigate to `http://dib.haiberdyn.local/`
2. Click "Start Pipeline"
   - Should trigger Compass stage
   - Progress bar should animate
   - Log panel should show `[STAGE:compass]` marker
3. Wait for Compass to complete (typically < 1 min for small corpus)
   - Log should show "Discovery complete: N unique files"
   - Log should show junk count separate from duplicates
4. See manifest review interface appears
   - Files sorted by lowest confidence first (uncertain files first)
5. Click "Keep" on first file
   - Should auto-advance to next pending file
   - Counter should update ("X of Y approved")
6. Click "Discard" on a file
   - File should not appear in output later
7. Click "Approve Remaining" when tired of reviewing
   - All pending files marked approved
   - Completion summary shows: "X approved, Y excluded, ready to proceed"
8. Click "Begin Process"
   - Manifest locks
   - Progress bar appears on dashboard
   - Pipeline continues to Excavator

**Expected Results**:
- ✅ Manifest review workflow blocks until 100% complete
- ✅ Files sorted by confidence (low → high)
- ✅ Junk files excluded from manifest
- ✅ All decisions saved before proceeding
- ✅ Dashboard shows pipeline progress in real-time

---

### Phase 2: E/A/C (Excavator/Archeologist/Curator)

**Objective**: Verify extraction, classification, and document writing

**Test Steps**:
1. Monitor dashboard progress bar during E/A/C stages
   - Should animate from 0 → 100%
   - Should show current stage (Excavator, Archeologist, Curator)
   - Should show file count: "15/73 files processed"
2. Check logs for progress markers
   - Should show `[STAGE:excavator]`, `[STAGE:archeologist]`, `[STAGE:curator]`
   - Should show `[FILE:X/Y]` progress updates
3. Wait for all E/A/C stages to complete (typically 5-15 min depending on corpus size)
4. Verify curator output directory created
   ```bash
   ls -la $HOME/.dib_work/2_curator/
   # Should show N *.curated.md files (one per source document)
   ```
5. Spot-check a curator output file
   ```bash
   head -50 $HOME/.dib_work/2_curator/file1.curated.md
   # Should show:
   # - PROPRIETARY header
   # - SOURCE: path
   # - Original file headers + content
   # - TAGS: subsystem/category (weights)
   ```

**Expected Results**:
- ✅ Progress bar animates during processing
- ✅ Current stage displayed and updates
- ✅ File count updates ("X/Y files")
- ✅ Curator files written with proper metadata
- ✅ All content preserved exactly (byte count matches original)

---

### Phase 3: Archivist Pass 1a - Sorting to Working Files

**Objective**: Verify blocks sorted by primary tag into working files

**Test Steps**:
1. Monitor logs during Archivist stage start
   - Should show `[STAGE:archivist]`
2. Wait for Pass 1a to complete
3. Verify working files created
   ```bash
   ls -la $HOME/.dib_work/4_archivist/working/
   # Should show multiple *.jsonl files like:
   # memory_architecture.jsonl
   # admin_operations.jsonl
   # system_design.jsonl
   # etc.
   ```
4. Inspect a working file
   ```bash
   head -1 $HOME/.dib_work/4_archivist/working/memory_architecture.jsonl | python -m json.tool
   # Should show Block object with: block_id, source_file, content, tags, subsystem, category
   ```
5. Count blocks in one working file
   ```bash
   wc -l $HOME/.dib_work/4_archivist/working/memory_architecture.jsonl
   # Should show number of blocks sorted into this category
   ```

**Expected Results**:
- ✅ Working files created per subsystem/category
- ✅ Each line is valid JSON Block object
- ✅ Blocks correctly sorted by primary tag
- ✅ All metadata preserved (tags, weights, source)

---

### Phase 3b: Archivist Pass 1b - Dedup/Contradiction Detection

**Objective**: Verify dedup detection generates review queues

**Test Steps**:
1. Wait for Pass 1b to complete
2. Check for queue files
   ```bash
   ls -la $HOME/.dib_work/4_archivist/
   # Should show:
   # - dedup_groups_queue.json (if duplicates found)
   # - contradiction_queue.json (if contradictions found)
   # - working/ (directory with deduplicated blocks)
   ```
3. Inspect dedup queue
   ```bash
   cat $HOME/.dib_work/4_archivist/dedup_groups_queue.json | python -m json.tool | head -50
   # Should show ReviewItem objects with:
   # - item_id
   # - review_type: "borderline_similarity"
   # - blocks: [block_a, block_b]
   # - context: "Similarity: 0.75 (borderline range)"
   ```
4. Check log for queue statistics
   - Should show "X duplicates merged"
   - Should show "Y contradictions queued"
   - Should show "Z queued for review"

**Expected Results**:
- ✅ Dedup queue file created if borderline items found
- ✅ Queue items properly formatted with blocks and context
- ✅ Similarity scores in 0.70-0.82 range
- ✅ Auto-merged duplicates (≥0.82) removed from working files

---

### Phase 3c: Pipeline Blocks for Dedup Resolution

**Objective**: Verify pipeline pauses when queues have items

**Test Steps**:
1. If dedup queue items exist:
   - Pipeline should pause after Archivist Pass 1b
   - Log should show: "❌ Pipeline paused for dedup/contradiction resolution"
   - Progress bar should show "Paused"
2. If no queue items (all auto-resolved):
   - Pipeline should continue to Pass 2
   - Log should show: "✓ Archivist complete: no dedup/contradiction items to review"

**Expected Results**:
- ✅ Pipeline blocks when queue items present
- ✅ User can navigate to `/queue/dedup` to review
- ✅ Pipeline continues after user resolves all items

---

### Phase 3d: Dedup Composition Workflow (If Queues Have Items)

**Objective**: Verify user can compose dedup results

**Test Steps**:
1. Go to `/queue/dedup` if items in queue
2. Click on first dedup item
   - Should show `/compose/dedup/0` interface
   - Should display multiple source blocks in panels
   - Should have composition textarea
3. Check boxes to select blocks to include
   - Selected blocks should highlight
   - Unselected blocks should be grayed out
4. Click "Get LLM Guidance"
   - Should show spinner briefly
   - Should display LLM composition suggestion
5. Edit composition textarea
   - Copy text from source blocks
   - Remove redundancy
   - Add [source:filename] prefixes for attribution
6. Click "Approve Composition"
   - Composition should be saved to working file
   - Source blocks marked for cleanup (not removed, just marked)
   - Queue updated
   - Should advance to next dedup item or back to queue list
7. Complete all dedup items in queue
   - Queue count should decrease
   - When queue empty, "Begin Process" button should appear on UI

**Expected Results**:
- ✅ Multiple blocks displayed for selection
- ✅ LLM provides composition guidance
- ✅ User can compose canonical result
- ✅ Approved compositions saved to working files
- ✅ Pipeline resumes after all queue items resolved

---

### Phase 4: Archivist Pass 2 - Narrative Reordering

**Objective**: Verify final vision/detail output created

**Test Steps**:
1. After dedup queue resolved (if any), pipeline continues
2. Wait for Pass 2 to complete
3. Verify final output structure
   ```bash
   find $HOME/.dib_work/4_archivist/ -name "*.md" -type f | head -20
   # Should show structure like:
   # 4_archivist/memory/architecture/vision.md
   # 4_archivist/memory/architecture/detail.md
   # 4_archivist/admin/operations/vision.md
   # 4_archivist/admin/operations/detail.md
   # etc.
   ```
4. Inspect a vision.md file
   ```bash
   head -100 $HOME/.dib_work/4_archivist/memory/architecture/vision.md
   # Should show:
   # - PROPRIETARY header
   # - Strategic explanations (high-level)
   # - Foundational concepts
   # - NO forward references to detail.md
   # - Cross-links to related files
   ```
5. Inspect a detail.md file
   ```bash
   head -100 $HOME/.dib_work/4_archivist/memory/architecture/detail.md
   # Should show:
   # - PROPRIETARY header
   # - Technical implementation details
   # - Code examples, specifics
   # - References back to vision.md
   # - Logical progression from simple → complex
   ```
6. Verify narrative order
   - Check that concepts are introduced before used
   - Check that general topics come before specific

**Expected Results**:
- ✅ Output organized as `{subsystem}/{category}/{vision.md,detail.md}`
- ✅ Vision contains strategic, foundational content
- ✅ Detail contains technical, implementation content
- ✅ No forward references (concepts defined before use)
- ✅ Cross-links between vision and detail files

---

### Phase 5: Dashboard Progress Display

**Throughout all phases**:

**Test Steps**:
1. Keep dashboard open during entire pipeline
2. Verify progress bar animates
   - Should start orange/yellow (Compass)
   - Should turn blue (E/A/C)
   - Should turn green (Archivist)
   - Should reach 100% at completion
3. Verify stage indicator updates
   - Should show "Compass", "Excavator", "Archeologist", "Curator", "Archivist"
4. Verify file count updates in real-time
   - "X/Y files processed" should increment
5. Verify no errors shown in log
   - All lines should be informational or green ✓
   - No red ❌ lines unless expected test failure

**Expected Results**:
- ✅ Progress bar animates smoothly
- ✅ Stage indicator updates correctly
- ✅ File counts update in real-time
- ✅ No errors during normal processing

---

## Success Criteria

### Must Have (Blocking)
- [ ] Manifest review blocks pipeline until 100% complete
- [ ] Compass junk detection excludes zero-keyword files
- [ ] E/A/C streams per-block, no memory accumulation
- [ ] Curator writes classified files with metadata
- [ ] Archivist creates working files per subsystem/category
- [ ] Dedup detection generates queue files
- [ ] Dedup composition UI functional
- [ ] Pipeline blocks when queue has items
- [ ] Pass 2 produces vision.md and detail.md files
- [ ] No errors in logs during processing

### Should Have (Important)
- [ ] Progress bar animates correctly
- [ ] Dashboard shows real-time updates
- [ ] File counts update during processing
- [ ] LLM composition guidance helpful
- [ ] Source blocks correctly highlighted when selected

### Nice to Have (Polish)
- [ ] Keyboard shortcuts work (M/K/S for dedup actions)
- [ ] Sync scroll between comparison panels
- [ ] Cross-links between vision/detail files work
- [ ] Metadata displayed clearly (similarity scores, source files)

---

## Failure Scenarios & Recovery

### If Manifest Review Fails
- Check that `manifest.json` has `pending_review` > 0
- Check that UI shows review interface
- Verify back button works
- Verify "Approve Remaining" works
- **Recovery**: Manually edit manifest.json to set `pending_review: 0`, click "Begin Process" again

### If E/A/C Doesn't Progress
- Check Ollama is running: `curl http://localhost:11434/api/tags`
- Check logs for LLM errors
- Verify Archeologist classification didn't fail 3+ times per block
- **Recovery**: Check error logs, restart pipeline from checkpoint

### If Dedup Queue Doesn't Appear
- Verify working files exist in `4_archivist/working/`
- Verify blocks have embeddings computed (check for `embedding` field in JSON)
- Verify HDBSCAN clustering produced duplicate candidates
- **Recovery**: Run `python -m src.archivist <input> <output> --verbose` to debug

### If Pass 2 Doesn't Create Final Files
- Check that dedup queue was empty (or resolved)
- Verify working files still exist (not deleted)
- Check logs for LLM narrative reordering errors
- **Recovery**: Manually run `python -m src.archivist <input> <output> --skip-dedup` to resume from Pass 2

---

## Performance Expectations

| Phase | Dataset Size | Expected Time |
|-------|--------------|----------------|
| Compass (discovery) | 1000 files | 1-2 min |
| Excavator (chunking) | 1000 files | 2-5 min |
| Archeologist (classification) | 5000 blocks | 5-15 min |
| Curator (writing) | 5000 blocks | 2-5 min |
| Archivist Pass 1a (sorting) | 5000 blocks | < 1 min |
| Archivist Pass 1b (dedup) | 5000 blocks | 2-10 min |
| Dedup resolution (user) | 50 queue items | 10-30 min (interactive) |
| Archivist Pass 2 (reordering) | 50 subsystem/category | 5-15 min |
| **Total** | | **30-90 min** |

---

## Test Artifacts to Preserve

After test, save:
1. Dashboard screenshot showing 100% completion
2. `$HOME/.dib_work/4_archivist/` output directory tree
3. Sample vision.md and detail.md files
4. Final log file with [STAGE:] markers
5. This test plan marked with pass/fail dates

---

## Sign-Off

- **Tester**: 
- **Date**: 
- **Result**: ☐ PASS  ☐ FAIL
- **Notes**: 

