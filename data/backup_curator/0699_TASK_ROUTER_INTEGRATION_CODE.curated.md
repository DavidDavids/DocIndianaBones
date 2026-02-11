<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/TASK_ROUTER_INTEGRATION_CODE.md
PROCESSED: 2026-01-17T16:55:29.456361
NOTE: Original source file may no longer exist at this location.
-->

# Quick Integration: Adding TaskRouter to MCP Server

> **TAGS**: logic_flows/implementation (1.00), operations/integration (0.60)

> **TYPE**: detail

# Quick Integration: Adding TaskRouter to MCP Server

**Time to Integrate:** 15-20 minutes  
**Complexity:** Medium  
**Testing Time:** 5-10 minutes

---

## Overview

This shows exactly what code to add to `mcp_task_server.py` to integrate the TaskRouter.

---

## Step 1: Add Imports (At Top of File)

```python
# Add these imports near the top of mcp_task_server.py

from polaris.task_router import get_router, ModelCapability
import logging

logger = logging.getLogger(__name__)

# Initialize router at module level
router = get_router()
```

---

## Step 2: Update Tool List

Find the `@server.list_tools()` function and add the validation tool:

### Current Code (Example)
```python
@server.list_tools()
async def list_tools():
    return [
        {
            "name": "query_hierarchy",
            "description": "Query task hierarchy...",
            # ...
        },
        {
            "name": "get_current_context",
            "description": "Get current context...",
            # ...
        },
        # ... more tools ...
    ]
```

### Updated Code
```python
@server.list_tools()
async def list_tools():
    return [
        # ===== MODEL VALIDATION TOOL (NEW) =====
        {
            "name": "validate_task_model",
            "description": (
                "⚠️  IMPORTANT: Validate that your current model is correct for this task. "
                "Call this FIRST before processing any task. "
                "Prevents wrong model from executing (e.g., GPT-4o verifying its own work). "
                "Returns: {is_match: bool, warning: string if mismatched}"
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "task_id": {
                        "type": "string",
                        "description": (
                            "Task ID to validate (e.g., 'TASK-POL-003'). "
                            "Call this before starting any task."
                        )
                    }
                },
                "required": ["task_id"]
            }
        },
        
        # ===== EXISTING TOOLS =====
        {
            "name": "query_hierarchy",
            "description": "Query task hierarchy...",
            # ... rest unchanged
        },
        # ... rest of tools unchanged ...
    ]
```

---

## Step 3: Add Tool Handler

Find the `@server.call_tool()` function and add the validation handler:

### Current Code (Example)
```python
@server.call_tool()
async def call_tool(name: str, arguments: dict, request: ChatRequest):
    if name == "query_hierarchy":
        # ... implementation
        pass
    elif name == "get_current_context":
        # ... implementation
        pass
    else:
        return {"error": f"Unknown tool: {name}"}
```

### Updated Code
```python
@server.call_tool()
async def call_tool(name: str, arguments: dict, request: ChatRequest):
    
    # ===== MODEL VALIDATION TOOL (NEW) =====
    if name == "validate_task_model":
        task_id = arguments.get("task_id")
        
        if not task_id:
            return {
                "status": "error",
                "message": "task_id is required",
                "example": "validate_task_model task_id: TASK-POL-003"
            }
        
        # Get current model from chat request
        current_model = request.model.family
        
        # Validate assignment
        validation = await router.validate_model_assignment(
            task_id=task_id,
            current_model=current_model
        )
        
        # Return validation result
        if validation["is_match"]:
            return {
                "status": "ok",
                "message": f"✅ Model match confirmed for {task_id}",
                "task_id": task_id,
                "assigned_model": validation["details"]["assigned_model"],
                "current_model": validation["details"]["current_model"],
                "task_description": validation["details"]["task_description"]
            }
        else:
            return {
                "status": "warning",
                "message": validation["warning"],
                "task_id": task_id,
                "details": validation["details"]
            }
    
    # ===== EXISTING TOOLS =====
    if name == "query_hierarchy":
        # ... implementation unchanged
        pass
    elif name == "get_current_context":
        # ... implementation unchanged
        pass
    # ... rest unchanged ...
```

---

## Step 4: Add Pre-Execution Validation (Optional But Recommended)

For important task execution tools, add validation before execution:

### For `create_task_simplified`

```python
elif name == "create_task_simplified":
    task_id = arguments.get("task_id")
    
    # VALIDATE MODEL BEFORE EXECUTION
    if task_id:
        current_model = request.model.family
        validation = await router.validate_model_assignment(
            task_id=task_id,
            current_model=current_model
        )
        
        # Log warning if mismatch (but allow execution)
        if not validation["is_match"]:
            logger.warning(
                f"Model mismatch for {task_id}: {current_model} != "
                f"{validation['details']['assigned_model']}"
            )
            logger.warning(validation["warning"])
    
    # Now execute the tool
    result = create_simplified_task_impl(arguments)
    
    # Add warning to result if there was a mismatch
    if task_id and validation and not validation["is_match"]:
        result["_model_warning"] = validation["warning"]
    
    return result
```

### For `update_task_simplified`

```python
elif name == "update_task_simplified":
    task_id = arguments.get("task_id")
    
    # VALIDATE MODEL BEFORE EXECUTION
    if task_id:
        current_model = request.model.family
        validation = await router.validate_model_assignment(
            task_id=task_id,
            current_model=current_model
        )
        
        # Log warning if mismatch (but allow execution)
        if not validation["is_match"]:
            logger.warning(f"Model mismatch for {task_id}")
    
    # Execute the tool
    return update_simplified_task_impl(arguments)
```

---

## Step 5: Example Usage in Chat

After integration, users can:

### Validate Task Model

```
User: @polaris validate_task_model task_id: TASK-POL-003

Response:
❌ TASK MODEL MISMATCH

Task: TASK-POL-003 - Create bidirectional converter
Assigned to: Claude 3 Opus
Your model: GPT-4o

Why this matters:
  • Task requires deep_reasoning capability
  • GPT-4o doesn't specialize in this capability
  • ⚠️  EXAMPLE PROBLEM: GPT-4o will verify its own work

✅ FIX:
  1. Switch to Claude 3 Opus in the model picker
  2. Re-run your command
  3. Claude 3 Opus will handle it correctly

Alternative models that CAN handle this task:
  • Claude 3.5 Sonnet
```

---

## Step 6: Testing

### Test 1: Correct Model

```bash
# In VS Code Chat with Claude Opus selected:
@polaris validate_task_model task_id: TASK-POL-003

# Expected:
✅ Model match confirmed for TASK-POL-003
```

### Test 2: Wrong Model

```bash
# In VS Code Chat with GPT-4o selected:
@polaris validate_task_model task_id: TASK-POL-003

# Expected:
❌ TASK MODEL MISMATCH
... warning message ...
```

### Test 3: Unknown Task

```bash
# In VS Code Chat (any model):
@polaris validate_task_model task_id: TASK-UNKNOWN-999

# Expected:
Status: unknown_task
```

---

## Complete Code Snippet (Ready to Copy)

If you want the complete updated `call_tool` function:

```python
@server.call_tool()
async def call_tool(name: str, arguments: dict, request: ChatRequest):
    """Route tool calls to implementations."""
    
    # ===== MODEL VALIDATION TOOL =====
    if name == "validate_task_model":
        task_id = arguments.get("task_id")
        
        if not task_id:
            return {
                "status": "error",
                "message": "task_id is required",
                "example": "validate_task_model task_id: TASK-POL-003"
            }
        
        current_model = request.model.family
        validation = await router.validate_model_assignment(
            task_id=task_id,
            current_model=current_model
        )
        
        if validation["is_match"]:
            return {
                "status": "ok",
                "message": f"✅ Model match confirmed for {task_id}",
                "task_id": task_id,
                "assigned_model": validation["details"]["assigned_model"],
                "current_model": validation["details"]["current_model"],
                "task_description": validation["details"]["task_description"]
            }
        else:
            return {
                "status": "warning",
                "message": validation["warning"],
                "task_id": task_id,
                "details": validation["details"]
            }
    
    # ===== EXISTING TOOLS (UNCHANGED) =====
    
    if name == "query_hierarchy":
        # Existing implementation
        pass
    
    elif name == "get_current_context":
        # Existing implementation
        pass
    
    elif name == "create_work_item":
        # Existing implementation
        pass
    
    elif name == "update_status":
        # Existing implementation
        pass
    
    elif name == "complete_task":
        # Existing implementation
        pass
    
    elif name == "list_active_stories":
        # Existing implementation
        pass
    
    elif name == "show_path_to_root":
        # Existing implementation
        pass
    
    elif name == "search_by_title":
        # Existing implementation
        pass
    
    elif name == "get_simplified_tasks":
        # Existing implementation
        pass
    
    elif name == "create_task_simplified":
        # Existing implementation
        # With optional validation added above
        pass
    
    elif name == "update_task_simplified":
        # Existing implementation
        pass
    
    elif name == "get_task_simplified":
        # Existing implementation
        pass
    
    elif name == "list_tasks_simplified":
        # Existing implementation
        pass
    
    else:
        return {
            "error": f"Unknown tool: {name}",
            "available_tools": [
                "validate_task_model",
                "query_hierarchy",
                "get_current_context",
                # ... etc
            ]
        }
```

---

## Verification Checklist

After integration:

- [ ] `polaris/task_router.py` exists in project
- [ ] Imports added to `mcp_task_server.py`
- [ ] Router initialized at module level
- [ ] `validate_task_model` tool in tool list
- [ ] Tool handler implemented
- [ ] Tool callable in VS Code (@polaris validate_task_model)
- [ ] Correct model: returns ✅ success
- [ ] Wrong model: returns ❌ warning
- [ ] Unknown task: returns appropriate response

---

## Troubleshooting

### "ImportError: cannot import name 'get_router'"

**Fix:** Ensure `polaris/task_router.py` exists with `get_router()` function

### Tool doesn't appear in chat

**Fix:** Ensure `validate_task_model` is in the dict returned by `list_tools()`

### "Unknown model" error

**Fix:** Check model family matches (e.g., "haiku" not "claude-haiku")

### Validation always returns "is_match: True"

**Fix:** Verify validation code is being called and task exists in TASK_ASSIGNMENTS

---

## That's It!

You're done. The router is now integrated and ready to prevent model mismatches.

**Next:** Test it with a real task and share feedback!

