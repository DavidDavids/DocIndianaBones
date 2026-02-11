<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/echo_docs/RESOURCE_MANAGEMENT_GUIDE.md
PROCESSED: 2026-01-17T04:30:17.086684
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), security/governance (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo Fleet Resource Management

**Purpose**: Prevent your laptop from getting crushed by limiting concurrent agents, memory usage, and CPU throttling.

**Status**: ✅ Complete and integrated into Echo

---

## The Problem

When you run 10 agents simultaneously, each using 256MB of RAM, you're suddenly at 2.5GB. Add Ollama models (which can be 5-10GB), and your laptop becomes a furnace.

**Solution**: Resource Manager enforces hard constraints on:
1. **Max concurrent agents per business** (default: 3 for HaiberDyn, 2 for Labs)
2. **Max memory per agent** (default: 256MB)
3. **Max total fleet memory** (default: 1024MB)
4. **CPU throttling** when system overloads
5. **Automatic circuit breaker** to pause agents if critical

---

## Constraint Types

### 1. Concurrent Agent Limit

```python
# Default quotas
HaiberDyn:
  - Max 3 agents running simultaneously
  - Max 1024MB total memory
  - Max 256MB per agent

Labs:
  - Max 2 agents running simultaneously
  - Max 512MB total memory
  - Max 128MB per agent
```

**Behavior**:
- If 3 HaiberDyn agents running, 4th is BLOCKED
- Returns: "Max concurrent agents (3) already running for haiberdyn"
- User must wait for one to complete before spawning another

### 2. Memory Constraints

```python
# Per-agent limit
if agent_memory > quota.max_memory_per_agent_mb:
    return False, "Agent requires 512MB, quota is 256MB"

# Fleet-wide limit
available = quota.max_total_memory_mb - current_total
if required > available:
    return False, f"Insufficient fleet memory: need 256MB, available {available}MB"
```

**Example**:
- HaiberDyn quota: 1024MB total
- Agent 1: 300MB
- Agent 2: 250MB
- Agent 3: 300MB
- Total: 850MB
- New agent needs 256MB: ✅ OK (150MB left)
- New agent needs 500MB: ❌ BLOCKED (only 174MB available)

### 3. CPU Throttling

```python
Resource Status → Throttle Level
───────────────────────────────
HEALTHY (< 60%)     →  ThrottleLevel.NONE        (100% CPU)
CAUTION (60-80%)    →  ThrottleLevel.LIGHT       (80% CPU)
WARNING (80-90%)    →  ThrottleLevel.MODERATE    (60% CPU)
CRITICAL (> 90%)    →  ThrottleLevel.HEAVY       (40% CPU)
```

**How it works**:
- System monitors CPU and memory every 5-10 seconds
- When system load increases, agents are throttled
- High-priority tasks get reserved CPU time
- Low-priority tasks get less CPU

### 4. Circuit Breaker

```
Trigger: System in CRITICAL state (>90% CPU or memory)
Action:  Immediately pause new agent spawn attempts
Duration: 60 seconds
Purpose: Give system time to recover before restarting
Recovery: Auto-reset when duration expires
```

**Example timeline**:
```
T=00s: Agent 5 tries to spawn, system at 92% memory
T=00s: Circuit breaker activates (triggered_at = now)
T=00s: Agent 5 gets: "Circuit breaker active - retry in 10s"
T=10s: Agent 5 retries: Still blocked (only 50s left)
T=30s: System drops to 85% (under control now)
T=60s: Circuit breaker auto-resets
T=61s: Agent 5 retries: ✅ Allowed (system back to CAUTION)
```

---

## How To Use

### Check If You Can Spawn an Agent

```python
from echo import EchoAutonomousAgent

echo = EchoAutonomousAgent()

# Check constraints before spawning
can_spawn, reason = echo.check_resource_constraints(
    required_memory_mb=256
)

if can_spawn:
    print("Spawning agent...")
    spawn_new_agent()
else:
    print(f"Cannot spawn: {reason}")
    # Reason might be:
    # - "Max concurrent agents (3) already running for haiberdyn"
    # - "Insufficient fleet memory: need 256MB, available 50MB"
    # - "Circuit breaker active - system overloaded, retry in 10s"
    # - "System critical: CPU 95%, Memory 92%"
```

### Report Agent Resource Usage

```python
# When agent reports its usage
echo.report_agent_resources(
    agent_id="worker-1",
    memory_mb=245.3,          # How much RAM it's using
    cpu_percent=45.2,         # CPU usage
    task_count=3              # How many tasks assigned
)
```

### Get Current Resource Status

```python
# Get real-time status for your business
status = echo.get_resource_status()

print(status)
# Output:
# {
#   'timestamp': '2025-12-16T10:30:45.123',
#   'circuit_breaker_active': False,
#   'throttle_level': 'LIGHT',
#   'system': {
#     'status': 'caution',
#     'total_memory_mb': 850.5,
#     'system_cpu_percent': 68.2,
#   },
#   'agents': {
#     'worker-1': {'memory_mb': 245.3, 'cpu_percent': 45.2, 'task_count': 3, ...},
#     'worker-2': {'memory_mb': 312.1, 'cpu_percent': 38.9, 'task_count': 2, ...},
#   }
# }
```

### Get Comprehensive Audit Report

```python
# Full resource audit with all details
report = echo.get_resource_audit_report()

print(report)
# Output:
# {
#   'timestamp': '2025-12-16T10:30:45.123',
#   'circuit_breaker': {
#     'active': False,
#     'triggered_at': None,
#     'duration_seconds': 60
#   },
#   'throttle_level': 'LIGHT',
#   'businesses': {
#     'haiberdyn': {
#       'active_agents': 3,
#       'max_concurrent': 3,
#       'total_memory_mb': 850.5,
#       'max_memory_mb': 1024,
#       'memory_percent': 83.1,
#       'total_cpu_percent': 124.3,
#       'agents': {
#         'worker-1': {'memory_mb': 245.3, 'cpu_percent': 45.2, ...},
#         ...
#       }
#     }
#   }
# }
```

### Adjust Resource Quotas (At Runtime)

```python
from resource_manager import BusinessResourceQuota

# Create new quota
new_quota = BusinessResourceQuota(
    business_id='haiberdyn',
    max_concurrent_agents=5,           # Allow more agents
    max_memory_per_agent_mb=512,       # More RAM per agent
    max_total_memory_mb=2048,          # More total memory
    max_cpu_percent=85.0               # Allow higher CPU
)

# Apply it
echo.resource_manager.set_business_quota('haiberdyn', new_quota)
```

---

## Integration with Autonomy Loop

The Resource Manager is automatically integrated into Echo's 60-second autonomy loop:

```
Each iteration:
1. Check if resource monitoring is due (every 10 seconds)
2. If yes:
   - Clean up any stale agents (not reporting for 5+ minutes)
   - Adjust CPU throttle level based on system load
   - Report status
3. Execute autonomy iteration (decision making, task execution)
4. Sleep 60 seconds, repeat
```

**Automatic Actions Taken**:
- ✅ Cleans up stale agents automatically
- ✅ Adjusts throttle level based on CPU/memory
- ✅ Activates circuit breaker on critical load
- ✅ Logs all resource events

---

## Resource Monitoring

### Stale Agent Cleanup

```python
# Agents that don't report resources for 5+ minutes are removed
cleaned = echo.resource_manager.cleanup_stale_agents(threshold_seconds=300)

# Returns list of cleaned agent IDs
# "agent-5 stopped reporting, assume dead, freed 256MB"
```

### CPU Throttle Adjustment

```python
# Periodically called from autonomy loop
throttle = echo.adjust_resource_throttle()

# Returns current throttle level
# "LIGHT" or "MODERATE" or "HEAVY" depending on system load
```

---

## Data Structures

### ResourceStatus Enum

```python
class ResourceStatus(Enum):
    HEALTHY = "healthy"              # <60% usage
    CAUTION = "caution"              # 60-80% usage
    WARNING = "warning"              # 80-90% usage
    CRITICAL = "critical"            # >90% usage
```

### ThrottleLevel Enum

```python
class ThrottleLevel(Enum):
    NONE = 1.0                       # 100% CPU
    LIGHT = 0.8                      # 80% CPU
    MODERATE = 0.6                   # 60% CPU
    HEAVY = 0.4                      # 40% CPU
    PAUSED = 0.0                     # 0% CPU (paused)
```

### AgentResourceUsage (Per-agent tracking)

```python
@dataclass
class AgentResourceUsage:
    agent_id: str                     # Unique ID
    start_time: float                 # When agent started
    memory_mb: float                  # RAM usage
    cpu_percent: float                # CPU usage
    last_update: float                # Last reported
    task_count: int                   # Tasks assigned
    
    def uptime_seconds(self) -> float:
        return time.time() - self.start_time
    
    def is_stale(self, threshold: int) -> bool:
        return (time.time() - self.last_update) > threshold
```

### BusinessResourceQuota (Per-business limits)

```python
@dataclass
class BusinessResourceQuota:
    business_id: str
    max_concurrent_agents: int = 3         # Limit simultaneous
    max_memory_per_agent_mb: int = 256     # Limit per agent
    max_total_memory_mb: int = 1024        # Limit fleet
    max_cpu_percent: float = 80.0          # Trigger throttle
```

---

## Typical Scenarios

### Scenario 1: Gradual System Overload

```
T=0s:   3 agents running, 78% memory, CAUTION
        All at 100% CPU
        
T=10s:  System drops to 65% memory, back to CAUTION
        Throttle adjusted to LIGHT (80% CPU max)
        
T=20s:  New agent spawns (only 2 previously running)
        Still OK, 4th is blocked
        
T=30s:  One agent finishes
        Now 2 active + 1 spawning = 3 total
        Memory: 750MB (under quota)
```

### Scenario 2: Sudden Memory Spike (e.g., ML Model Loaded)

```
T=0s:   3 agents, 85% memory, WARNING state
        
T=1s:   Circuit breaker activates
        CPU throttle → MODERATE (60%)
        
T=5s:   User tries to spawn 4th agent
        Gets: "Circuit breaker active - retry in 10s"
        
T=60s:  Circuit breaker resets
        System cooled down to 70%
        
T=61s:  Can spawn agents again
```

### Scenario 3: High Priority Task

```
System has 3 agents, all at 100% CPU.
New high-priority task arrives.

Current approach: BLOCKED
  - Would need to wait for agent to finish
  - Or manually reduce quota
  
Future enhancement: Priority queue
  - Could suspend lower-priority agent
  - Free resources for high-priority
```

---

## Customization

### Change Default Quotas

Edit `resource_manager.py`, line 98:

```python
def __init__(self):
    self.business_quotas: Dict[str, BusinessResourceQuota] = {
        'haiberdyn': BusinessResourceQuota(
            business_id='haiberdyn',
            max_concurrent_agents=5,      # ← Change here
            max_memory_per_agent_mb=512,  # ← Change here
            max_total_memory_mb=2048,     # ← Change here
            max_cpu_percent=85.0          # ← Change here
        ),
```

### Add New Business

```python
echo.resource_manager.set_business_quota(
    'new_business',
    BusinessResourceQuota(
        business_id='new_business',
        max_concurrent_agents=2,
        max_memory_per_agent_mb=128,
        max_total_memory_mb=512,
        max_cpu_percent=70.0
    )
)
```

### Disable Circuit Breaker (Not Recommended)

```python
# In resource_manager.py
echo.resource_manager.circuit_breaker_duration = 0  # Disabled
```

---

## Performance Impact

**Resource Manager overhead**:
- Per-agent tracking: ~1ms (simple dictionary lookups)
- Resource check (every 10s): ~50ms (CPU/memory sampling)
- Stale cleanup: ~10ms (linear scan of agents)
- **Total per autonomy iteration**: ~2-5ms (negligible)

**Memory overhead**:
- Per-agent tracking: ~500 bytes
- 50 agents: ~25KB
- **Total**: <1MB

---

## Troubleshooting

### Agent Spawning is Blocked

**Check 1**: Are too many agents already running?
```python
status = echo.get_resource_status()
print(f"Active agents: {len(status['agents'])}")
# If equals max_concurrent_agents, this is the issue
```

**Check 2**: Is circuit breaker active?
```python
status = echo.get_resource_status()
print(f"Circuit breaker: {status['circuit_breaker_active']}")
# If True, system is recovering, wait 60 seconds
```

**Check 3**: Is memory exhausted?
```python
report = echo.get_resource_audit_report()
biz = report['businesses']['haiberdyn']
print(f"Memory: {biz['total_memory_mb']}MB / {biz['max_memory_mb']}MB")
# If >90%, this is the issue
```

### System Running Slow

**Check throttle level**:
```python
status = echo.get_resource_status()
print(f"Throttle: {status['throttle_level']}")
# If MODERATE or HEAVY, system is overloaded
```

**Solutions**:
1. Wait for agents to complete (natural)
2. Reduce max_concurrent_agents quota
3. Wait for more resources to free up
4. Increase laptop memory/upgrade hardware

### Resource Report Shows Stale Agents

```python
status = echo.get_resource_status()
for agent_id, agent_status in status['agents'].items():
    age = status['timestamp'] - agent_status['last_update']
    if age > 300:  # 5+ minutes
        print(f"{agent_id} is stale")
# These are auto-cleaned every 10 seconds
```

---

## Integration Points

- **Tool Shed**: Resource constraints checked before tool checkout
- **Context Health**: Memory pressure affects refresh frequency
- **Psychologist Agent**: Can see resource patterns in failure analysis
- **Autonomy Loop**: Runs resource checks every iteration

---

## Future Enhancements

🔜 **Priority Queues**: High-priority tasks suspend low-priority agents  
🔜 **Predictive Limits**: ML model predicts resource needs before spawning  
🔜 **Dynamic Quotas**: Adjust limits based on system health  
🔜 **Agent Migration**: Move agents between machines (distributed)  
🔜 **Graceful Degradation**: Pause vs kill vs restart strategies  

---

## Summary

✅ Hard limits prevent laptop overload  
✅ Concurrent agent limit: 3 for HaiberDyn, 2 for Labs  
✅ Memory limits: 1024MB fleet, 256MB per agent  
✅ CPU throttling: Automatic based on system load  
✅ Circuit breaker: Pause agents on critical overload  
✅ Automatic stale agent cleanup  
✅ Real-time monitoring and reporting  
✅ Zero setup required - works out of box  

**Your laptop is now protected from resource runaway.** 🛡️

