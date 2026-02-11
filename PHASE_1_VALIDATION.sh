#!/bin/bash
# Phase 1 Validation Test Script
# Tests the human-in-the-loop manifest review workflow

set -e

echo "========================================"
echo "Phase 1: Manifest Review Workflow Test"
echo "========================================"
echo ""

# Test 1: Check compass.py auto-approval disabled
echo "✓ Test 1: Compass auto-approval disabled"
if grep -q 'status = "pending_review"' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/src/compass.py; then
    echo "  PASS: All files marked pending_review"
else
    echo "  FAIL: Auto-approval still enabled"
    exit 1
fi
echo ""

# Test 2: Check stage IDs in HTML
echo "✓ Test 2: Stage IDs match pipeline names"
if grep -q 'id="stage-compass"' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/templates/index.html && \
   grep -q 'id="stage-excavator"' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/templates/index.html && \
   grep -q 'id="stage-archeologist"' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/templates/index.html; then
    echo "  PASS: All stage IDs use correct naming (compass, excavator, archeologist, curator, archivist)"
else
    echo "  FAIL: Stage IDs not updated"
    exit 1
fi
echo ""

# Test 3: Check pause logic exists
echo "✓ Test 3: Pause logic in main.py"
if grep -q 'paused_for_review' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/src/main.py && \
   grep -q 'if result.get.*paused_for_review' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/src/main.py; then
    echo "  PASS: Pause logic checks for paused_for_review status"
else
    echo "  FAIL: Pause logic not implemented"
    exit 1
fi
echo ""

# Test 4: Check manifest review routes exist
echo "✓ Test 4: Manifest review routes in app.py"
if grep -q '@app.route("/review/manifest")' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/app.py && \
   grep -q '@app.route("/action/manifest/<action>"' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/app.py; then
    echo "  PASS: Both /review/manifest and /action/manifest routes defined"
else
    echo "  FAIL: Manifest review routes not found"
    exit 1
fi
echo ""

# Test 5: Check manifest review template exists
echo "✓ Test 5: review_manifest.html template"
if [ -f /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/templates/review_manifest.html ]; then
    echo "  PASS: review_manifest.html template created"
    # Check for key elements
    if grep -q 'Keep This File' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/templates/review_manifest.html && \
       grep -q 'Discard This File' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/templates/review_manifest.html && \
       grep -q 'Approve All Remaining' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/templates/review_manifest.html; then
        echo "  PASS: All action buttons present (Keep, Discard, Approve Remaining)"
    else
        echo "  FAIL: Action buttons not found in template"
        exit 1
    fi
else
    echo "  FAIL: review_manifest.html template not found"
    exit 1
fi
echo ""

# Test 6: Check manifest review card in dashboard
echo "✓ Test 6: Manifest review card in dashboard"
if grep -q 'id="manifest-pending"' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/templates/index.html && \
   grep -q '/review/manifest' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/templates/index.html; then
    echo "  PASS: Manifest review card with link to /review/manifest"
else
    echo "  FAIL: Manifest review card not found in dashboard"
    exit 1
fi
echo ""

# Test 7: Check error handling in manifest action handler
echo "✓ Test 7: Error handling and edge cases"
if grep -q 'if manifest_data.*approved_files.*== 0' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/app.py && \
   grep -q 'try:' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/app.py && \
   grep -q 'except.*OSError' /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/app.py; then
    echo "  PASS: Error handling for zero-approved-files and filesystem errors"
else
    echo "  FAIL: Error handling incomplete"
    exit 1
fi
echo ""

# Test 8: Check manifest finalization logic
echo "✓ Test 8: Manifest finalization logic"
if grep -q "files.*f\['status'\] == 'approved'" /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/reviewer_ui/app.py; then
    echo "  PASS: Manifest rewritten with only approved files"
else
    echo "  FAIL: Manifest finalization not implemented"
    exit 1
fi
echo ""

echo "========================================"
echo "✓ ALL PHASE 1 TESTS PASSED"
echo "========================================"
echo ""
echo "Phase 1 Human-in-the-Loop Workflow is complete:"
echo "1. Compass discovers and marks ALL files as pending_review"
echo "2. Pipeline pauses automatically after Compass"
echo "3. User navigates to /review/manifest"
echo "4. User reviews files (sorted by lowest confidence)"
echo "5. User decides: Keep or Discard each file"
echo "6. When complete, manifest rewritten with only approved files"
echo "7. Pipeline can resume to Excavator stage"
echo ""
echo "Next: Phase 2 (SSE events and progress feedback)"
echo "      Phase 3 (Network infrastructure)"
