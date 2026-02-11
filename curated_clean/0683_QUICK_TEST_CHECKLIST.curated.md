<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/QUICK_TEST_CHECKLIST.md
PROCESSED: 2026-01-17T16:55:29.284391
NOTE: Original source file may no longer exist at this location.
-->

# Testing Checklist - Quick Reference

> **TAGS**: tools/documentation (1.00), operations/requirements (0.80), technical_architecture/implementation (0.20)

> **TYPE**: ambiguous

# Testing Checklist - Quick Reference

**Follow these steps in order** ⬇️

---

## ✅ STEP 1: Start the Server (5 minutes)

- [ ] Open terminal in VS Code (Ctrl+`)
- [ ] Navigate: `cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/task_queue`
- [ ] Run server: `python3 mcp_task_server.py`
- [ ] Look for: `Model Validation: ✅ ACTIVE` in output

**If you see ⚠️ instead:**
- [ ] Copy task_router.py to this directory (see TESTING_WALKTHROUGH.md Step 1.3)
- [ ] Restart server

**Result:** Server should be running and waiting for connections

---

## ✅ STEP 2: Connect VS Code (5 minutes)

- [ ] Create/edit `.claude/settings.local.json` in workspace root
- [ ] Add MCP server config (copy from TESTING_WALKTHROUGH.md Step 2.1)
- [ ] Save file
- [ ] Restart VS Code (Ctrl+Shift+P → "Developer: Reload Window")
- [ ] Open Chat (Ctrl+Alt+I)
- [ ] Look for `@polaris` in the chat input

**Result:** Chat should recognize @polaris reference

---

## ✅ STEP 3: Test Correct Model (3 minutes)

**Setup:**
- [ ] Click model picker
- [ ] Select **Claude 3 Opus** (or "Claude Opus")
- [ ] Confirm it's selected

**Test:**
- [ ] In chat, type: `@polaris validate_task_model task_id: TASK-POL-003`
- [ ] Press Enter
- [ ] Look for: `"message": "✅ Model match confirmed"`

**Result:** Should see success message with task details

---

## ✅ STEP 4: Test Wrong Model (3 minutes)

**Setup:**
- [ ] Click model picker
- [ ] Select **GPT-4o** (different from Claude)
- [ ] Confirm it's selected

**Test:**
- [ ] In chat, type: `@polaris validate_task_model task_id: TASK-POL-003`
- [ ] Press Enter
- [ ] Look for: `"status": "warning"` and `"❌ TASK MODEL MISMATCH"`

**Result:** Should see warning message with fix instructions

---

## ✅ STEP 5: Verify Warning Details (2 minutes)

In the warning message, check for:
- [ ] Task name: "Create bidirectional converter"
- [ ] Assigned model: "Claude 3 Opus"
- [ ] Your model: "GPT-4o"
- [ ] Why it matters: Explains the capability gap
- [ ] Fix instructions: Clear steps to switch model
- [ ] Alternatives: Shows other models that could work

**Result:** Warning should be clear and actionable

---

## 🎉 SUCCESS - You're Done!

If all 5 steps passed, the system is working! 

**What you've verified:**
✅ Server starts correctly  
✅ VS Code can call MCP tools  
✅ Correct model is recognized  
✅ Wrong model gets clear warning  
✅ Users know how to fix issues  

---

## ⚠️ If Something Didn't Work

Check the **TESTING_WALKTHROUGH.md** file:
- Step 1.3: Import troubleshooting
- Part 7: What to look for
- Part 8: Common issues & fixes

Each has detailed solutions.

---

## 📝 Notes While Testing

As you test, note:
- Does the server start without errors?
- How long does it take to get responses?
- Are the warning messages clear?
- Any unexpected errors?

Share these observations - they help me know if anything needs tweaking.

---

**Questions? Check TESTING_WALKTHROUGH.md** 📖

