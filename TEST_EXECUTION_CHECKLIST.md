<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# DocIndianaBones MVP Testing - Execution Checklist

**Date**: January 3, 2026  
**Phase**: MVP Phase 1-2 - End-to-End Testing  
**Status**: Ready to Execute

---

## Pre-Test Environment Verification

### Prerequisites

- [ ] Docker Desktop installed and running
- [ ] `DIB_WORK_PATH` environment variable set (e.g., `$HOME/.dib_work`)
- [ ] Test documents directory prepared with sample files
- [ ] Ollama orchestrator accessible at `orchestrator:11434`
- [ ] Ollama embeddings accessible at `embeddings:11437`

### Environment Setup Commands

```bash
# Set work path (Windows PowerShell)
$env:DIB_WORK_PATH = "$env:USERPROFILE\.dib_work"

# Verify it's set
echo $env:DIB_WORK_PATH

# Start compose services
docker compose -f compose.docindianabones.yml up -d

# Verify services are running
docker compose ps
```

---

## Test Execution Plan

### Phase 1: Environment & Services Setup

**Step 1.1**: Verify Docker Desktop is running
- [ ] Docker daemon accessible
- [ ] `docker compose ps` returns running services

**Step 1.2**: Set environment variables
- [ ] `DIB_WORK_PATH` set to `$HOME/.dib_work`
- [ ] `$DIB_WORK_PATH/.dib_work` directory created

**Step 1.3**: Start DocIndianaBones services
```bash
cd c:\HaiberDyn-Local\github\HaiberDyn-Authority\DocIndianaBones
docker compose -f compose.docindianabones.yml up -d
```
- [ ] docindianabones-ui service running on port 5000
- [ ] orchestrator (Ollama) accessible
- [ ] embeddings (Ollama) accessible

**Step 1.4**: Verify network connectivity
```bash
curl http://localhost:5000/  # UI should respond
curl http://orchestrator:11434/api/tags  # Ollama orchestrator
curl http://embeddings:11437/api/tags    # Ollama embeddings
```

---

### Phase 2: Setup Wizard

**Step 2.1**: Navigate to UI
- [ ] Open browser to `http://localhost:5000`
- [ ] Setup wizard page loads
- [ ] Form shows input fields for:
  - Source directory path
  - Ollama orchestrator host
  - Ollama embeddings host
  - Keywords (comma-separated)

**Step 2.2**: Complete setup wizard
- [ ] Enter test source directory (with sample documents)
- [ ] Verify Ollama hosts are correct (orchestrator:11434, embeddings:11437)
- [ ] Enter test keywords (e.g., "test,sample,document")
- [ ] Click "Complete Setup"
- [ ] Dashboard page loads

---

### Phase 3: Compass Stage Execution

**Step 3.1**: Verify dashboard state
- [ ] Dashboard shows "Ready to Start" status
- [ ] "Start Pipeline" button visible and enabled
- [ ] No stages marked as running

**Step 3.2**: Execute Compass stage
- [ ] Click "Start Pipeline" button
- [ ] Compass stage marked as "running"
- [ ] Log output shows document discovery
- [ ] Wait for Compass to complete (~30 seconds to 2 minutes depending on document count)

**Step 3.3**: Verify Compass completion
- [ ] Compass stage marked as "complete" (green)
- [ ] Dashboard shows "Manifest Review Pending" card
- [ ] No automatic pipeline advancement (should pause here)
- [ ] Manifest created at `$DIB_WORK_PATH/1_compass/manifest.json`

**Step 3.4**: Verify manifest structure
```bash
# Check manifest file exists
cat $env:DIB_WORK_PATH\1_compass\manifest.json | ConvertFrom-Json | Select -First 5

# Verify all files are pending_review
cat $env:DIB_WORK_PATH\1_compass\manifest.json | ConvertFrom-Json | 
  Group-Object status | Select name, count
```

Expected output:
```
Name                           Count
----                           -----
pending_review                    N (where N > 0)
```

- [ ] Manifest contains all discovered files
- [ ] All files have `status: "pending_review"`
- [ ] Files have confidence scores

---

### Phase 4: Manifest Review Workflow

**Step 4.1**: Enter manifest review
- [ ] Click "Review Manifest" button on dashboard
- [ ] Redirected to `/review/manifest`
- [ ] First file displayed (lowest confidence first)

**Step 4.2**: Verify file review UI
- [ ] File path displayed
- [ ] Confidence score shown
- [ ] File size shown
- [ ] Content preview displayed (first 5000 characters)
- [ ] Progress indicator shows "File 1 of N pending"

**Step 4.3**: Test Keep decision
- [ ] Click "✓ Keep This File" button
- [ ] UI shows "Processing..." briefly
- [ ] Next pending file automatically displayed
- [ ] Progress indicator updated to "File 2 of N pending"
- [ ] Manifest saved with file marked as `approved: true`

**Step 4.4**: Test Discard decision
- [ ] Click "✗ Discard This File" button
- [ ] UI shows "Processing..." briefly
- [ ] Next pending file automatically displayed
- [ ] Progress indicator updated
- [ ] Manifest saved with file marked as `excluded: true`

**Step 4.5**: Test Approve Remaining
- [ ] Continue reviewing files until a few remain
- [ ] Click "→ Approve All Remaining" button
- [ ] All remaining files marked as `approved: true`
- [ ] Redirected to completion summary

**Step 4.6**: Verify completion summary
- [ ] Summary page shows file counts:
  - X files approved (green)
  - Y files excluded (red)
  - Z total files (X + Y)
- [ ] "Begin Process" button visible and enabled
- [ ] "Go Back" button visible (allows reviewing again)

**Step 4.7**: Verify manifest state
```bash
# Check manifest after review complete
cat $env:DIB_WORK_PATH\1_compass\manifest.json | ConvertFrom-Json | 
  Group-Object status | Select name, count
```

Expected output:
```
Name                           Count
----                           -----
approved                           X
excluded                           Y
```

- [ ] No files have `status: "pending_review"` (all reviewed)
- [ ] Files marked as either `approved` or `excluded`

---

### Phase 5: Pipeline Startup & Real-Time Progress

**Step 5.1**: Start Excavator phase
- [ ] Click "Begin Process" button on completion summary
- [ ] Redirected to dashboard
- [ ] Manifest shows `locked: true` in metadata

**Step 5.2**: Verify manifest filtering
```bash
# Check manifest contains ONLY approved files
cat $env:DIB_WORK_PATH\1_compass\manifest.json | ConvertFrom-Json | 
  Where-Object { $_.status -eq "approved" } | Measure-Object

# Should show count = approved files count (from summary)
```

- [ ] Manifest filtered to approved files only
- [ ] Excluded files permanently removed from manifest

**Step 5.3**: Verify Excavator execution
- [ ] Excavator stage marked as "running" (orange)
- [ ] Log output shows block extraction
- [ ] Progress bar visible and animating

**Step 5.4**: Monitor real-time progress
- [ ] Progress bar updates smoothly (0% → 100%)
- [ ] File count shown: "X/Y items processed"
- [ ] Progress percentage updates continuously
- [ ] Current stage displayed: "Processing: Excavator"

Expected progress updates every 5-10 seconds:
```
Progress: 10/50 items processed (20%)
Progress: 20/50 items processed (40%)
Progress: 30/50 items processed (60%)
...
Progress: 50/50 items processed (100%)
```

**Step 5.5**: Monitor stage transitions
- [ ] Excavator completes (green checkmark)
- [ ] Progress bar resets or shows next stage
- [ ] Current stage changes to "Processing: Archeologist"
- [ ] Progress continues from 0% for new stage (or shows combined progress)

**Step 5.6**: Verify error handling
- [ ] If error occurs, error message displayed on dashboard
- [ ] Error message shows specific details (disk space, file permission, etc.)
- [ ] Error doesn't crash UI (graceful handling)

---

### Phase 6: Pipeline Completion

**Step 6.1**: Wait for full pipeline completion
- [ ] All stages progress through: Excavator → Archeologist → Curator → Archivist
- [ ] Progress bar reaches 100%
- [ ] Dashboard shows "Pipeline Complete" or "Ready for Review"

**Step 6.2**: Verify output structure
```bash
# Check output directory
ls -R $env:DIB_WORK_PATH\

# Expected structure:
# 1_compass/manifest.json
# 2_excavator/blocks.json
# 3_archeologist/classified.json
# 4_curator/output/
# 5_archivist/archive.json
```

**Step 6.3**: Verify final output contains only approved files
```bash
# Check final manifest
cat $env:DIB_WORK_PATH\1_compass\manifest.json | ConvertFrom-Json | 
  Select-Object filename, status | Format-Table

# All entries should have status: "approved" or "excluded"
# Excluded should not appear in curator output
```

- [ ] Output contains only approved files (no excluded files)
- [ ] File blocks properly extracted and classified
- [ ] Metadata preserved (source path, confidence scores)

---

## Test Results Summary

### Part A: Manifest Review Workflow ✓ / ✗

- [ ] Compass completes and pauses pipeline
- [ ] Dashboard shows "Manifest Review Pending"
- [ ] Review UI loads first file (lowest confidence first)
- [ ] Keep decision auto-advances to next file
- [ ] Discard decision auto-advances to next file
- [ ] Approve Remaining works correctly
- [ ] Completion summary shows correct statistics
- [ ] All manifest decisions saved immediately

**Result**: PASS / FAIL

### Part B: Real-Time Progress Display ✓ / ✗

- [ ] Progress bar visible and animating
- [ ] File count updates in real-time ("X/Y items processed")
- [ ] Progress percentage shown continuously
- [ ] Current stage displayed and updates
- [ ] Stage transitions show correctly
- [ ] Error messages appear if pipeline fails
- [ ] SSE connection established and maintained

**Result**: PASS / FAIL

### Part C: Pipeline Execution & Filtering ✓ / ✗

- [ ] Begin Process button triggers Excavator
- [ ] Manifest locked after Begin Process
- [ ] Excluded files removed from manifest
- [ ] Final output contains ONLY approved files
- [ ] All stages complete successfully
- [ ] No file corruption or data loss
- [ ] Metadata preserved throughout pipeline

**Result**: PASS / FAIL

---

## Known Issues to Watch For

1. **SSE Connection Drops**
   - If browser shows no progress updates for >30 seconds
   - Check browser console for errors
   - Connection should auto-reconnect

2. **Slow Progress Updates**
   - Progress markers only emit every 10-50 blocks
   - Normal behavior - not necessarily an error
   - Bar should still animate smoothly

3. **File Preview Too Large**
   - Files showing >5000 chars in preview
   - Check app.py review_manifest() route (should truncate)

4. **Manifest Not Locked**
   - Check begin_manifest_process route for `locked=True` assignment
   - Should set locked timestamp

5. **Excluded Files Still in Output**
   - Check manifest filtering in begin_manifest_process
   - Files with `status: "excluded"` should be removed

---

## Post-Test Analysis

### If All Tests PASS ✅

**MVP is READY FOR PRODUCTION**
- Manifest review workflow fully functional
- Real-time progress display working
- Pipeline respects user approvals
- Data integrity maintained
- Next: Deploy to staging environment for broader testing

### If Any Tests FAIL ✗

Document:
1. Which test step failed
2. What was expected vs. actual behavior
3. Error messages from browser console
4. Error messages from server logs
5. Manifest state at failure point
6. Which file modification needs fixing

Then: File issue with reproduction steps for targeted fix.

---

## Test Environment Cleanup

After testing, clean up resources:

```bash
# Stop services
docker compose -f compose.docindianabones.yml down

# Clean test data (OPTIONAL - keep for debugging if tests failed)
# rm -r $env:DIB_WORK_PATH
```

---

**Status**: READY TO EXECUTE  
**Estimated Duration**: 10-30 minutes (depending on document count and network speed)  
**Prerequisites Check**: Run "Phase 1: Environment & Services Setup" before starting tests
