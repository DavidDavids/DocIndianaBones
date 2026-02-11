<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# MVP Testing - Manual Verification Guide

**Date**: January 3, 2026  
**Purpose**: Step-by-step guide to manually test all Phase 1-2 features  
**Prerequisites**: Docker Desktop running, DIB_WORK_PATH environment variable set

---

## Quick Start (5 Minutes)

```powershell
# 1. Set work path
$env:DIB_WORK_PATH = "$env:USERPROFILE\.dib_work"
mkdir -p $env:DIB_WORK_PATH

# 2. Start services (from DocIndianaBones directory)
cd c:\HaiberDyn-Local\github\HaiberDyn-Authority\DocIndianaBones
docker compose -f compose.docindianabones.yml up -d docindianabones-ui

# 3. Open browser
Start-Process "http://localhost:5000"

# 4. Follow test steps below
```

---

## Test 1: Manifest Review Workflow (Phase 1)

### What We're Testing
- Compass discovers files and marks all as pending_review
- Pipeline pauses requiring human decision
- Review UI shows files sorted by lowest confidence
- Auto-advance works correctly
- Decisions are saved

### Manual Test Steps

**1.1: Setup & Compass Execution**

```
1. Navigate to http://localhost:5000
2. Setup wizard loads
3. Enter test parameters:
   - Source directory: c:\HaiberDyn-Local\github\HaiberDyn-Authority\DocIndianaBones (or similar)
   - Ollama orchestrator: orchestrator:11434
   - Ollama embeddings: embeddings:11437
   - Keywords: test, sample, document
4. Click "Complete Setup"
5. Dashboard loads
6. Click "Start Pipeline"
7. Wait for Compass to complete
   ✓ Expected: "Manifest Review Pending" card appears
   ✓ Expected: "Review Manifest" button visible
```

**1.2: Review UI Verification**

```
1. Click "Review Manifest" button
2. Review page loads with first file
   ✓ Expected: File path displayed
   ✓ Expected: Confidence score visible (e.g., 0.85)
   ✓ Expected: File size displayed
   ✓ Expected: File preview shown (first 5000 chars)
   ✓ Expected: Progress indicator: "File 1 of X pending"
3. Examine manifest file:
   cat $env:DIB_WORK_PATH\1_compass\manifest.json | ConvertFrom-Json | 
     Select-Object filename, status, confidence | Format-Table
   ✓ Expected: All files have status="pending_review"
   ✓ Expected: Files sorted by confidence (inspect JSON)
```

**1.3: Keep/Discard Decisions**

```
1. Click "✓ Keep This File" button
   ✓ Expected: UI briefly shows "Processing..."
   ✓ Expected: Next file appears
   ✓ Expected: Progress changes to "File 2 of X pending"
   ✓ Expected: Browser shows no errors

2. Click "✗ Discard This File" button
   ✓ Expected: UI briefly shows "Processing..."
   ✓ Expected: Next file appears
   ✓ Expected: Progress changes to "File 3 of X pending"
   ✓ Expected: Browser shows no errors

3. Verify manifest saved:
   cat $env:DIB_WORK_PATH\1_compass\manifest.json | ConvertFrom-Json |
     Where-Object { $_.filename -match "File1|File2" } |
     Select-Object filename, status
   ✓ Expected: File1 has status="approved"
   ✓ Expected: File2 has status="excluded"
```

**1.4: Approve Remaining**

```
1. Continue reviewing until 3-5 files remain
2. Click "→ Approve All Remaining" button
   ✓ Expected: Redirects to completion summary immediately
   ✓ Expected: No error messages

3. Verify all files reviewed:
   cat $env:DIB_WORK_PATH\1_compass\manifest.json | ConvertFrom-Json |
     Group-Object status
   ✓ Expected: Only "approved" and "excluded" statuses (no "pending_review")
   ✓ Expected: Count matches summary (X approved + Y excluded = total)
```

**1.5: Completion Summary**

```
1. Completion summary page visible
   ✓ Expected: Shows "✅ Manifest Review Complete"
   ✓ Expected: Stats show: "X files approved" (green)
   ✓ Expected: Stats show: "Y files excluded" (red)
   ✓ Expected: Stats show: "Z total files processed"

2. Verify "Begin Process" button
   ✓ Expected: Button is enabled (not greyed out)
   ✓ Expected: Button clickable
   ✓ Expected: "Go Back" button also visible

3. Test "Go Back" (optional)
   - Click "Go Back"
   ✓ Expected: Returns to review page
   ✓ Expected: Can make more decisions
   ✓ Expected: Returns to completion summary when done
```

**TEST 1 RESULT**: ✓ PASS / ✗ FAIL

---

## Test 2: Real-Time Progress Display (Phase 2)

### What We're Testing
- Dashboard displays real-time progress
- Progress bar animates smoothly
- File count updates continuously
- Current stage displayed
- Errors propagated correctly

### Manual Test Steps

**2.1: Begin Process**

```
1. From completion summary, click "Begin Process"
   ✓ Expected: Redirected to dashboard
   ✓ Expected: No error messages in browser console
   
2. Verify manifest locked:
   cat $env:DIB_WORK_PATH\1_compass\manifest.json | ConvertFrom-Json |
     Select-Object locked, locked_at
   ✓ Expected: locked=true
   ✓ Expected: locked_at contains recent timestamp
   
3. Verify manifest filtered:
   cat $env:DIB_WORK_PATH\1_compass\manifest.json | ConvertFrom-Json |
     Group-Object status
   ✓ Expected: Only "approved" entries (no "excluded" files)
```

**2.2: Progress Bar Animation**

```
1. Dashboard shows progress section
   ✓ Expected: Progress bar visible (horizontal bar)
   ✓ Expected: "0/0 items processed (0%)" initially
   ✓ Expected: "Processing: Excavator" shown

2. Watch progress bar over next 30 seconds
   ✓ Expected: Bar width increases smoothly
   ✓ Expected: Not jumpy or flickering
   ✓ Expected: Updates every 5-10 seconds
   
   Sample expected progression:
   Time 0s:  5/50 items (10%)
   Time 5s:  10/50 items (20%)
   Time 10s: 15/50 items (30%)
   Time 15s: 20/50 items (40%)
```

**2.3: File Count Updates**

```
1. Open browser DevTools (F12)
2. Go to Console tab
3. Watch dashboard for updates

4. Verify file count text:
   ✓ Expected: Shows "X/Y items processed"
   ✓ Expected: X increases monotonically
   ✓ Expected: Y stays constant (total files)
   ✓ Expected: Updates every 5-10 seconds

5. Monitor SSE events in DevTools Network tab:
   - Filter by "stage_progress" events
   ✓ Expected: Events arrive regularly
   ✓ Expected: Each event has: files_processed, files_total, progress_percent
```

**2.4: Stage Display**

```
1. Watch dashboard "Current Activity" section
   ✓ Expected: Shows "Processing: Excavator"
   ✓ Expected: Text remains visible and readable
   
2. Wait for Excavator to complete (2-5 minutes depending on file count)
   ✓ Expected: Excavator marked complete (green checkmark)
   ✓ Expected: Current activity changes to "Processing: Archeologist"
   ✓ Expected: Progress bar may reset or continue (both acceptable)
   
3. Continue watching through remaining stages:
   - Archeologist → completes
   - Curator → completes
   - Archivist → completes
   ✓ Expected: Each stage transitions smoothly
   ✓ Expected: Progress bar reaches 100% at end
```

**2.5: Error Handling (If Applicable)**

```
1. If any error occurs during pipeline:
   ✓ Expected: Error message appears on dashboard
   ✓ Expected: Error includes specific details (e.g., "Disk space low")
   ✓ Expected: UI doesn't crash (graceful degradation)
   ✓ Expected: Can still interact with dashboard
   
2. Check browser console for errors:
   - F12 → Console tab
   ✓ Expected: No JavaScript errors (red messages)
   ✓ Expected: Only normal logs (blue messages)
```

**TEST 2 RESULT**: ✓ PASS / ✗ FAIL

---

## Test 3: Data Integrity (Phase 1-2 Integration)

### What We're Testing
- Only approved files in final output
- Excluded files completely removed
- Metadata preserved
- No file corruption

### Manual Test Steps

**3.1: Verify Final Output**

```
1. Wait for pipeline to complete (status shows "Complete" or similar)

2. Check output directory structure:
   ls -R $env:DIB_WORK_PATH\
   
   ✓ Expected: Directories exist:
     - 1_compass/ (manifest.json with locked=true, approved files only)
     - 2_excavator/ (extracted blocks)
     - 3_archeologist/ (classified content)
     - 4_curator/ (final output files)
     - 5_archivist/ (archive)
```

**3.2: Verify Approved-Only Filtering**

```
1. Compare original manifest count to final count:
   
   # From completion summary, you noted:
   # X files approved
   # Y files excluded
   # (X + Y = total from Compass)
   
   # Check final output files:
   cat $env:DIB_WORK_PATH\4_curator\output\* | Measure-Object -Line
   
   ✓ Expected: Number of files in output = X (approved files)
   ✓ Expected: NO files with "excluded" tag in output
   ✓ Expected: File count matches completion summary
```

**3.3: Metadata Preservation**

```
1. Check manifest still contains all metadata:
   cat $env:DIB_WORK_PATH\1_compass\manifest.json | 
     ConvertFrom-Json | 
     Select-Object filename, confidence, size |
     Format-Table
   
   ✓ Expected: All approved files have confidence scores
   ✓ Expected: All approved files have size info
   ✓ Expected: No data loss or truncation
```

**3.4: No Corruption**

```
1. Verify block structure integrity:
   cat $env:DIB_WORK_PATH\2_excavator\blocks.json | 
     ConvertFrom-Json |
     Measure-Object
   
   ✓ Expected: Valid JSON (parses without errors)
   ✓ Expected: All blocks have required fields
   ✓ Expected: No truncated or malformed entries
```

**TEST 3 RESULT**: ✓ PASS / ✗ FAIL

---

## Test 4: Complete End-to-End Flow

### What We're Testing
- Full workflow from setup to completion
- No data loss or errors
- All systems integrated correctly

### Acceptance Criteria

```
✓ TEST 1 (Manifest Review): PASS
  - Compass pauses for review
  - Auto-advance works
  - Decisions saved
  
✓ TEST 2 (Real-Time Progress): PASS
  - Progress bar animates
  - File count updates
  - Stages transition
  
✓ TEST 3 (Data Integrity): PASS
  - Only approved files in output
  - Metadata preserved
  - No corruption
  
⟹ OVERALL RESULT: MVP READY FOR PRODUCTION
```

---

## Troubleshooting

### Issue: "Manifest Review Pending" doesn't appear

**Check**: 
1. Compass actually completed (check logs)
2. Pipeline didn't auto-start (should pause for review)
3. Manifest exists at `$env:DIB_WORK_PATH\1_compass\manifest.json`

**Solution**:
```bash
# View Compass logs
cat $env:DIB_WORK_PATH\logs\*.log | grep -i compass

# Check manifest exists
Test-Path $env:DIB_WORK_PATH\1_compass\manifest.json

# Manually trigger pause if needed (shouldn't be necessary)
```

### Issue: Progress bar not updating

**Check**:
1. Browser DevTools Console - any JS errors?
2. Browser Network tab - SSE events arriving?
3. Server logs - any pipeline errors?

**Solution**:
```bash
# Check for server errors
docker logs docindianabones-ui

# Check SSE listener registered
grep -n "stage_progress" app.py

# Verify pipeline markers present
grep -n "\[STAGE:" src/main.py
```

### Issue: Excluded files appear in output

**Check**:
1. Manifest filtering in begin_manifest_process()
2. Whether manifest.json was properly updated with "excluded" status

**Solution**:
```bash
# Verify manifest has excluded files marked
cat $env:DIB_WORK_PATH\1_compass\manifest.json | ConvertFrom-Json |
  Where-Object { $_.status -eq "excluded" } | Measure-Object

# Check if filtering logic is working
grep -A 10 "Filter manifest to approved" app.py
```

### Issue: Manifest not locked after Begin Process

**Check**:
1. begin_manifest_process() route actually sets locked=True
2. Route was successfully executed (check server logs)

**Solution**:
```bash
# Verify locked flag set
cat $env:DIB_WORK_PATH\1_compass\manifest.json | ConvertFrom-Json |
  Select-Object locked, locked_at

# Check route implementation
grep -B 5 -A 15 "def begin_manifest_process" app.py
```

---

## Success Criteria

| Test | Result | Evidence |
|------|--------|----------|
| Manifest Review | ✓/✗ | Dashboard shows "Review Pending", files review correctly |
| Real-Time Progress | ✓/✗ | Progress bar animates, file count updates, stages transition |
| Data Integrity | ✓/✗ | Only approved files in output, metadata preserved |
| End-to-End | ✓/✗ | All three tests pass, pipeline completes successfully |

---

## Next Steps After Testing

**If ALL Tests PASS** ✅
- MVP is production-ready
- Ready for staging deployment
- Ready for broader user testing

**If Any Test FAILS** ✗
- Document failure details (test number, step, expected vs actual)
- Check troubleshooting section above
- File issue with exact reproduction steps
- Then fix and re-test

---

**Created**: January 3, 2026  
**Purpose**: Manual verification of MVP Phase 1-2 features  
**Estimated Time**: 20-40 minutes depending on file count and network speed
