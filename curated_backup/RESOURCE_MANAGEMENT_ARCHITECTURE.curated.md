<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/echo_docs/RESOURCE_MANAGEMENT_ARCHITECTURE.md
PROCESSED: 2026-01-17T04:30:17.086472
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.30), security/governance (0.20)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo Resource Management Architecture

## System Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     ECHO ORCHESTRATOR                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │            AUTONOMY LOOP (60 second interval)            │   │
│  ├─────────────────────────────────────────────────────────┤   │
│  │                                                          │   │
│  │  Every 10 seconds:                                      │   │
│  │  ┌────────────────────────────────────┐                │   │
│  │  │ ResourceMonitor.run_check()        │                │   │
│  │  │  1. Clean stale agents             │                │   │
│  │  │  2. Adjust CPU throttle level      │                │   │
│  │  │  3. Check circuit breaker status   │                │   │
│  │  └────────────────────────────────────┘                │   │
│  │                                                          │   │
│  │  Before spawning new agent:                            │   │
│  │  ┌────────────────────────────────────┐                │   │
│  │  │ check_resource_constraints()       │                │   │
│  │  │  ✓ Check circuit breaker           │                │   │
│  │  │  ✓ Check max concurrent limit      │                │   │
│  │  │  ✓ Check memory per agent          │                │   │
│  │  │  ✓ Check fleet memory available    │                │   │
│  │  │  ✓ Check system resources          │                │   │
│  │  └────────────────────────────────────┘                │   │
│  │                                                          │   │
│  │  Continue with task execution...                        │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
                            │
                            │
        ┌───────────────────┴───────────────────┐
        │                                       │
        ▼                                       ▼
┌───────────────────┐               ┌────────────────────┐
│ RESOURCE MANAGER  │               │  AGENT PROCESSES   │
├───────────────────┤               ├────────────────────┤
│                   │               │                    │
│ ✓ Track usage     │◄──report──────┤ worker-1: 256MB    │
│ ✓ Enforce limits  │   resources   │ worker-2: 300MB    │
│ ✓ Manage quotas   │               │ worker-3: 250MB    │
│ ✓ Throttle CPU    │               │                    │
│ ✓ Circuit breaker │               │ Total: 806MB       │
│                   │               │ Limit: 1024MB      │
└───────────────────┘               └────────────────────┘
        │
        │ enforce constraints
        │
        ▼
    QUOTAS:
    ┌──────────────────┐
    │ HaiberDyn        │
    │ - Max concurrent │
    │   agents: 3      │
    │ - Max memory:    │
    │   1024MB fleet   │
    │   256MB per      │
    │ - Max CPU: 80%   │
    └──────────────────┘
```

---

## Constraint Checking Flow

```
User/App: "Spawn worker-4"
    │
    ▼
echo.check_resource_constraints(required_memory_mb=256)
    │
    ├─► Check 1: Circuit Breaker Active?
    │       YES → "Circuit breaker active - retry in 10s"
    │       NO  → Continue
    │
    ├─► Check 2: Max Concurrent Agents?
    │       3 running, max 3, trying to spawn 4th
    │       EXCEEDED → "Max concurrent agents (3) already running"
    │       OK → Continue
    │
    ├─► Check 3: Max Memory Per Agent?
    │       256MB required, quota 256MB
    │       OK → Continue
    │
    ├─► Check 4: Fleet Memory Available?
    │       1024MB limit, 806MB used, need 256MB
    │       218MB available (enough)
    │       OK → Continue
    │
    ├─► Check 5: System Resources?
    │       CPU 45%, Memory 70% → HEALTHY status
    │       OK → Continue
    │
    ▼
✅ ALLOWED: "OK"
Spawn worker-4
```

---

## Resource Status Transitions

```
                    HEALTHY
                  (< 60% used)
                      │
        ┌─────────────┼─────────────┐
        │                           │
    System load                  User spawns
    continues...                  agent
        │                           │
        ▼                           ▼
    CAUTION                    CAUTION
  (60-80% used)              (60-80% used)
        │                       │
    CPU high                 Limit check
    Memory builds             still OK
        │                       │
        ▼                       ▼
    WARNING                  WARNING
  (80-90% used)             (80-90% used)
        │                       │
   Throttle to              Block new
   60% CPU                  spawns
        │                       │
        ▼                       ▼
    CRITICAL                CRITICAL
   (> 90% used)            (> 90% used)
        │                       │
   CPU at 40%               Circuit
   Agents paused            breaker
        │                       │
        └─────────────┬─────────┘
                      │
              Wait 60 seconds
              (System recovers)
                      │
                      ▼
                  RESET TO
                  HEALTHY
```

---

## Resource Tracking (Per-Agent)

```
Agent "worker-1" lifecycle:

┌─────────────────────────────────────────────────┐
│ Agent Spawned                                    │
│ Register: resource_manager.register_agent()      │
│ ├─ agent_id: "worker-1"                        │
│ ├─ start_time: 1702777800.123                  │
│ └─ AgentResourceUsage created                  │
└─────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────┐
│ Agent Running                                    │
│ Report resources (from worker-1):               │
│ └─ report_agent_resources(                      │
│      agent_id="worker-1",                       │
│      memory_mb=245.3,                           │
│      cpu_percent=42.8,                          │
│      task_count=3                               │
│    )                                            │
│ ├─ Updates: memory_mb, cpu_percent, task_count │
│ ├─ Updates: last_update timestamp              │
│ └─ No update for 5+ min → marked stale         │
└─────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────┐
│ Agent Finishes                                   │
│ Unregister: resource_manager.unregister_agent() │
│ ├─ Removes from tracking                        │
│ ├─ Frees 256MB immediately                      │
│ ├─ Can now spawn another agent                  │
│ └─ Logs: "Unregistered worker-1"                │
└─────────────────────────────────────────────────┘
```

---

## Resource Audit Report (Snapshot)

```
timestamp: 2025-12-16T10:30:45.123456

circuit_breaker:
  active: False
  triggered_at: None
  duration_seconds: 60

throttle_level: LIGHT

system:
  status: caution                    ← 60-80% usage
  total_memory_mb: 806.5
  system_cpu_percent: 65.2
  timestamp: 2025-12-16T10:30:45

businesses:
  haiberdyn:
    active_agents: 3                 ← Currently 3 of 3 max
    max_concurrent: 3
    total_memory_mb: 806.5           ← Using 806.5MB
    max_memory_mb: 1024              ← Out of 1024MB quota
    memory_percent: 78.7%            ← 78.7% of quota
    total_cpu_percent: 124.3         ← Sum of all agents
    agents:
      worker-1:
        memory_mb: 245.3
        cpu_percent: 42.8
        uptime_seconds: 3847
        task_count: 3
        last_update: 2025-12-16T10:30:42
      
      worker-2:
        memory_mb: 312.1
        cpu_percent: 38.9
        uptime_seconds: 2156
        task_count: 2
        last_update: 2025-12-16T10:30:43
      
      worker-3:
        memory_mb: 249.1
        cpu_percent: 42.6
        uptime_seconds: 1203
        task_count: 4
        last_update: 2025-12-16T10:30:44
```

---

## CPU Throttling Levels

```
System Load          Throttle Level    Max CPU    Effect
─────────────────────────────────────────────────────────
< 60%       ────►    NONE              100%       Full power
                                       ▓▓▓▓▓▓▓▓▓▓

60-80%      ────►    LIGHT             80%        Slightly restricted
                                       ▓▓▓▓▓▓▓▓░░

80-90%      ────►    MODERATE          60%        Moderately throttled
                                       ▓▓▓▓▓▓░░░░

> 90%       ────►    HEAVY             40%        Severely throttled
                                       ▓▓▓▓░░░░░░

CRITICAL    ────►    PAUSED            0%         Agents paused
                                       ░░░░░░░░░░ (circuit breaker)
```

---

## Conflict Resolution Priority

When multiple constraints conflict:

```
Priority 1: SAFETY (Circuit Breaker)
   If system critical → BLOCK all new spawns
   └─ "System critical: CPU 95%, Memory 92%"

Priority 2: HARD LIMITS (Quotas)
   If any hard limit violated → BLOCK
   ├─ Max concurrent agents reached
   ├─ Memory per agent exceeded
   ├─ Fleet memory exhausted
   └─ Examples: "Max concurrent agents...", "Insufficient memory..."

Priority 3: SOFT LIMITS (Throttle)
   If system is caution/warning → ALLOW but throttle
   ├─ CPU reduced to 80%, 60%, or 40%
   └─ Agent spawns succeed but runs slower

Priority 4: MONITORING (Alerts)
   If system is healthy but trending up → MONITOR
   └─ Log warnings, track trends, prepare for action
```

---

## Integration: Full System Stack

```
┌─────────────────────────────────────────────────────────────┐
│                      ECHO ORCHESTRATOR                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Layer 1: AUTONOMY (Self-healing individual agents)         │
│  └─ Context Window Monitor (refresh when full)              │
│  └─ Consistency Checker (sanity questions)                  │
│  └─ External Verifier (independent auditor)                 │
│                                                              │
│  Layer 2: SYSTEMIC GOVERNANCE (Fleet-level patterns)        │
│  └─ Psychologist Agent (analyzes failure patterns)          │
│  └─ Consensus Pair (two evaluators vote)                    │
│  └─ Fleet Health Analysis (trends, recommendations)         │
│                                                              │
│  Layer 3: RESOURCE MANAGEMENT (Prevent overload)           │
│  ├─ Resource Manager (enforce constraints)                  │
│  ├─ Resource Monitor (periodic checks)                      │
│  ├─ CPU Throttling (automatic based on load)               │
│  ├─ Circuit Breaker (emergency pause)                       │
│  └─ Stale Cleanup (reclaim orphaned resources)             │
│                                                              │
│  Layer 4: TOOL MANAGEMENT (Capabilities & Authorization)   │
│  └─ Tool Shed (tool checkout/checkin)                       │
│  └─ Permission Tokens (who can use what)                    │
│  └─ Hung Agent Detection (reclaim tools)                    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
        │                │                 │
        ▼                ▼                 ▼
   AGENTS          TOOLS                 MEMORY
   ────────────    ─────────             ──────────
   • Healthy       • Authorized          • Persistent
   • Monitored     • Tracked             • Indexed
   • Governed      • Audited             • Searchable
   • Throttled     • Revoked             • Secured


<!-- BLOCK_SEPARATOR -->

# Integration: Full System Stack

> **TAGS**: logic_flows/implementation (1.00), operations/governance (0.70), memory/requirements (0.30)

> **TYPE**: detail

```

---

## Event Timeline: Cascade Prevention

```
T=0s:   System healthy (45% CPU, 60% memory)
        3 agents running at 100% CPU each
        
T=10s:  New workload arrives
        System rises to 70% CPU, 75% memory
        Status: CAUTION
        Action: Throttle to 80% CPU per agent

T=15s:  Second workload arrives
        User tries to spawn 4th agent
        Memory would go to 1024MB (100% of quota)
        Status: WARNING
        Action: BLOCK - "Insufficient fleet memory"

T=20s:  One agent completes (freed 256MB)
        System drops to 50% CPU, 60% memory
        Status: CAUTION → HEALTHY
        Throttle reset to 100% CPU

T=25s:  Try spawning 4th agent again
        Now have 256MB available
        Status: HEALTHY
        Action: ✓ ALLOW - spawn succeeds

T=60s:  All 4 agents running
        System at 80% CPU (approaching WARNING)
        New task arrives (would spawn 5th)
        Status: WARNING
        Action: BLOCK - "Max concurrent agents"
        
T=90s:  One agent finishes
        System drops to 60% CPU, 70% memory
        Status: CAUTION
        Slot freed for 5th agent
```

---

## Laptop Protection Strategy

```
WITHOUT Resource Manager:
  ┌──────────────────────────────┐
  │ Spawn 10 agents              │
  │ Each: 256MB + Ollama 5GB     │
  │ Total: 10GB+ demand          │
  │ Laptop: 8GB available        │
  │ Result: ❌ CRASH             │
  │         Disk swapping        │
  │         Kernel OOM killer    │
  │         Lost work             │
  └──────────────────────────────┘

WITH Resource Manager:
  ┌──────────────────────────────┐
  │ Spawn 10 agent requests      │
  │ Resource Mgr enforces:       │
  │ - Max 3 concurrent spawned   │
  │ - Max 1024MB fleet memory    │
  │ - Max 256MB per agent        │
  │ - CPU throttled at 80%       │
  │                              │
  │ Result: ✅ SUCCESS           │
  │ Agents 1-3 run               │
  │ Agents 4-10 queue/blocked    │
  │ Laptop: responsive, stable   │
  │ No crashes, controlled load  │
  └──────────────────────────────┘
```

---

## Performance Characteristics

```
Operation                Time        CPU Impact   Memory
──────────────────────────────────────────────────────────
Register agent          < 1ms       negligible   500 bytes
Unregister agent        < 1ms       negligible   0 bytes (freed)
Update resources        < 1ms       negligible   0 bytes (in-place)
Can spawn check         2-5ms       negligible   ~100 bytes
Resource audit          10-20ms     minimal      ~1KB (temp)
Stale cleanup           5-10ms      minimal      0 bytes
Throttle adjustment     1-2ms       negligible   0 bytes

Per iteration (60s):
- Resource check: ~5ms every 10s = ~30ms per 60s
- Resource overhead: < 1% of CPU time
- Memory overhead: < 1MB for 50 agents

System impact: NEGLIGIBLE
```

---

## Summary

✅ **Prevents laptop overload** with hard limits  
✅ **Prevents cascading failures** with circuit breaker  
✅ **Prevents performance degradation** with CPU throttling  
✅ **Prevents orphaned resource** with stale cleanup  
✅ **Provides visibility** with comprehensive auditing  
✅ **Works automatically** with zero configuration  
✅ **Integrates seamlessly** with existing systems  
✅ **Has minimal overhead** (<1% CPU, <1MB memory)  

**Result**: Your laptop remains stable, responsive, and under control. 🛡️

