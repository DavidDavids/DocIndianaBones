<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/TASK_ROUTER_IMPLEMENTATION_GUIDE.md
PROCESSED: 2026-01-17T04:30:18.517228
NOTE: Original source file may no longer exist at this location.
-->

# Task Router Implementation Guide

> **TAGS**: technical_architecture/implementation (1.00), logic_flows/integration (0.80), operations/testing (0.20)

> **TYPE**: detail

# Task Router Implementation Guide

**Status:** Ready for Integration  
**Priority:** HIGH - Prevents model mismatches  
**Estimated Integration Time:** 30 minutes

---

## Overview

The `TaskRouter` validates that the correct model is being used for each task BEFORE execution. This prevents the "GPT-4o verifies its own work" problem.

**Key Features:**
- ✅ Model capability validation
- ✅ Task-to-model assignment mapping
- ✅ Clear error messages with fix instructions
- ✅ Suggestions for alternative models
- ✅ Extensible task registry

---

## How It Works

### 1. Detection

When an MCP tool is called:
```python
async def some_mcp_tool(request: ChatRequest, task_id: str):
    # Tool receives model info from ChatRequest
    current_model = request.model.family  # e.g., "gpt-4o"
```

### 2. Validation

Task router checks assignment:
```python
router = get_router()
validation = await router.validate_model_assignment(
    task_id="TASK-POL-003",
    current_model="gpt-4o"
)
```

### 3. Response

Returns validation result:
```python
{
    "is_match": False,
    "warning": "❌ TASK MODEL MISMATCH\n\nTask: TASK-POL-003 - Create bidirectional converter\n..."
}
```

### 4. Action

Tool either:
- **ALLOW:** Execute (if is_match=True)
- **WARN:** Show warning but execute
- **REJECT:** Block execution and show error

---

## Integration Steps

### Step 1: Import Task Router

In `mcp_task_server.py`:

```python
from polaris.task_router import get_router, ModelCapability

router = get_router()
```

### Step 2: Add Validation Tool

Register a new MCP tool:

```python
@server.list_tools()
async def list_tools():
    return [
        # ... existing tools ...
        {
            "name": "validate_task_model",
            "description": (
                "⚠️  IMPORTANT: Validate that your current model is correct for this task. "
                "Call this FIRST before processing any task. "
                "Prevents wrong model from executing (e.g., GPT-4o verifying its own work)."
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "task_id": {
                        "type": "string",
                        "description": "Task ID to validate (e.g., 'TASK-POL-003')"
                    }
                },
                "required": ["task_id"]
            }
        }
    ]
```

### Step 3: Implement Validation Tool

```python
@server.call_tool()
async def call_tool(name: str, arguments: dict, request: ChatRequest):
    
    if name == "validate_task_model":
        validation = await router.validate_model_assignment(
            task_id=arguments["task_id"],
            current_model=request.model.family
        )
        
        # If mismatch, show warning but allow execution (user can dismiss)
        if not validation["is_match"]:
            return {
                "status": "warning",
                "message": validation["warning"],
                "task_id": arguments["task_id"],
                "details": validation["details"]
            }
        
        return {
            "status": "ok",
            "message": f"✅ Model match confirmed for {arguments['task_id']}",
            "task_id": arguments["task_id"]
        }
    
    # ... other tools ...
```

### Step 4: Add Pre-Execution Check

For main task tools, add validation:

```python
@server.call_tool()
async def call_tool(name: str, arguments: dict, request: ChatRequest):
    
    # For task execution tools, validate model first
    if name in [
        "create_task_simplified",
        "update_task_simplified", 
        "complete_task"
    ]:
        task_id = arguments.get("task_id")
        
        if task_id:
            validation = await router.validate_model_assignment(
                task_id=task_id,
                current_model=request.model.family
            )
            
            # Log warning but allow execution
            if not validation["is_match"]:
                logger.warning(f"Model mismatch for {task_id}: {validation['warning']}")
                # Include warning in response
                result = await execute_tool(name, arguments)
                result["_model_warning"] = validation["warning"]
                return result
    
    # ... execute tool normally ...
```

### Step 5: Update Task Assignments

Add new tasks to `task_router.py` as they're created:

```python
TASK_ASSIGNMENTS = {
    # ... existing ...
    "TASK-NEW-001": {
        "assigned_model": "claude-opus",  # or "sonnet", "haiku", "gpt-4o"
        "min_capability": ModelCapability.REASONING,
        "description": "Your task description",
        "reason": "Why this model is best"
    }
}
```

---

## Usage Examples

### Example 1: User Validates Task (Recommended)

User types in chat:

```
@polaris validate_task_model task_id: TASK-POL-003
```

Response:
```
✅ Model match confirmed for TASK-POL-003

Task: TASK-POL-003 - Create bidirectional converter
Assigned model: Claude 3 Opus (deep reasoning required)
Your model: Claude 3 Opus ✅

You're good to go!
```

### Example 2: Wrong Model Detection

User types (with GPT-4o selected):
```
@polaris validate_task_model task_id: TASK-POL-003
```

Response:
```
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
  • Claude 3.5 Sonnet (slower, less capable)
```

### Example 3: Simple Task with Flexible Model

User types (with Claude Opus):
```
@polaris validate_task_model task_id: TASK-POL-006
```

Response:
```
✅ Model match confirmed for TASK-POL-006

Task: TASK-POL-006 - Update configuration
Assigned model: Claude 3.5 Haiku
Your model: Claude 3 Opus ✅ (has general_coding capability)

You're overqualified for this task (Opus > Haiku), but it's fine!
Consider using Haiku to save costs on simple tasks.
```

---

## Model Capability Levels

### 1. SIMPLE_TASKS
**Models:** Haiku, Sonnet, Opus, GPT-4o  
**Examples:** JSON edits, simple rewrites, formatting  
**Cost:** Lowest  
**Speed:** Fastest

### 2. GENERAL_CODING
**Models:** Sonnet, Opus, GPT-4o, GPT-4-Turbo  
**Examples:** New features, bug fixes, refactoring  
**Cost:** Medium  
**Speed:** Medium

### 3. REASONING
**Models:** Opus, GPT-4o, GPT-4-Turbo  
**Examples:** Architecture decisions, complex algorithms  
**Cost:** High  
**Speed:** Slow

### 4. DEEP_REASONING
**Models:** Opus, GPT-4-Turbo  
**Examples:** System design, novel solutions, strategic planning  
**Cost:** Very High  
**Speed:** Very Slow

### 5. MULTIMODAL
**Models:** GPT-4o only (currently)  
**Examples:** Image analysis, diagram creation, visual reasoning  
**Cost:** Medium-High  
**Speed:** Medium

### 6. VERIFICATION
**Models:** All  
**Examples:** Code review, testing, validation  
**Cost:** Variable  
**Speed:** Variable

---

## Task Assignment Strategy

### CRITICAL TASKS (Use Best Model)
- Require deep architectural thinking
- Have cascading dependencies
- Need novel solutions
- **→ Assign to: Claude Opus**

**Examples:**
- TASK-POL-003: Bidirectional converter
- TASK-POL-002: Substrate integration
- TASK-POL-001: MCP server core

### HIGH PRIORITY TASKS (Use Strong Model)
- Require solid technical knowledge
- Need general coding skill
- Standard implementation
- **→ Assign to: Claude Sonnet OR GPT-4o**

**Examples:**
- TASK-POL-004: Tool registration
- TASK-POL-005: Placeholder tools
- TASK-POL-008: End-to-end tests

### ROUTINE TASKS (Use Fast Model)
- Straightforward implementation
- Well-defined requirements
- Simple changes
- **→ Assign to: Claude Haiku**

**Examples:**
- TASK-POL-006: Configuration updates
- TASK-POL-007: Settings files
- TASK-POL-009: Client scripts

### SPECIAL TASKS (Use Specialized Model)
- Require image/diagram analysis
- Need multimodal capabilities
- UI/UX focused
- **→ Assign to: GPT-4o**

**Examples:**
- TASK-POLARIS-004: Interactive UI components

---

## Cost Optimization

The router enables smart cost management:

```python
# Simple task with Opus (EXPENSIVE)
cost = 1000 tokens × $15/1k = $15

# Simple task with Haiku (EFFICIENT)
cost = 1000 tokens × $0.80/1k = $0.80

# Savings: 94% less per simple task
```

By assigning tasks appropriately:
- Save money on simple tasks (use Haiku)
- Use expensive models only when needed (Opus for complex work)
- Optimize for speed vs cost trade-offs

---

## Extending the Router

### Add a New Task

```python
# In task_router.py TASK_ASSIGNMENTS dict:

"TASK-YOUR-001": {
    "assigned_model": "claude-opus",  # Required
    "min_capability": ModelCapability.REASONING,  # Required
    "description": "Your task description",  # Required
    "reason": "Why this model is best"  # Required
}
```

### Add a New Model

```python
# In task_router.py MODEL_PROFILES dict:

"your-model": ModelProfile(
    model_id="your-model-id",
    model_family="your-model",
    display_name="Your Model Display Name",
    capabilities=[
        ModelCapability.SIMPLE_TASKS,
        ModelCapability.GENERAL_CODING,
    ],
    max_context_tokens=200000,
    cost_per_k_tokens=5.00,
    speed_tier="medium"
)
```

### Add Custom Logic

```python
class ExtendedRouter(TaskRouter):
    """Extended router with custom logic."""
    
    async def validate_model_assignment(self, task_id, current_model):
        """Override to add custom validation."""
        
        # First, run standard validation
        result = await super().validate_model_assignment(task_id, current_model)
        
        # Add custom logic
        if task_id.startswith("CUSTOM-"):
            result["custom_validation"] = True
        
        return result
```

---

## Testing the Router

### Test 1: Model Match

```python
router = get_router()
result = await router.validate_model_assignment(
    task_id="TASK-POL-003",
    current_model="claude-opus"
)
assert result["is_match"] == True
assert result["warning"] is None
```

### Test 2: Model Mismatch

```python
result = await router.validate_model_assignment(
    task_id="TASK-POL-003",  # Needs Opus
    current_model="haiku"  # Using Haiku
)
assert result["is_match"] == False
assert "MISMATCH" in result["warning"]
```

### Test 3: Alternative Capabilities

```python
result = await router.validate_model_assignment(
    task_id="TASK-POL-006",  # Needs simple_tasks
    current_model="claude-opus"  # Opus has it
)
assert result["is_match"] == True  # Still matches due to capability
```

### Test 4: Get Suggestions

```python
suggestion = await router.suggest_model_for_task("TASK-POL-003")
assert suggestion["recommended_model"] == "claude-opus"
```

---

## Integration Checklist

- [ ] Copy `task_router.py` to `/polaris/` directory
- [ ] Import router in `mcp_task_server.py`
- [ ] Add `validate_task_model` tool to tool list
- [ ] Implement validation tool handler
- [ ] Add pre-execution validation to task tools
- [ ] Update task assignments for all Polaris tasks
- [ ] Test with wrong model (should warn)
- [ ] Test with correct model (should pass)
- [ ] Document in `.claude/instructions.md`
- [ ] Add warning to chat instructions

---

## Files Modified

| File | Changes |
|------|---------|
| `polaris/task_router.py` | **NEW** - Router implementation |
| `polaris/mcp_task_server.py` | Add validation tool |
| `polaris/mcp_task_server.py` | Import router |
| `polaris/mcp_task_server.py` | Add pre-execution checks |
| `POLARIS-BATCH-002.md` | Update task specs with `assigned_model` field |

---

## Troubleshooting

### "Unknown task" warning

**Cause:** Task ID not in TASK_ASSIGNMENTS  
**Fix:** Add task to router with:
```python
"YOUR-TASK-ID": {
    "assigned_model": "...",
    "min_capability": ModelCapability.XXX,
    "description": "...",
    "reason": "..."
}
```

### Wrong model keeps executing

**Cause:** Pre-execution check isn't working  
**Fix:** Ensure this code runs for all task tools:
```python
validation = await router.validate_model_assignment(task_id, model)
if not validation["is_match"]:
    logger.warning(validation["warning"])
```

### Model not recognized

**Cause:** Model family doesn't match MODEL_PROFILES keys  
**Fix:** Check model family matches:
- "haiku" (not "claude-haiku" or "claude-3.5-haiku")
- "sonnet" (not "claude-sonnet")
- "claude-opus" (not "opus")
- "gpt-4o" (not "gpt-4o-2024-11-20")

---

## Next Steps

1. **TODAY:** Review this guide and test router locally
2. **TOMORROW:** Integrate into mcp_task_server.py
3. **NEXT:** Test with real tasks in Polaris workflow
4. **FUTURE:** Monitor model assignments and optimize

---

## Questions?

Refer to:
- `MULTI_AGENT_CONCURRENT_EXECUTION_RESEARCH.md` - Full technical details
- `task_router.py` - Implementation with detailed docstrings
- Test examples above - Real usage patterns

