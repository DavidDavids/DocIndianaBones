<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/FULL_SYSTEM_PROFILING_PLAN.md
PROCESSED: 2026-01-17T04:30:17.414552
NOTE: Original source file may no longer exist at this location.
-->

# Comprehensive System-Wide Performance & Stability Assessment Plan

> **TAGS**: technical_architecture/architecture (1.00), memory/requirements (0.80), operations/implementation (0.70)

> **TYPE**: ambiguous

# Comprehensive System-Wide Performance & Stability Assessment Plan

**Status:** CRITICAL - Full system profiling needed before proceeding  
**Scope:** All containers, services, and components  
**Objective:** Identify and fix memory leaks and runaway processes across entire system

---

## Current System Architecture

### Containers (from compose.yml)
1. **traefik** - Reverse proxy/gateway
2. **polaris-mcp** - VS Code integration
3. **agent-task-router** - Task routing and coordination
4. **substrate-memory** - Memory service
5. **open-webui** - Web UI (if running)
6. **ollama** - LLM service (if running)

### Substrate Components (Python)
1. **ToolShed** - Tool definitions and management
2. **agent_task_system** - Task management
3. **Memory** - Memory service backend
4. **Polaris** - MCP hybrid server

### Known Issues from Phase 1
- System crashes with 20+ minute shutdown time
- Runaway process consuming resources
- Memory leaks during operation
- High CPU during initialization

---

## Profiling Scope - INCOMPLETE

### ✅ Completed (Phase 2.1)
- 3 Python modules in ToolShed only:
  - tools.py
  - approval.py
  - architecture.py

### ❌ NOT YET PROFILED (CRITICAL GAPS)
- [ ] Docker containers resource usage
- [ ] Memory service (substrate-memory)
- [ ] Agent task router service
- [ ] All other Substrate components
- [ ] System-wide memory leak detection
- [ ] Container orchestration overhead
- [ ] Database/file system load
- [ ] Network I/O patterns
- [ ] Disk usage growth over time
- [ ] Process tree analysis

---

## Full System Profiling Plan

### Phase A: Container Resource Monitoring

**Tool:** Docker stats + custom monitoring

```bash
# Monitor all running containers
docker stats --no-stream

# Capture baseline for each service
docker exec <container> free -h  # Memory
docker exec <container> ps aux   # Process list
docker exec <container> df -h    # Disk usage
```

**Metrics to Capture:**
- Memory usage (RSS, VSZ, peak)
- CPU usage over time
- Disk I/O operations
- Network throughput
- Container startup time
- Container shutdown time (critical for 20+ min issue)

### Phase B: Memory Leak Detection

**Approach 1: Valgrind (for native processes)**
```bash
docker run --cap-add SYS_PTRACE -it \
  valgrind --leak-check=full --show-leak-kinds=all \
  --track-origins=yes <container> <command>
```

**Approach 2: Python Memory Profiler**
```python
# Add to services
from memory_profiler import profile

@profile
def critical_function():
    # Monitor this function
    pass
```

**Approach 3: Long-running Process Analysis**
- Run containers for extended periods (1hr+)
- Monitor memory growth pattern
- Detect linear vs exponential growth
- Identify memory leak candidates

### Phase C: Runaway Process Detection

**Tool:** Process monitoring script

```python
# Monitor process tree
import psutil

def detect_runaway_processes():
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        if proc.info['cpu_percent'] > 50 or proc.info['memory_percent'] > 20:
            # Runaway process detected
            analyze_process_tree(proc.pid)
```

**Analysis:**
- CPU usage patterns
- Memory growth rate
- Thread/file descriptor count
- I/O operations
- Lock contention

### Phase D: System-Wide Load Testing

**Test Scenarios:**

1. **Idle Baseline** (30 min)
   - All containers running, no operations
   - Measure baseline memory/CPU
   - Check for background processes

2. **Normal Operations** (1 hour)
   - Typical workload simulation
   - Monitor steady-state metrics
   - Detect memory creep

3. **High Load** (30 min)
   - Peak workload scenario
   - Measure resource utilization
   - Identify bottlenecks
   - Check for runaway processes

4. **Stress Test** (15 min)
   - Rapid task creation
   - Concurrent requests
   - Identify breaking point

5. **Graceful Shutdown** (monitoring critical)
   - Trigger shutdown sequence
   - Time shutdown duration
   - Monitor resource cleanup
   - Identify zombie processes

---

## Specific Investigation Areas

### 1. The 20+ Minute Shutdown Issue

**Hypothesis:** Resource cleanup deadlock or inefficient shutdown

**Investigation:**
```bash
# Monitor shutdown process
time docker-compose down

# Check for zombie processes
ps aux | grep defunct

# Monitor system resources during shutdown
while true; do free -h; sleep 1; done

# Check for file descriptor leaks
lsof | wc -l  # increasing number = leak
```

**Potential Causes:**
- [ ] Hanging database connections
- [ ] Unclosed file handles
- [ ] Thread deadlocks
- [ ] Blocking I/O operations
- [ ] Signal handling issues
- [ ] Container layer cleanup

### 2. Memory Leak Patterns

**Container-Level Leaks:**
- Monitor `/proc/<pid>/smaps` for memory growth
- Check for memory-mapped file accumulation
- Verify cgroup memory limits

**Application-Level Leaks:**
- Track object allocation over time
- Monitor circular references
- Identify unclosed resources (files, sockets, connections)

### 3. Runaway Process Root Cause

**Investigation Tree:**
```
Is process consuming CPU or Memory?
  ├─ High CPU:
  │   ├─ Infinite loop? (check code)
  │   ├─ Lock contention? (thread analysis)
  │   └─ Inefficient algorithm? (profiling)
  └─ High Memory:
      ├─ Memory leak? (valgrind/profiler)
      ├─ Cache explosion? (data structure analysis)
      └─ Resource accumulation? (handle counting)
```

---

## Tools to Install

```bash
# Container monitoring
pip install docker psutil

# Memory profiling
pip install memory-profiler tracemalloc-ng

# System analysis
apt-get install valgrind ltrace strace htop iotop

# Python profiling
pip install py-spy flamegraph
```

---

## Instrumentation to Add

### 1. Container Health Checks
```python
@app.get("/health/extended")
async def extended_health():
    return {
        "status": "healthy",
        "memory_mb": get_memory_usage(),
        "memory_growth_mb_per_hour": calculate_growth_rate(),
        "open_connections": count_open_connections(),
        "open_files": count_open_files(),
        "thread_count": get_thread_count(),
        "request_count": get_request_count(),
    }
```

### 2. Graceful Shutdown Logging
```python
async def shutdown_event():
    logger.info("Starting shutdown sequence")
    logger.info(f"Active connections: {count_active()}")
    logger.info(f"Pending operations: {count_pending()}")
    
    # Monitor cleanup
    start_time = time.time()
    await cleanup_resources()
    elapsed = time.time() - start_time
    logger.info(f"Shutdown completed in {elapsed:.2f} seconds")
```

### 3. Resource Tracking
```python
class ResourceTracker:
    def __init__(self):
        self.start_memory = get_memory_usage()
        self.start_time = time.time()
    
    def report(self):
        current_memory = get_memory_usage()
        elapsed = time.time() - self.start_time
        growth = current_memory - self.start_memory
        growth_rate = growth / elapsed if elapsed > 0 else 0
        
        logger.warning(
            f"Memory growth: {growth:.1f} MB "
            f"({growth_rate:.2f} MB/sec)"
        )
```

---

## Validation Criteria

Before proceeding to Phase 2.2:

- [ ] All containers profiled for baseline metrics
- [ ] No memory leaks detected in 1-hour sustained test
- [ ] Shutdown completes in < 60 seconds (vs 20+ minutes)
- [ ] CPU usage remains < 50% during idle
- [ ] Memory growth rate < 1 MB/minute during normal operations
- [ ] No runaway processes detected
- [ ] Graceful degradation under high load
- [ ] All resources properly cleaned up on shutdown
- [ ] No zombie processes remaining after shutdown

---

## Timeline Adjustment

**Previous Estimate:** Phase 2.1 complete, move to 2.2  
**New Reality:** Phase 2.1 incomplete - need full system profiling

**Recommended Approach:**
1. Create comprehensive monitoring stack (2-3 hours)
2. Run baseline tests (2-3 hours)
3. Analyze results and identify issues (1-2 hours)
4. Fix identified problems (varies)
5. Validate fixes with repeat testing (1-2 hours)

**Estimated Total:** 7-12 additional hours before Phase 2.2

---

## Decision Point

⚠️ **Should we proceed to Phase 2.2 or address full system stability first?**

**Arguments for proceeding with 2.2:**
- Phase 2.1 identified and fixed some issues
- Storage layer may help with stability
- Can profile in parallel with storage work

**Arguments for full profiling first:**
- Cannot build reliable storage on unstable foundation
- Shutdown time issue is critical blocker
- Potential for data loss if crashes continue
- Would be inefficient to build features on unstable system

**Recommendation:** Complete full system profiling and stability assessment before Phase 2.2

---

## Next Steps

If approved to continue with full profiling:

1. **Create system-wide monitoring script** (100-150 lines)
   - Container stats collection
   - Memory leak detection
   - Process monitoring
   - Shutdown duration tracking

2. **Instrument each service** for extended health checks
   - Memory growth tracking
   - Connection counting
   - Resource accounting

3. **Run baseline test suite** (4-6 hours)
   - Idle baseline
   - Normal operations
   - High load scenario
   - Shutdown analysis

4. **Analyze results** and create bug reports for each issue found

5. **Implement fixes** (depends on findings)

6. **Re-test** to validate improvements

---

**Current Status:** Phase 2.1 identified bottlenecks in 3 modules.  
**Action Required:** Expand profiling to entire system before proceeding.

