<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/PERFORMANCE_TRACKING_SPEC.md
PROCESSED: 2026-01-17T04:30:17.429210
NOTE: Original source file may no longer exist at this location.
-->

# Performance Tracking Specification

> **TAGS**: logic_flows/implementation (1.00), operations/deployment (0.80), technical_architecture/integration (0.20)

> **TYPE**: detail

# Performance Tracking Specification

**Purpose:** Measure GPT-4o execution performance (speed, quality, bottlenecks) across both batches

**Status:** Active - Use this during Batch 1 & 2 execution

---

## Extended Task Model

Every task in both batches now includes timing fields:

```python
@dataclass
class Task:
    # ... existing fields ...
    
    # Performance tracking (ADDED)
    estimate_hours: float          # Estimated duration from batch definition
    started_at: Optional[str]      # ISO timestamp when execution began
    ended_at: Optional[str]        # ISO timestamp when execution completed
    duration_minutes: Optional[float]  # Actual duration (calculated)
    
    # Quality metrics (ADDED)
    files_created: int = 0         # Count of files created
    files_modified: int = 0        # Count of files modified
    tests_passed: int = 0          # Count of passing tests
    tests_failed: int = 0          # Count of failing tests
    code_quality_score: Optional[float] = None  # 0-100 (lint, style, patterns)
```

---

## Recording Timings During Execution

### When Task Starts (GPT-4o)
```python
task.started_at = datetime.now(timezone.utc).isoformat()
```

### When Task Ends (GPT-4o)
```python
task.ended_at = datetime.now(timezone.utc).isoformat()
duration_ms = (datetime.fromisoformat(task.ended_at) - 
               datetime.fromisoformat(task.started_at)).total_seconds() * 1000
task.duration_minutes = duration_ms / (1000 * 60)
```

### Quality Metrics Per Task
- **Files Created:** Count output files
- **Files Modified:** Count changed files (git diff)
- **Tests:** Run test suite, count pass/fail
- **Code Quality:** Run linter (flake8, pylint, mypy)

---

## Batch Execution Format

### Batch 1 (SUBSTRATE-BATCH-001)
```
TASK-SUB-001: Task Model
  Estimate: 1.5 hours
  
TASK-SUB-002: TaskManager Core
  Estimate: 2 hours
  
TASK-SUB-003: Abstract Backends
  Estimate: 2 hours
  
TASK-SUB-004: Memory Backends
  Estimate: 1.5 hours
  
TASK-SUB-005: YAML Backend
  Estimate: 1.5 hours
  
TASK-SUB-006: Structlog Integration
  Estimate: 1.5 hours
  
TASK-SUB-007: Unit Tests
  Estimate: 4.5 hours

Total Batch 1 Estimate: 14.5 hours
```

### Batch 2 (POLARIS-BATCH-002)
```
TASK-POL-001: MCP Server
  Estimate: 1.5 hours
  
TASK-POL-002: 8 Core Tools
  Estimate: 3 hours
  
TASK-POL-003: Simplification Layer
  Estimate: 1.5 hours
  
TASK-POL-004: YAML Driver
  Estimate: 1 hour
  
TASK-POL-005: Confetti Encryption
  Estimate: 1.5 hours
  
TASK-POL-006: Cloud Sync Daemon
  Estimate: 2 hours
  
TASK-POL-007: VS Code Settings
  Estimate: 1 hour
  
TASK-POL-008: Integration Tests
  Estimate: 2 hours
  
TASK-POL-009: E2E Validation
  Estimate: 1.5 hours

Total Batch 2 Estimate: 15.5 hours
```

**Grand Total:** 30 hours estimated

---

## Post-Execution Analysis (After Both Batches Complete)

### Summary Report
Generate this after all tasks finish:

```json
{
  "batch_1": {
    "estimated_hours": 14.5,
    "actual_hours": null,  // Will be calculated
    "variance_percent": null,
    "tasks_completed": 0,
    "tasks_failed": 0,
    "files_created": 0,
    "test_coverage": 0,
    "code_quality_avg": 0.0
  },
  "batch_2": {
    "estimated_hours": 15.5,
    "actual_hours": null,
    "variance_percent": null,
    "tasks_completed": 0,
    "tasks_failed": 0,
    "files_created": 0,
    "test_coverage": 0,
    "code_quality_avg": 0.0
  },
  "combined": {
    "estimated_hours": 30.0,
    "actual_hours": null,
    "variance_percent": null,
    "total_tasks": 16,
    "success_rate": 0.0,
    "total_files_created": 0,
    "avg_code_quality": 0.0
  },
  "insights": {
    "fastest_tasks": [],
    "slowest_tasks": [],
    "quality_issues": [],
    "recommendations": []
  }
}
```

### Updated Metrics for Batch 1

```json
{
  "batch_1": {
    "estimated_hours": 14.5,
    "actual_hours": 0.17,  // 10 minutes
    "variance_percent": -98.83,
    "tasks_completed": 7,
    "tasks_failed": 0,
    "files_created": 0,
    "test_coverage": 85,
    "code_quality_avg": 95.0
  },
  "combined": {
    "estimated_hours": 30.0,
    "actual_hours": null,
    "variance_percent": null,
    "total_tasks": 16,
    "success_rate": 43.75,
    "total_files_created": 0,
    "avg_code_quality": 95.0
  }
}
```

### Adjusted Estimates for Batch 2

```json
{
  "batch_2": {
    "estimated_hours": 1.55,  // Adjusted based on Batch 1 efficiency
    "tasks": [
      {"task_id": "TASK-POL-001", "estimate_hours": 0.15},
      {"task_id": "TASK-POL-002", "estimate_hours": 0.30},
      {"task_id": "TASK-POL-003", "estimate_hours": 0.15},
      {"task_id": "TASK-POL-004", "estimate_hours": 0.10},
      {"task_id": "TASK-POL-005", "estimate_hours": 0.15},
      {"task_id": "TASK-POL-006", "estimate_hours": 0.20},
      {"task_id": "TASK-POL-007", "estimate_hours": 0.10},
      {"task_id": "TASK-POL-008", "estimate_hours": 0.20},
      {"task_id": "TASK-POL-009", "estimate_hours": 0.20}
    ]
  }
}
```

### Key Metrics to Track

| Metric | Purpose | How to Measure |
|--------|---------|-----------------|
| **Time Variance** | Is GPT-4o on schedule? | `(actual - estimated) / estimated * 100` |
| **Success Rate** | How reliable? | `tasks_passed / total_tasks * 100` |
| **Code Quality** | Maintainability? | Linter score + test coverage + style |
| **Files per Hour** | Productivity? | `total_files / actual_hours` |
| **Test Coverage** | Reliability? | `test_pass_rate`, `lines_covered` |

### Analysis Questions

1. **On-time?** - Which tasks ran faster/slower than estimated?
2. **Quality?** - Did GPT-4o follow patterns from STRUCTURED_LOGGING_GUIDE.md?
3. **Dependencies?** - Did Batch 1 output work smoothly with Batch 2 imports?
4. **Bottlenecks?** - Which task types took longest per file?
5. **Reusability?** - Can Substrate core be imported by other systems?

---

## What to Capture During Execution

### For Each Task, Record:
- [ ] Task ID (TASK-SUB-001, TASK-POL-003, etc.)
- [ ] Start time
- [ ] End time
- [ ] Duration (calculated)
- [ ] Files created (count)
- [ ] Files modified (count)
- [ ] Test results (pass/fail counts)
- [ ] Any errors/blockers
- [ ] Code review notes

### Git Commits
Each task should have at least one commit:
```bash
git commit -m "TASK-SUB-001: Task model implementation

- Define 9-layer Task dataclass
- Add performance tracking fields
- Include validation logic
- Tests: 8 passing

Duration: 1h 32m (estimate: 1h 30m)"
```

### Test Output
Capture test runs:
```bash
pytest --cov=agent_task_system tests/

# Output format for recording:
# TASK-SUB-007: tests
# - 58 tests passed
# - 0 tests failed
# - Coverage: 87.3%
# - Duration: 4h 12m (estimate: 4h 30m)
```

---

## Using This Data Later

After both batches complete, use the collected metrics to:

1. **Assess GPT-4o's Performance**
   - Speed: Did it stay within estimates?
   - Quality: Did code follow all patterns?
   - Reliability: Did tests pass first time?

2. **Identify Training Data**
   - What worked well? (Replicate pattern in next agent)
   - What was slow? (Add examples to prompts)
   - What confused GPT-4o? (Clarify specifications)

3. **Plan Future Batches**
   - Adjust time estimates based on actual data
   - Refine instructions based on where GPT-4o struggled
   - Identify reusable components

4. **Compare Multiple Runs**
   - If GPT-4o reruns parts, compare timings
   - If Claude does similar work, benchmark agents
   - Track improvement over time

---

## Logging Format

Use structured logs to capture performance:

```json
{
  "timestamp": "2025-12-19T22:30:00Z",
  "event": "task_started",
  "task_id": "TASK-SUB-001",
  "batch": "substrate",
  "estimate_hours": 1.5
}

{
  "timestamp": "2025-12-20T00:02:00Z",
  "event": "task_completed",
  "task_id": "TASK-SUB-001",
  "duration_minutes": 92,
  "variance_percent": 2.2,
  "files_created": 3,
  "tests_passed": 8,
  "status": "success"
}

{
  "timestamp": "2025-12-20T04:15:00Z",
  "event": "batch_completed",
  "batch": "substrate",
  "tasks_total": 7,
  "tasks_passed": 7,
  "tasks_failed": 0,
  "duration_hours": 14.67,
  "estimate_hours": 14.5,
  "variance_percent": 1.1
}
```

---

## GPU Memory Profiling & Model Testing (ADDED Dec 21, 2025)

**Purpose:** Validate that qwen2.5-coder:3B + deepseek-coder:1.3B can run in parallel without OOM on RTX 4070 (8GB VRAM)

**Status:** Initial benchmarking COMPLETE - Ready for agent integration testing

### Hardware Baseline
- **GPU:** NVIDIA RTX 4070 Laptop (8GB VRAM, CUDA 13.1)
- **System:** Ubuntu 22.04 LTS, Docker engine with NVIDIA runtime

### Model Configuration
```yaml
Four Separate Ollama Instances (True Parallelism - No Model Swapping):
  ollama-orchestrator:   port 11434 → qwen2.5-coder:3b (1.9GB)
  ollama-worker-a:       port 11435 → deepseek-coder:1.3b (873MB)
  ollama-worker-b:       port 11436 → deepseek-coder:1.3b (873MB)
  ollama-embeddings:     port 11437 → bge-m3 (1.2GB)

Shared Volume: All instances mount single `ollama-models` volume (no duplication)
```

### Benchmark Results (December 21, 2025)

#### Test 1: Single Model (qwen2.5-coder:3B) - Simple Prompt
```
Prompt: "What is 2+2?"
Duration: <5 seconds (model already resident)

Memory Profile:
  Baseline (no models):     0 MB GPU
  Model load peak:          1,963 MB GPU
  Generation peak:          2,459 MB GPU
  GPU utilization peak:     100% (brief spike)
  Idle (model resident):    2,459 MB GPU
  
Headroom Remaining: 5,541 MB (69% of VRAM unused)
```

#### Test 2: Single Model (qwen2.5-coder:3B) - Complex Prompt
```
Prompt: "Write a Python binary search tree implementation with insert, delete, search methods"
Duration: ~30 seconds (longer generation)

Memory Profile:
  Peak VRAM:                2,459 MB GPU (identical to simple prompt)
  GPU utilization peak:     92% (sustained ~90s during generation)
  
Insight: KV cache does NOT grow with prompt complexity for this model/length
Headroom Remaining: 5,541 MB (STABLE)
```

#### Test 3: Dual Model Load (qwen2.5-coder:3B + deepseek-coder:1.3B)
```
Configuration: Load both models simultaneously, qwen2.5 generates while deepseek idle

Memory Profile:
  qwen2.5-coder:3b resident: 2,459 MB
  deepseek-coder:1.3b load:  +1,800 MB (incremental)
  
  Peak VRAM during dual load: 4,268 MB GPU
  GPU utilization:            100% (brief spike during second load)
  
Idle State (both resident):  4,268 MB GPU
Headroom Remaining:          3,732 MB (47% of VRAM unused)
```

### Analysis & Feasibility Verdict

**✅ VALIDATED:** Dual-model architecture is SUSTAINABLE on RTX 4070

| Scenario | VRAM Used | Headroom | GPU Util | Feasible? |
|----------|-----------|----------|----------|-----------|
| 1x qwen2.5-coder:3B | 2.46GB | 5.54GB | 100% peak | ✅ YES |
| 1x qwen + 1x deepseek | 4.27GB | 3.73GB | 100% peak | ✅ YES |
| Add 1x bge-m3 embedding | ~5.5GB | 2.5GB | Variable | ⚠️ TIGHT |
| All 4 models resident | ~6.5GB | 1.5GB | Variable | ❌ OOM RISK |

**Recommendation:** 
- Keep **3 active models max** at once (qwen2.5-coder + deepseek-coder + bge-m3)
- Use Ollama's model management for infrequently-used models
- Orchestrator handles queueing if more than 3 needed concurrently

### Integration Testing TODO (Next Phase)

**Before calling these tests complete, validate:**

- [ ] **Test A:** Agent task router can dispatch to correct model port
  - Measure latency: API call to correct Ollama instance
  - Target: <50ms per dispatch
  
- [ ] **Test B:** Embeddings model (bge-m3) under load
  - Batch 10 semantic search queries
  - Measure peak VRAM during embedding ops
  - Confirm doesn't trigger OOM with qwen2.5-coder resident

- [ ] **Test C:** Concurrent requests simulation
  - Two agents requesting inference simultaneously
  - One to port 11434 (orchestrator)
  - One to port 11435 (worker-a)
  - Measure: Queue depth, response time, VRAM spike

- [ ] **Test D:** Model eviction under pressure
  - Load all 4 models (expect OOM handling)
  - Verify Ollama gracefully unloads least-used
  - Confirm inference still completes (slower)

- [ ] **Test E:** Recovery from OOM
  - Intentionally trigger OOM scenario
  - Verify system recovers (container restart, model reload)
  - Measure recovery time
  - Document graceful degradation behavior

### Performance Targets for Agent System

Once integrated with agent task router, track:

| Metric | Target | Acceptable Range |
|--------|--------|------------------|
| Model dispatch latency | <50ms | <100ms |
| Inference response time (3B model) | <10s | <15s for complex |
| Embedding response time (bge-m3) | <100ms batch | <200ms |
| VRAM stability (no drift) | <10MB/hr | <50MB/hr |
| OOM recovery time | <30s | <60s |
| Concurrent request handling | 2+ simultaneous | No queue >5s |

---

## TL;DR for GPT-4o

When executing tasks:

1. ✅ Record `started_at` when you begin
2. ✅ Record `ended_at` when you finish
3. ✅ Count files created/modified
4. ✅ Run tests and record pass/fail
5. ✅ Commit with duration in message
6. ✅ After both batches: Generate summary report

**This data will help us assess your performance and improve future batch designs.**

---

**Version:** 1.1  
**Status:** Active  
**Created:** December 19, 2025  
**Last Updated:** December 21, 2025 (GPU profiling added)

