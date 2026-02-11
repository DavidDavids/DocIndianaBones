<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/TESTING_WALKTHROUGH.md
PROCESSED: 2026-01-17T16:55:23.931313
NOTE: Original source file may no longer exist at this location.
-->

# TaskRouter Testing Walkthrough

> **TAGS**: operations/testing (1.00), technical_architecture/implementation (0.30), logic_flows/requirements (0.20)

> **TYPE**: detail

# TaskRouter Testing Walkthrough

**Status:** Ready to test  
**Estimated Time:** 15 minutes  
**Difficulty:** Easy

---

## Overview

You'll test the TaskRouter in VS Code Chat by:
1. Starting the MCP server
2. Calling the validation tool with **correct model**
3. Calling the validation tool with **wrong model**
4. Verifying the warnings/success messages

---

## Part 1: Start the MCP Server

### Step 1.1: Open Terminal in VS Code

1. In VS Code, press `Ctrl+` (backtick) to open integrated terminal
2. Navigate to the task queue server:
```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/task_queue
```

3. Run the server:
```bash
python3 mcp_task_server.py
```

### Step 1.2: Look for This Output

You should see something like:
```
🤖 HaiberDyn Task Queue MCP Server Starting...
   Version: mcp 1.22.0 (latest)
   Tasks directory: tasks/definitions/
   Simplification Layer: ✅ ACTIVE
   Model Validation: ✅ ACTIVE

Available tools:
   - validate_task_model (NEW - prevents model mismatches)
   - list_pending_tasks
   - get_task_details
   - claim_task
   - complete_task
   - list_tasks_simplified (human-friendly format)
   - get_task_simplified (human-friendly format)
   - create_task_simplified (from Tasker format)

Waiting for connections from Claude/Copilot...
```

**✅ If you see "Model Validation: ✅ ACTIVE"** - Great! Server is running.

**❌ If you see "Model Validation: ⚠️ NOT AVAILABLE"** - The import failed. Check Step 1.3.

### Step 1.3: If Import Failed

If you see the warning, check these:

**Check 1:** Does `task_router.py` exist?
```bash
ls -la /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/task_router.py
```

**Expected:** File should exist and be readable

**Check 2:** Can Python find it?
```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris
python3 -c "from task_router import get_router; print('✅ Import works')"
```

**Expected:** Should print `✅ Import works`

**If that worked but the server still fails:**
- The MCP server is in a different directory (`task_queue/`)
- Copy `task_router.py` there:
```bash
cp /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/task_router.py \
   /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/task_queue/task_router.py
```

Then restart the server.

---

## Part 2: Connect to VS Code Chat

### Step 2.1: Configure .claude/settings.local.json

You need to register the MCP server with VS Code.

1. Find or create `.claude/settings.local.json` in your workspace root
2. Add the MCP server configuration:

```json
{
  "mcpServers": {
    "haiberdyn-task-queue": {
      "command": "python3",
      "args": [
        "/mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/task_queue/mcp_task_server.py"
      ]
    }
  }
}
```

3. Save the file
4. Restart VS Code (or reload the window: Ctrl+Shift+P → "Developer: Reload Window")

### Step 2.2: Verify Connection

1. Open VS Code Chat (Ctrl+Alt+I)
2. Look for the `@polaris` reference in the chat input
3. If you see it, the MCP server is connected ✅

If you don't see it:
- Check that the terminal running `mcp_task_server.py` is still active
- Check for error messages in that terminal
- Restart the server and reload VS Code

---

## Part 3: Test with Correct Model

### Setup: Select Claude Opus

1. In the VS Code Chat window, look at the **model picker** at the top
2. Click it and select **Claude 3 Opus** (or "Claude Opus")
3. Confirm it shows "Claude 3 Opus" in the picker

### Test: Call Validation Tool

In the chat input, type:
```
@polaris validate_task_model task_id: TASK-POL-003
```

Press Enter.

### Expected Output

You should see something like:
```json
{
  "status": "ok",
  "message": "✅ Model match confirmed for TASK-POL-003",
  "task_id": "TASK-POL-003",
  "assigned_model": "claude-opus",
  "current_model": "claude-opus",
  "task_description": "Create bidirectional converter"
}
```

**If you see this:** ✅ Correct! The validation worked.

**If you see an error:** 
- Check the terminal running the server for error messages
- Make sure task_router.py imported successfully
- Try a different task_id (maybe TASK-POL-001 or TASK-POL-006)

---

## Part 4: Test with Wrong Model

### Setup: Select GPT-4o

1. Click the **model picker** again
2. Select **GPT-4o** (or "gpt-4-turbo" if available)
3. Confirm it shows the new model

### Test: Call Validation Tool

In the chat input, type the **exact same command**:
```
@polaris validate_task_model task_id: TASK-POL-003
```

Press Enter.

### Expected Output

You should see something like:
```json
{
  "status": "warning",
  "message": "❌ TASK MODEL MISMATCH\n\nTask: TASK-POL-003 - Create bidirectional converter\nAssigned to: Claude 3 Opus\nYour model: GPT-4o\n\nWhy this matters:\n  • Task requires deep_reasoning capability\n  • GPT-4o doesn't have this capability\n  • Result may be low quality or fail\n\n⚠️  EXAMPLE PROBLEM: Claude 3 Opus will verify its own work\n\n✅ FIX:\n  1. Switch to Claude 3 Opus in the model picker\n  2. Re-run your command\n  3. Claude 3 Opus will handle it correctly\n\nAlternative models that CAN handle this task:\n  • Claude 3.5 Sonnet",
  "task_id": "TASK-POL-003",
  "details": {
    "assigned_model": "claude-opus",
    "current_model": "gpt-4o",
    "required_capability": "deep_reasoning"
  }
}
```

**If you see this:** ✅ Perfect! The warning system works.

**How to read it:**
- Shows the task needs Claude Opus
- Shows you're using GPT-4o
- Shows why that's a problem
- Shows clear fix instructions
- Shows alternatives

---

## Part 5: Test Different Scenarios

Now test a few more to understand the system:

### Scenario A: Simple Task with "Wrong" Model

This should PASS because the model has the required capability even if not assigned:

1. Switch to **Claude 3.5 Haiku** (fast/cheap)
2. Run:
```
@polaris validate_task_model task_id: TASK-POL-006
```

**Expected:** ✅ Success (Haiku has general_coding capability)

### Scenario B: Unknown Task

1. Keep any model selected
2. Run:
```
@polaris validate_task_model task_id: TASK-UNKNOWN-999
```

**Expected:** ✅ Success (unknown tasks bypass validation)

### Scenario C: Simple Task with Best Model

1. Switch to **Claude 3 Opus**
2. Run:
```
@polaris validate_task_model task_id: TASK-POL-001
```

**Expected:** ✅ Success (perfect match)

---

## Part 6: Understanding the Results

### What "is_match: true" Means

The model is appropriate for the task. Either:
- It's the assigned model, OR
- It has the required capability

### What "is_match: false" Means

The model doesn't have the required capability for the task. You should:
1. Switch to the assigned model shown in the warning
2. Re-run the command
3. Task will execute correctly

### Capability Levels

| Level | Fast | Cheap | Can do |
|-------|------|-------|--------|
| SIMPLE_TASKS | ✅ | ✅ | JSON edits, simple changes |
| GENERAL_CODING | ⚠️ | ⚠️ | New features, fixes |
| REASONING | ❌ | ❌ | Architecture decisions |
| DEEP_REASONING | ❌ | ❌ | Novel solutions, strategy |
| MULTIMODAL | ❌ | ❌ | Image analysis (GPT-4o only) |

---

## Part 7: What to Look For

### Good Signs

✅ Server starts with "Model Validation: ✅ ACTIVE"  
✅ Tool appears in @polaris references  
✅ Correct model returns "is_match: true"  
✅ Wrong model returns clear warning  
✅ Warnings have helpful fix instructions  
✅ Terminal shows logs like "Model validation for TASK-POL-003: claude-opus - Match: True"

### Troubleshooting Signs

❌ Server won't start → Check Python path and imports  
❌ Tool doesn't appear → Check .claude/settings.local.json  
❌ Always returns "is_match: true" → task_router.py not loading  
❌ Returns generic errors → Check terminal for import errors  

---

## Part 8: Sample Commands to Try

Pick any of these to test:

```bash
# Simple tasks (Haiku is fine)
@polaris validate_task_model task_id: TASK-POL-006
@polaris validate_task_model task_id: TASK-POL-007
@polaris validate_task_model task_id: TASK-POL-009

# General coding (Sonnet is fine)
@polaris validate_task_model task_id: TASK-POL-004
@polaris validate_task_model task_id: TASK-POL-005
@polaris validate_task_model task_id: TASK-POL-008

# Deep reasoning (Opus required)
@polaris validate_task_model task_id: TASK-POL-001
@polaris validate_task_model task_id: TASK-POL-002
@polaris validate_task_model task_id: TASK-POL-003

# Multimodal (GPT-4o preferred)
@polaris validate_task_model task_id: TASK-POLARIS-004
```

---

## Part 9: Interpreting Terminal Logs

While you test, watch the terminal running the server. You should see:

```
INFO:__main__:Model validation for TASK-POL-003: claude-opus - Match: True
```

or

```
INFO:__main__:Model validation for TASK-POL-003: gpt-4o - Match: False
```

This confirms the validation ran.

---

## Success Criteria

You know it's working when:

1. ✅ Server starts with "Model Validation: ✅ ACTIVE"
2. ✅ Tool is callable via @polaris
3. ✅ Correct model shows "is_match: true"
4. ✅ Wrong model shows "is_match: false" with clear warning
5. ✅ Terminal logs show validation attempts
6. ✅ You can switch models and see different results

---

## Common Issues & Fixes

### Issue: "Unknown tool: validate_task_model"

**Cause:** Tool wasn't added to tool list  
**Fix:** Check mcp_task_server.py around line 150-170, make sure the tool is in the list

### Issue: "ImportError: cannot import name 'get_router'"

**Cause:** task_router.py not in the same directory as mcp_task_server.py  
**Fix:** Copy task_router.py to `/mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/task_queue/`

### Issue: Model detection returns "unknown"

**Cause:** VS Code isn't passing model info, or it's in a different format  
**Fix:** Try with explicit task anyway - validation still works

### Issue: Tool exists but returns empty result

**Cause:** Router not initializing properly  
**Fix:** Check that `task_router.py` has all the model profiles and task assignments

---

## Next Steps After Testing

Once you've confirmed it works:

1. **Document Results** - Note which models work for which tasks
2. **Monitor Logs** - Keep an eye on terminal output to see when validation runs
3. **Plan Jetson** - When hardware arrives, update model profiles with NIM configs
4. **Share with Team** - Let others know about the validation tool

---

## Questions During Testing?

If anything doesn't work as expected:
1. Check the terminal running the server for error messages
2. Share the error output - it usually tells us what's wrong
3. Try restarting the server (Ctrl+C, then `python3 mcp_task_server.py` again)

---

**Ready to test? Start with Part 1.** Let me know how it goes! 🚀

