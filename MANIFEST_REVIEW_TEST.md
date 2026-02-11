<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# DocIndianaBones Manifest Review & Pipeline Startup Test Plan

## Overview

This document describes the end-to-end test plan for validating the manifest review workflow and real-time progress display.

## Test Scenario

**Goal**: Validate that a user can complete the manifest review workflow and see real-time progress as the pipeline executes.

### Prerequisites

1. DocIndianaBones services running (compose.docindianabones.yml)
2. Ollama orchestrator and embeddings services running
3. Test documents directory created
4. `DIB_WORK_PATH=$HOME/.dib_work` environment variable set

### Test Steps

#### Phase 1: Initial Setup

1. **Launch the UI**
   - Navigate to `http://localhost:5000`
   - Should show setup wizard (source directory, Ollama settings, keywords)
   - Complete setup wizard with test parameters

2. **Start Compass Stage**
   - Click "Start" button
   - Compass stage should run and discover documents
   - Manifest created at `$DIB_WORK_PATH/1_compass/manifest.json`
   - Compass completes, pipeline pauses

#### Phase 2: Manifest Review

3. **View Manifest Review Page**
   - Dashboard shows "Manifest Review Pending" card
   - Click "Review Manifest" button
   - Should be redirected to review_manifest page
   - First file displayed (lowest confidence score)
   - File info card shows: filename, path, confidence score, file size
   - File content preview displayed (first 5000 chars)

4. **File Review Loop**
   - **Keep Decision**:
     - Click "✓ Keep This File" button
     - File marked as approved
     - Manifest saved with pending_review -= 1
     - Next pending file auto-displayed
     - Progress indicator updated
   
   - **Discard Decision**:
     - Click "✗ Discard This File" button  
     - File marked as excluded
     - Manifest saved with pending_review -= 1
     - Next pending file auto-displayed
     - Progress indicator updated
   
   - **Approve Remaining**:
     - Click "→ Approve All Remaining" button
     - All remaining pending_review files marked as approved
     - Manifest saved
     - Goes directly to completion summary

5. **Review Completion**
   - When pending_review == 0:
     - Completion summary page displayed
     - Shows:
       - ✅ message with file counts (approved, excluded, total)
       - Stats cards: number approved, number excluded, total processed
       - "Begin Process" button (enabled because approved_files > 0)
     - Statistics card shows:
       - X files approved (green)
       - Y files excluded (red)
       - Z total files
   
   - **Edge Case: Zero Approved Files**:
     - If user excludes ALL files:
       - Completion summary shows ❌ message
       - "Begin Process" button is disabled
       - "Go Back" button available to fix decisions

6. **Back Button**
   - Click "Go Back" button during review
   - Returns to review_manifest
   - Shows first pending file again
   - Can re-review and change decisions
   - Changed decisions are saved to manifest

#### Phase 3: Pipeline Execution

7. **Begin Process**
   - Click "Begin Process" button
   - Manifest is locked (locked=True, locked_at timestamp)
   - Manifest rewritten to contain ONLY approved files
   - Excavator phase immediately starts
   - Redirect to dashboard

8. **Real-Time Progress Display**
   - Dashboard shows:
     - Status: "Pipeline Running" with pulse animation
     - Current stage: "EXCAVATOR" (from [STAGE:excavator] marker)
     - Progress bar: animates from 0% to 100%
     - File count: "X/Y items processed" updated in real-time
     - Progress percent: "X%" updated in real-time
   
   - **SSE Events Work Correctly**:
     - stage_progress events emitted from pipeline subprocess
     - Dashboard receives events and updates UI in real-time
     - Progress bar smoothly animates
     - Stage name updates when entering new stage
     - File count increments as files are processed

9. **Stage Progression**
   - Watch pipeline progress through stages:
     - Excavator: blocks extracted
     - Archeologist: blocks classified  
     - Curator: documents written
     - Archivist: final archive built
   - Each stage shows in current activity
   - Progress bar reflects overall pipeline progress

10. **Pipeline Completion**
    - When all stages complete:
      - Status changes to "Completed" with checkmark
      - Progress bar at 100%
      - Output directory shows results

## Expected Results

### Manifest Review Flow
- ✅ Files displayed one at a time, sorted by lowest confidence first
- ✅ Keep/Discard decisions advance to next file automatically
- ✅ Completion summary shows when all files reviewed
- ✅ "Begin Process" button only enabled when approved_files > 0
- ✅ Back button allows fixing decisions
- ✅ All decisions persisted to manifest.json

### Pipeline Execution
- ✅ Pipeline starts immediately after "Begin Process" click
- ✅ Dashboard shows real-time progress via SSE events
- ✅ Progress bar animates smoothly from 0-100%
- ✅ Current stage displayed and updates as pipeline progresses
- ✅ File count updates in real-time
- ✅ Pipeline executes only on approved files (excluded files not processed)
- ✅ Final output contains only approved file content

### Error Handling
- ✅ Manifest load errors show specific error messages
- ✅ File I/O errors display with ❌ prefix
- ✅ Pipeline errors propagate to dashboard
- ✅ User can retry or cancel on errors

## Test Data

### Minimal Test Case (5 files)
- 2 high confidence (will be auto-approved)
- 2 medium confidence (should be kept)
- 1 low confidence (should be discarded)
- Expected result: 4 approved, 1 excluded

### Realistic Test Case (20+ files)
- Mix of confidence scores
- Variety of file types (markdown, text, json)
- Some files to approve, some to exclude
- Validates pagination and progress tracking

## Performance Metrics

- Manifest review page loads in < 1s
- File auto-advance happens in < 500ms
- SSE progress updates visible within 1s of occurrence
- Progress bar smooth (no stuttering)
- Memory stable during long pipeline runs

## Troubleshooting Guide

### Manifest review shows no files
- Check: manifest.json exists at `$DIB_WORK_PATH/1_compass/manifest.json`
- Check: pending_review field is > 0
- Check: files array has entries with status="pending_review"

### Progress bar not updating
- Check: SSE connection is active (browser console)
- Check: stage_progress events are being emitted (check app.py logs)
- Check: [STAGE:] markers present in subprocess output
- Check: pipeline runner is connected to event listener

### Pipeline doesn't start after Begin Process
- Check: manifest.json is not already locked
- Check: config_path is valid
- Check: checkpoint.json exists (for resume=True)
- Check: pipeline subprocess can access approved files

### Files keep showing as pending after decision
- Check: manifest.json is being written (check timestamps)
- Check: app.py error logs for save failures
- Check: disk space available

## Sign-Off

- [ ] Manifest review flow tested end-to-end
- [ ] All files reviewed and decisions applied
- [ ] Begin Process initiated successfully
- [ ] Real-time progress displayed on dashboard
- [ ] Pipeline completed without errors
- [ ] Output directory contains expected results
- [ ] No errors in browser console
- [ ] No errors in app.py logs
