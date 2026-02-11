<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/STRUCTURED_LOGGING_GUIDE.md
PROCESSED: 2026-01-17T04:30:17.503408
NOTE: Original source file may no longer exist at this location.
-->

# Structured Logging Guide for Polaris Implementation

> **TAGS**: tools/implementation (1.00), logic_flows/testing (0.50), operations/deployment (0.30)

> **TYPE**: detail

# Structured Logging Guide for Polaris Implementation

**CRITICAL:** This is NOT optional. All Polaris code must use `structlog` for logging.

## Quick Rules

1. **Use `structlog` library** - Not Python's built-in `logging` module
2. **Output format:** JSON lines (JSONL) only - one structured object per line
3. **File location:** `/HaiberDyn/data/polaris/logs/polaris-{YYYY-MM-DD}.jsonl`
4. **No plain-text .log files** - Ever. JSON only.
5. **Rotation:** Daily files, keep 30 days of history
6. **Console output:** Only if running in terminal (interactive debugging)

## Initialization (Copy This)

Every Python module needs this at the top:

```python
import structlog
from datetime import datetime

# Configure structlog (run once at module startup)
structlog.configure(
    processors=[
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.ProcessorFormatter.wrap_for_formatter,
    ],
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger()
```

## Event Types (LOCKED - Don't Improvise)

### Task Lifecycle Events

**task_started**
```python
logger.msg(
    "task_started",
    task_id="TASK-001",
    task_title="Review codebase",
    executor_type="gpt4o",
    budget_tokens=10000,
    timestamp_utc=datetime.utcnow().isoformat(),
)
```

**task_updated**
```python
logger.msg(
    "task_updated",
    task_id="TASK-001",
    field="status",
    old_value="in-progress",
    new_value="blocked",
    reason="Missing dependency",
    timestamp_utc=datetime.utcnow().isoformat(),
)
```

**task_completed**
```python
logger.msg(
    "task_completed",
    task_id="TASK-001",
    status="success",
    elapsed_seconds=180,
    tokens_used=4532,
    checkpoints_saved=3,
    quality_score=0.95,
    timestamp_utc=datetime.utcnow().isoformat(),
)
```

### Decision Point Events (Learning Loops)

```python
logger.msg(
    "decision_point",
    task_id="TASK-001",
    decision="choose_search_strategy",
    options=["semantic", "keyword", "hybrid"],
    chosen="semantic",
    confidence=0.92,
    reasoning="Semantic performs better on similar tasks (95% success rate)",
    timestamp_utc=datetime.utcnow().isoformat(),
)
```

### Checkpoint Events (Observability)

```python
logger.msg(
    "checkpoint_saved",
    task_id="TASK-001",
    checkpoint_id="ckpt-001-search",
    progress_percent=33,
    elapsed_seconds=45,
    state_hash="abc123def456",  # For resumption verification
    snapshot_size_bytes=2048,
    timestamp_utc=datetime.utcnow().isoformat(),
)
```

### Error Events (NOT Exceptions)

```python
logger.msg(
    "task_failed",
    task_id="TASK-001",
    error_type="FileNotFoundError",
    error_message="Cannot find /path/to/file",
    recovery_action="checkpoint_load",
    recovery_checkpoint="ckpt-001-search",
    impact="task_resumable",
    timestamp_utc=datetime.utcnow().isoformat(),
)
```

### File Operation Events

```python
logger.msg(
    "file_operation",
    operation="save_master_todo",
    file_path="/HaiberDyn/data/polaris/master_todo.json",
    operation_status="success",
    bytes_written=1024,
    elapsed_ms=45,
    timestamp_utc=datetime.utcnow().isoformat(),
)
```

## Log File Location & Rotation

**Directory:** `/HaiberDyn/data/polaris/logs/`  
**Filename pattern:** `polaris-{YYYY-MM-DD}.jsonl`  
**Rotation:** Daily at UTC midnight  
**Retention:** 30 days (auto-delete older files)

**Example files:**
```
/HaiberDyn/data/polaris/logs/polaris-2025-12-19.jsonl
/HaiberDyn/data/polaris/logs/polaris-2025-12-20.jsonl
/HaiberDyn/data/polaris/logs/polaris-2025-12-21.jsonl
```

## Querying Logs (jq)

```bash
# All decisions in TASK-001
jq '.[] | select(.task_id=="TASK-001" and .event_type=="decision_point")' \
  /HaiberDyn/data/polaris/logs/polaris-2025-12-19.jsonl

# All failed tasks with recovery actions
jq '.[] | select(.event_type=="task_failed") | {task_id, error_type, recovery_action}' \
  /HaiberDyn/data/polaris/logs/polaris-*.jsonl

# Performance metrics by task type
jq 'group_by(.task_type) | map({
  task_type: .[0].task_type,
  avg_time: (map(.elapsed_seconds) | add / length),
  success_rate: (map(select(.status=="success")) | length / length)
})' /HaiberDyn/data/polaris/logs/polaris-*.jsonl
```

## Validation Checklist

- [ ] No `import logging` (use `structlog` only)
- [ ] No `.log` files created (JSON JSONL only)
- [ ] No `print()` statements mixed with logging
- [ ] All events include `timestamp_utc` in ISO 8601 format
- [ ] No sensitive data logged (API keys, credentials, etc.)
- [ ] Console output separated from JSON logs (only if interactive)
- [ ] All task operations logged before returning
- [ ] Error handling logs error before raising exception
- [ ] Decision points include confidence + reasoning

## Console Output (For Debugging)

Only enable if running in a terminal:

```python
import sys
from structlog.dev import ConsoleRenderer

if sys.stdin.isatty():  # Running in terminal, not piped
    logger = structlog.wrap_logger(
        structlog.PrintLoggerFactory(file=sys.stdout),
        processors=[ConsoleRenderer()],
    )
else:
    # Piped/background - JSON only
    logger = structlog.get_logger()
```

## Why This Matters

1. **Learning Loops:** Substrate agents analyze decision patterns in logs
2. **Observability:** Trace failures to root cause without hunting
3. **Queryability:** jq can extract patterns (not possible with plain text)
4. **Performance:** Tagged events faster than string formatting
5. **Consistency:** Same format everywhere (no surprises for parsing)
6. **Reliability:** Easy to implement log rotation + retention

## Common Mistakes (Don't Do These)

❌ `print(f"Task started: {task_id}")` - Use logger.msg instead  
❌ `logging.info("Something happened")` - Use structlog instead  
❌ `logger.msg("event", data=task_object)` - Task objects aren't JSON serializable  
❌ `logger.msg("event", timestamp=now)` - Use `timestamp_utc` key name  
❌ Creating `/HaiberDyn/logs/polaris.log` - Use `/HaiberDyn/data/polaris/logs/polaris-{YYYY-MM-DD}.jsonl`  
❌ `logger.msg("event")` without timestamp - Always include `timestamp_utc`  

## Questions?

If GPT-4o (or any agent) is unsure about logging format:
1. Check this file
2. Copy the exact pattern shown
3. Don't improvise or use "similar" approaches
4. All logging is specified - use it exactly

This prevents scope creep and keeps the system observable.

