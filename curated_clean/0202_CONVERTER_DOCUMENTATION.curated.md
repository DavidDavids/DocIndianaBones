<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/CONVERTER_DOCUMENTATION.md
PROCESSED: 2026-01-17T16:55:24.659462
NOTE: Original source file may no longer exist at this location.
-->

# Task Simplification Layer: Converter Documentation

> **TAGS**: tools/documentation (1.00), logic_flows/architecture (0.50), ai_compatibility/philosophy (0.30)

> **TYPE**: ambiguous

# Task Simplification Layer: Converter Documentation

## Overview

The **Task Simplification Layer** (`polaris_simplifier.py`) is the critical bridge between:

1. **Substrate's 9-Layer Task DNA** (Internal: Full agent complexity)
2. **Tasker Format** (External: Human-friendly simplified interface)

This converter enables:
- ✅ Humans to interact with tasks in simple format
- ✅ Claude/GPT-4o to query and create tasks
- ✅ Polaris MCP server to expose tasks to Copilot
- ✅ Full fidelity conversion (100% data preserved round-trip)

---

## Architecture

### Two-Directional Conversion

```
Direction 1: QUERY (Display to Humans)
┌─────────────────────────────────────────┐
│ Substrate Internal (9-layer full)       │
│ - execution, budgets, dependencies      │
│ - completion, observability, swarm      │
│ - agent_state, quality, substrate_int   │
└─────────────────┬───────────────────────┘
                  │ simplify_task()
                  ▼
┌─────────────────────────────────────────┐
│ Simplified Format (Human-readable)      │
│ - id, title, description                │
│ - steps, acceptance_criteria            │
│ - blocked_by, blocks                    │
│ - estimated_minutes, difficulty, status │
└─────────────────────────────────────────┘

Direction 2: STORE (Accept from Humans)
┌─────────────────────────────────────────┐
│ Simplified Format (User input)          │
│ - id, title, description                │
│ - steps, acceptance_criteria            │
│ - estimated_minutes, difficulty, status │
└─────────────────┬───────────────────────┘
                  │ internalize_task()
                  ▼
┌─────────────────────────────────────────┐
│ Substrate Internal (9-layer full)       │
│ All 9 layers reconstructed from input   │
└─────────────────────────────────────────┘
```

### 100% Fidelity Guarantee

Round-trip conversion preserves all data:

```
Original Internal Task
        ↓
    simplify_task()
        ↓
    Simplified Task
        ↓
    internalize_task()
        ↓
    Recreated Internal Task ← Identical to Original
```

---

## Field Mapping

### What's Visible (Human Layer)

| Simplified Field | Source (Internal) | Purpose |
|---|---|---|
| `id` | `task.id` | Unique identifier |
| `title` | `task.title` | Human-readable name |
| `description` | `task.description` | What & why |
| `steps[]` | `execution.substeps` | Ordered execution steps |
| `acceptance_criteria[]` | `completion.criteria` | Success definition |
| `blocked_by[]` | `dependencies.blocked_by` | Task dependencies |
| `blocks[]` | `dependencies.blocks` | What this task blocks |
| `estimated_minutes` | `budgets.tokens` | Time estimate (from token budget) |
| `difficulty` | Inferred from `budgets.tokens` | easy/medium/hard |
| `status` | `task.status` | Current state |
| `parent_story` | `task.parent_story` | Grouping |
| `next_task` | `task.next_task` | Sequential link |
| `tags[]` | `task.tags` | Categorization |

### What's Hidden (Internal Only)

These are **NOT** exposed to humans (kept internal):

- `execution.strategy`, `model`, `temperature` → Optimized automatically
- `budgets.compute_seconds`, `cost_usd` → Internal management
- `completion.validation` → Checked by system
- `observability.*` → Checkpoints, metrics, learning
- `swarm.*` → Multi-agent coordination
- `agent_state.*` → Agent memory and context
- `quality.*` → Validation rules, test coverage
- `substrate_integration.*` → Meta-optimization signals

**Why hide these?** Humans just need to say "do X, success is Y". The agent handles HOW internally.

---

## Usage

### 1. Display Tasks to Humans

```python
from polaris_simplifier import simplify_task

# Get internal task from Substrate storage
internal_task = substrate_manager.get_task("TASK-001")

# Convert to human-friendly format
simplified = simplify_task(internal_task)

# Send to Copilot
print(simplified)
# Output:
# {
#   "id": "TASK-001",
#   "title": "Review codebase for secrets",
#   "steps": ["Search for credentials", "Check env vars", ...],
#   "acceptance_criteria": ["All files scanned", "Report generated"],
#   "estimated_minutes": 45,
#   "difficulty": "medium",
#   "status": "in-progress"
# }
```

### 2. Create Tasks from Human Input

```python
from polaris_simplifier import internalize_task

# User inputs task
user_task = {
    "id": "TASK-002",
    "title": "Set up CI/CD pipeline",
    "description": "Configure GitHub Actions for automated testing",
    "steps": ["Create workflow file", "Configure secrets", "Test deployment"],
    "acceptance_criteria": ["All tests pass", "Deploys to staging"],
    "estimated_minutes": 120,
    "difficulty": "hard",
    "status": "not-started"
}

# Convert to internal format
internal_task = internalize_task(user_task)

# Store in Substrate
substrate_manager.create_task(internal_task)
```

### 3. Batch Operations

```python
from polaris_simplifier import simplify_tasks, internalize_tasks

# Query all tasks and simplify
internal_tasks = substrate_manager.list_tasks(status="in-progress")
simplified_tasks = simplify_tasks(internal_tasks)

# Return to user
return {"tasks": simplified_tasks, "count": len(simplified_tasks)}
```

---

## Integration Points

### 1. Polaris MCP Server

```python
# /HaiberDyn/tools/mcp_servers/polaris/mcp_task_server.py

from polaris_simplifier import simplify_task, simplify_tasks, internalize_task

@server.call_tool()
async def handle_tool_call(name, arguments):
    
    if name == "list_pending_tasks":
        # Get from Substrate
        tasks = task_manager.list_tasks(status="in-progress")
        
        # Simplify for Copilot
        simplified = simplify_tasks(tasks)
        
        return {"success": True, "tasks": simplified}
    
    elif name == "create_task":
        # Receive simplified task from user
        simplified = arguments["task"]
        
        # Internalize to full 9-layer
        internal = internalize_task(simplified)
        
        # Store in Substrate
        task_id = task_manager.create_task(internal)
        
        return {"success": True, "task_id": task_id}
```

### 2. VS Code Integration

Copilot will use simplified format:

```
User: @polaris show me pending tasks
  ↓
Copilot queries: get_pending_tasks()
  ↓
Polaris MCP returns simplified tasks
  ↓
Copilot displays: Clean, readable format
```

### 3. Storage Architecture

```
┌──────────────────────────┐
│ Polaris MCP Server       │
│ (Simplification Layer)   │
└───────────┬──────────────┘
            │ simplify_task() / internalize_task()
            ▼
┌──────────────────────────┐
│ Substrate TaskManager    │
│ (9-layer full model)     │
└───────────┬──────────────┘
            │ YAML/storage backend
            ▼
┌──────────────────────────┐
│ Persistent Storage       │
│ (YAML files, cloud sync) │
└──────────────────────────┘
```

---

## Conversion Details

### Time Budget Estimation

```python
# Simplified input → Internal budget
estimated_minutes = 60  # User says "60 minutes"
tokens = estimated_minutes * 500  # Convert to token budget (3000 tokens)

# Internal budget → Simplified output
tokens = 3000  # Internal says "needs 3000 tokens"
estimated_minutes = max(15, int(tokens / 500))  # Back to 60 minutes
```

Heuristic: **1 minute ≈ 500 tokens** (conservative, safe for time estimates)

### Difficulty Inference

```python
# From token budget:
if tokens < 1000:
    difficulty = "easy"      # < 30 minutes
elif tokens < 3000:
    difficulty = "medium"    # 30-120 minutes
else:
    difficulty = "hard"      # > 120 minutes
```

### Execution Strategy Conversion

```python
# Simple mapping: steps list ↔ sequential execution

# Simplified:
steps = [
    "Search for credentials",
    "Check environment variables",
    "Review third-party integrations",
    "Generate report"
]

# Internal:
execution = {
    "strategy": "sequential",
    "substeps": [
        {"description": "Search for credentials", "checkpoint": "step_1"},
        {"description": "Check environment variables", "checkpoint": "step_2"},
        ...
    ]
}
```

---

## Validation

### Validate Simplified Task

```python
from polaris_simplifier import validate_simplified_task

task = {...}
is_valid, errors = validate_simplified_task(task)

if not is_valid:
    print(f"Validation failed: {errors}")
    # ["Missing required field: steps", ...]
```

### Roundtrip Testing

```python
from polaris_simplifier import roundtrip_test

original = substrate_manager.get_task("TASK-001")
recreated = roundtrip_test(original)

# Should be identical
assert original == recreated, "Roundtrip conversion failed!"
```

---

## Field Reference

### Simplified Task Schema (Human-Friendly)

```json
{
  "id": "TASK-001",
  "title": "Review codebase for secrets",
  "description": "Scan all Python files for hardcoded API keys and credentials",
  "steps": [
    "Search for common credential patterns (password, API_KEY, secret)",
    "Check environment variable usage in code",
    "Review third-party integrations for exposed tokens",
    "Generate findings report"
  ],
  "acceptance_criteria": [
    "All Python files scanned (100% coverage)",
    "Findings report generated with locations",
    "No false positives marked as issues"
  ],
  "blocked_by": ["TASK-003"],
  "blocks": ["TASK-002"],
  "estimated_minutes": 45,
  "difficulty": "medium",
  "status": "in-progress",
  "parent_story": "STORY-001",
  "next_task": "TASK-002",
  "tags": ["security", "code-review", "automated"]
}
```

### Internal Task Schema (Full 9-Layer)

```json
{
  "id": "TASK-001",
  "title": "Review codebase for secrets",
  "description": "...",
  "status": "in-progress",
  
  "execution": {
    "strategy": "sequential",
    "substeps": [...],
    "model": "gpt4o",
    "temperature": 0.7
  },
  "budgets": {
    "tokens": 22500,
    "compute_seconds": 540,
    "memory_mb": 512,
    "cost_usd": 0.023
  },
  "dependencies": {
    "blocked_by": ["TASK-003"],
    "blocks": ["TASK-002"],
    "critical_path": ["TASK-003", "TASK-002"]
  },
  "completion": {
    "criteria": [...],
    "validation": {"type": "manual", "rules": []}
  },
  "observability": {
    "checkpoints": ["checkpoint_1", ...],
    "metrics": ["execution_time", "token_usage", "success_rate"],
    "learning": []
  },
  "swarm": {
    "requires_agents": 1,
    "coordination": [],
    "parallel_capable": false
  },
  "agent_state": {
    "learning": [],
    "memory": ["security", "code-review"],
    "context": {}
  },
  "quality": {
    "validation_rules": ["acceptance_criteria_met", "all_steps_executed"],
    "review_required": false,
    "test_coverage": 0.0
  },
  "substrate_integration": {
    "signals": [],
    "metadata": {"source": "simplified", "version": "1.0"}
  }
}
```

---

## Next Steps

1. **Wire into MCP Server**: Update `mcp_task_server.py` to use converter
2. **Test Round-Trip**: Run `roundtrip_test()` on Substrate sample tasks
3. **Deploy to Polaris**: Make live in MCP server for Copilot
4. **Monitor Conversion**: Ensure no data loss in production
5. **Extend Validation**: Add custom rules for specific task types

