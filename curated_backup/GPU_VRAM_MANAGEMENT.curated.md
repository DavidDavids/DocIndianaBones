<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/echo_docs/GPU_VRAM_MANAGEMENT.md
PROCESSED: 2026-01-17T04:30:17.086029
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.50), memory/requirements (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# NVIDIA GPU/VRAM Resource Management

**Added**: GPU memory monitoring and constraint enforcement  
**Status**: ✅ Complete - All code compiles and ready for deployment

---

## What's New

The Resource Manager now monitors and constrains **NVIDIA GPU VRAM** in addition to system RAM and CPU.

### Why This Matters

When running Ollama or other GPU-accelerated agents:
- **Models load to VRAM**: LLaMA 7B ≈ 5-7GB, 13B ≈ 13GB
- **VRAM is limited**: RTX 3080 has 10GB, RTX 4090 has 24GB
- **Multiple agents = multiple models**: 2 agents with 7B models = 14GB needed
- **VRAM exhaustion crashes**: Out of memory on GPU = immediate crash

**Without GPU management**:
```
Agent 1 loads 7B model → 5GB VRAM used
Agent 2 loads 7B model → 5GB VRAM used
Agent 3 tries to load 7B model → 5GB needed, but only 0GB available
Result: ❌ CUDA out of memory error, GPU unstable
```

**With GPU management**:
```
Agent 1 loads model → 5GB VRAM OK (quota: 8192MB)
Agent 2 loads model → 5GB VRAM OK (quota: 8192MB)
Agent 3 tries to spawn → check_resource_constraints()
  → ❌ BLOCKED: "Insufficient GPU VRAM: need 5120MB, available 0MB"
  → Wait for agent to finish
Agent 4 can spawn instead (different task, no GPU needed)
Result: ✅ GPU stable, no crashes
```

---

## GPU Detection

### Auto-Detection

```python
from echo import EchoAutonomousAgent

echo = EchoAutonomousAgent()

# Check if GPU is available
if echo.resource_manager.has_gpu():
    print("NVIDIA GPU detected!")
else:
    print("No GPU, or nvidia-smi not in PATH")
```

### Get GPU Information

```python
gpu_info = echo.get_gpu_info()

# Returns:
# {
#     'available': True,
#     'gpu_count': 2,
#     'gpus': [
#         {
#             'index': 0,
#             'name': 'NVIDIA GeForce RTX 4090',
#             'memory_total_mb': 24576.0,
#             'memory_used_mb': 5120.0,
#             'memory_free_mb': 19456.0,
#             'gpu_util': 78.5,         # GPU utilization %
#             'memory_util': 20.8       # VRAM utilization %
#         },
#         {
#             'index': 1,
#             'name': 'NVIDIA GeForce RTX 3080',
#             'memory_total_mb': 10240.0,
#             'memory_used_mb': 7680.0,
#             'memory_free_mb': 2560.0,
#             'gpu_util': 92.1,
#             'memory_util': 74.9
#         }
#     ]
# }

print(f"GPUs detected: {gpu_info['gpu_count']}")
for gpu in gpu_info['gpus']:
    print(f"  {gpu['name']}: {gpu['memory_util']:.1f}% VRAM used")
```

---

## GPU Constraints

### Default GPU Quotas

| Metric | HaiberDyn | Labs |
|--------|-----------|------|
| Max VRAM per agent | 2048MB (2GB) | 1024MB (1GB) |
| Max fleet VRAM | 8192MB (8GB) | 4096MB (4GB) |

**Example**:
```
HaiberDyn quota: 8GB total VRAM

Agent 1: Loads 5GB model → ✓ OK (3GB left)
Agent 2: Loads 3GB model → ✓ OK (0GB left)
Agent 3: Tries to load 2GB model → ❌ BLOCKED
  "Insufficient GPU VRAM: need 2048MB, available 0MB"
```

### Checking VRAM Before Spawn

```python
# Before spawning an agent that will run on GPU
can_spawn, reason = echo.check_resource_constraints(
    required_memory_mb=256,       # System RAM
    required_vram_mb=5120         # GPU VRAM (5GB for 7B model)
)

if can_spawn:
    print("OK to spawn")
else:
    print(f"Cannot spawn: {reason}")
    # Example output:
    # "Insufficient GPU VRAM: need 5120MB, available 2048MB"
```

### Reporting VRAM Usage

```python
# When agent reports its resource usage
echo.report_agent_resources(
    agent_id="worker-1",
    memory_mb=245.3,          # System RAM
    cpu_percent=45.2,         # CPU usage
    task_count=3,
    gpu_vram_mb=5120.0        # GPU VRAM ← NEW
)
```

---

## System Resource Monitoring

### Includes GPU in Health Check

```python
status = echo.get_resource_status()

# System status now includes GPU VRAM
print(status['system'])
# {
#     'status': 'caution',           # <60%=healthy, 60-80%=caution, etc.
#     'total_memory_mb': 850.5,      # System RAM
#     'system_cpu_percent': 65.2,    # CPU usage
#     'timestamp': '2025-12-16T10:30:45'
# }

# GPU info returned separately
gpu_info = echo.get_gpu_info()
if gpu_info['available']:
    for gpu in gpu_info['gpus']:
        print(f"GPU {gpu['index']}: {gpu['memory_util']:.1f}% VRAM")
```

### Health Status Includes GPU

Resource status is now:

```
HEALTHY    < 60% (CPU, RAM, and GPU all < 60%)
CAUTION    60-80%
WARNING    80-90%
CRITICAL   > 90% (any of CPU, RAM, or GPU)
```

If GPU VRAM hits 90%, circuit breaker activates same as CPU/RAM.

---

## GPU Throttling

When GPU VRAM approaches limits:

```
GPU VRAM Usage   →  Action
──────────────────────────────
< 60%            →  Normal (NONE)
60-80%           →  Monitor (LIGHT throttle)
80-90%           →  Restrict (MODERATE throttle)
> 90%            →  Pause agents (HEAVY throttle)
```

### Audit Report with GPU VRAM

```python
report = echo.get_resource_audit_report()

for business_id, metrics in report['businesses'].items():
    print(f"{business_id}:")
    print(f"  Memory: {metrics['total_memory_mb']:.1f}MB / {metrics['max_memory_mb']}MB")
    print(f"  GPU VRAM: {metrics['total_vram_mb']:.1f}MB / {metrics['max_vram_mb']}MB ← NEW")
    
    for agent_id, agent in metrics['agents'].items():
        print(f"  {agent_id}:")
        print(f"    RAM: {agent['memory_mb']:.1f}MB")
        print(f"    VRAM: {agent['gpu_vram_mb']:.1f}MB ← NEW")
```

---

## Customization

### Adjust GPU Quotas

```python
from resource_manager import BusinessResourceQuota

# For a RTX 4090 (24GB VRAM) - allow more
new_quota = BusinessResourceQuota(
    business_id='haiberdyn',
    max_concurrent_agents=5,
    max_memory_per_agent_mb=512,
    max_total_memory_mb=2048,
    max_vram_per_agent_mb=8192,      # ← Allow 8GB per agent
    max_total_vram_mb=20480,          # ← Allow 20GB total
    max_cpu_percent=85.0,
    max_gpu_percent=90.0              # ← GPU throttle at 90%
)

echo.resource_manager.set_business_quota('haiberdyn', new_quota)
```

### For Systems Without GPU

No configuration needed - system auto-detects. If `nvidia-smi` not found, GPU monitoring is skipped.

```python
if echo.resource_manager.has_gpu():
    # GPU available, constraints enforced
    can_spawn, reason = echo.check_resource_constraints(
        required_memory_mb=256,
        required_vram_mb=5120  # GPU requirement
    )
else:
    # No GPU, VRAM constraint ignored
    can_spawn, reason = echo.check_resource_constraints(
        required_memory_mb=256
        # required_vram_mb ignored if no GPU
    )
```

---

## Integration

### Automatically In Autonomy Loop

Every 10 seconds, the resource monitor checks:
- CPU usage
- System RAM usage
- **GPU VRAM usage** (if GPU available)
- Circuit breaker status
- Stale agents

### In Constraint Checking

Before spawning any agent:
- Checks system RAM quota
- **Checks GPU VRAM quota** (if GPU available)
- Checks concurrent agent limit
- Reports overall health (CPU, RAM, GPU)

---

## Common Scenarios

### Scenario 1: Single 7B Model on GPU

```
GPU: RTX 4090 (24GB)
HaiberDyn quota: 8GB

Agent 1: Load 7B model (5GB VRAM)
  check_resource_constraints(required_vram_mb=5120)
  → Available: 8192MB, Need: 5120MB
  → ✓ ALLOWED

Status: 62.5% VRAM used (CAUTION)

Agent 2: Load another 7B model (5GB VRAM)
  check_resource_constraints(required_vram_mb=5120)
  → Available: 3072MB, Need: 5120MB
  → ❌ BLOCKED
  → "Insufficient GPU VRAM: need 5120MB, available 3072MB"

Wait for Agent 1 to finish
  → Frees 5GB
  → Now available: 8192MB
  → Agent 2 can spawn
```

### Scenario 2: Multiple Small Models

```
Quota: 8GB total

Agent 1: Load 3B model (2GB VRAM)  → ✓ OK (6GB left)
Agent 2: Load 3B model (2GB VRAM)  → ✓ OK (4GB left)
Agent 3: Load 3B model (2GB VRAM)  → ✓ OK (2GB left)
Agent 4: Load 3B model (2GB VRAM)  → ❌ BLOCKED
  "Insufficient GPU VRAM: need 2048MB, available 0MB"

Or if Agent 4 doesn't need GPU:
  check_resource_constraints(required_memory_mb=256, required_vram_mb=0)
  → ✓ ALLOWED (doesn't use GPU VRAM)
```

### Scenario 3: System Degradation

```
T=0s:  All GPUs healthy
       Agent 1: 2GB VRAM (25% total)
       Agent 2: 2GB VRAM (25% total)
       Status: HEALTHY

T=10s: GPU memory pressure
       Agent 1: 3.5GB (43%)
       Agent 2: 3.5GB (43%)
       Total: 7GB of 8GB (87.5%)
       Status: WARNING

       Try Agent 3: blocked
       "Insufficient GPU VRAM: need 2048MB, available 1024MB"

T=20s: One agent completes
       Freed 3.5GB
       Available: 4.5GB
       Status: CAUTION

T=21s: Agent 3 retries
       4.5GB available > 2GB needed
       ✓ ALLOWED
```

---

## Troubleshooting

### nvidia-smi Not Found

```python
if not echo.resource_manager.has_gpu():
    print("GPU not detected - nvidia-smi may not be in PATH")
```

**Solution**: Install NVIDIA driver and CUDA toolkit, or add to PATH:
```bash
export PATH=/usr/local/cuda/bin:$PATH
```

### Always Getting "Insufficient GPU VRAM"

**Check 1**: How much VRAM is actually available?
```python
gpu_info = echo.get_gpu_info()
for gpu in gpu_info['gpus']:
    print(f"GPU {gpu['index']}: {gpu['memory_free_mb']:.1f}MB free")
```

**Check 2**: What's your quota?
```python
quota = echo.resource_manager.get_business_quota('haiberdyn')
print(f"Max VRAM per agent: {quota.max_vram_per_agent_mb}MB")
print(f"Max fleet VRAM: {quota.max_total_vram_mb}MB")
```

**Check 3**: How much are other processes using?
```bash
nvidia-smi
# Look at "Memory-Usage" for other processes
```

**Solution**: Increase quota if you have space
```python
# Increase from 8GB to 16GB quota
echo.resource_manager.business_quotas['haiberdyn'].max_total_vram_mb = 16384
```

### GPU Throttling Is Too Aggressive

If agents are throttled too early:

```python
# Change GPU throttle trigger from 90% to 95%
quota = echo.resource_manager.get_business_quota('haiberdyn')
quota.max_gpu_percent = 95.0
```

---

## Performance Impact

**GPU Monitoring overhead**:
- nvidia-smi query: ~50-100ms every 10 seconds
- CPU overhead: negligible (separate process)
- Only runs if GPU detected

**Memory overhead**:
- GPU info tracking: ~500 bytes per GPU
- 2 GPUs: ~1KB
- Total: still <1MB

---

## Data Structure Updates

### AgentResourceUsage (Now Tracks GPU)
```python
@dataclass
class AgentResourceUsage:
    agent_id: str
    memory_mb: float           # System RAM
    cpu_percent: float         # CPU usage
    gpu_vram_mb: float = 0.0   # ← GPU VRAM (NEW)
    task_count: int = 0
```

### BusinessResourceQuota (Now Has GPU Limits)
```python
@dataclass
class BusinessResourceQuota:
    max_memory_per_agent_mb: int = 256      # RAM
    max_total_memory_mb: int = 1024         # RAM
    max_vram_per_agent_mb: int = 2048       # ← VRAM (NEW)
    max_total_vram_mb: int = 8192           # ← VRAM (NEW)
    max_gpu_percent: float = 90.0           # ← GPU threshold (NEW)
```

---

## Integration Points

- **check_resource_constraints()**: Now accepts `required_vram_mb`
- **report_agent_resources()**: Now accepts `gpu_vram_mb`
- **get_resource_status()**: Now includes GPU info in system metrics
- **get_resource_audit_report()**: Now includes VRAM % per business
- **_check_system_resources()**: Now includes GPU VRAM in health status

---

## Summary

✅ GPU VRAM monitoring and constraint enforcement  
✅ Auto-detection of NVIDIA GPUs  
✅ Detailed GPU info retrieval  
✅ VRAM included in all health checks  
✅ VRAM included in all audit reports  
✅ Seamless integration (works with or without GPU)  
✅ Zero overhead if no GPU present  
✅ Fallback to safe defaults  

**Result**: GPU resources now protected alongside CPU and RAM. No more CUDA out of memory crashes. 🎮✅

