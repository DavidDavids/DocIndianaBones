<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/TASKROUTER_CHEAT_SHEET.md
PROCESSED: 2026-01-17T04:30:18.515304
NOTE: Original source file may no longer exist at this location.
-->

# TaskRouter - Quick Cheat Sheet

> **TAGS**: operations/implementation (1.00), tools/documentation (0.80), ai_compatibility/testing (0.20)

> **TYPE**: detail

# TaskRouter - Quick Cheat Sheet

## One-Liner
Use this in VS Code Chat to validate tasks before execution.

## Command Format
```
@validation validate task_id=TASK_NAME model=model_name
```

## Example
```
@validation validate task_id=TASK-POL-003 model=sonnet
```

## Models Available
- `haiku` - Simple tasks ($0.80/1K)
- `sonnet` - Code & architecture ($3/1K)
- `gpt-4o` - Multimodal/images ($2.50/1K)

## Task IDs (All Tasks)
```
TASK-POL-001 thru 009
TASK-POLARIS-001 thru 007
```

## What It Tells You
- ✅ **PASS** = Correct model, go ahead
- ⚠️ **WARN** = Wrong model, shows fix and alternatives

## That's It
No Python. No setup. Just type in Chat.

---

## Task List (Who's Assigned)

**Sonnet tasks:**
- POL: 001, 002, 003, 004, 005, 008
- POLARIS: 001, 002, 003, 005

**Haiku tasks:**
- POL: 006, 007, 009
- POLARIS: 006, 007

**GPT-4o tasks:**
- POLARIS: 004 (multimodal)

## Examples

### ✅ Correct choice
```
@validation validate task_id=TASK-POL-003 model=sonnet
Result: ✅ PASS
```

### ⚠️ Wrong choice
```
@validation validate task_id=TASK-POLARIS-004 model=sonnet
Result: ⚠️ WARN - This task requires GPT-4o (multimodal)
```

### ✅ Simple task
```
@validation validate task_id=TASK-POL-007 model=haiku
Result: ✅ PASS
```

Done. Start using it.

