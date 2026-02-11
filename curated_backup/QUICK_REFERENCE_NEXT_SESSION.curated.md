<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/QUICK_REFERENCE_NEXT_SESSION.md
PROCESSED: 2026-01-17T04:30:17.443238
NOTE: Original source file may no longer exist at this location.
-->

# Quick Reference: Start Here for Next Session

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.50), logic_flows/testing (0.30)

> **TYPE**: detail

# Quick Reference: Start Here for Next Session

**Last Updated:** December 21, 2025 11:59 PM  
**Current Phase:** 2.2 (Substrate Storage) - IN PROGRESS  
**All Infrastructure:** ✅ STABLE

---

## 30-Second Status

✅ **Infrastructure Ready**
- 4-port Ollama cluster running with all models loaded
- GPU validated: 4.27 GB peak (sustainable on 8GB VRAM)
- Traefik reverse proxy operational

✅ **Performance Issues Identified & Partially Fixed**
- Root cause: Import-time memory spikes (tools.py +27MB, approval.py +18MB)
- Lazy logger optimization COMPLETE
- Tools compression framework READY for integration

🔄 **Phase 2.2 Started but Not Complete**
- Storage schema defined (storage_schema.py - 210 lines)
- Local backend implemented (local_storage_backend.py - 528 lines)
- Missing: Cloud adapters, REST API, sync coordination

---

## What's Running Right Now

```bash
# Check all services
docker ps

# Test Ollama cluster
curl http://localhost:11434/api/tags          # orchestrator
curl http://localhost:11435/api/tags          # worker-a
curl http://localhost:11436/api/tags          # worker-b
curl http://localhost:11437/api/tags          # embeddings

# Check GPU status
nvidia-smi

# Test WebUI
open http://localhost:8080
```

---

## How to Continue

### Option 1: Complete Phase 2.2 (Storage - RECOMMENDED)
**Time:** 4-6 hours | **Skills:** Python, REST API  
**Deliverable:** Functional cloud storage integration

```
Tasks to implement:
1. Cloud adapter framework (Google Drive, S3, Azure)
2. REST API for storage account management
3. Transaction batching and sync coordination
4. Integration testing with storage_schema
5. Documentation and profiling
```

**Reference:**
- Plan: `HaiberDyn/Substrate/ToolShed/PHASE_2_2_STORAGE_PLAN.md`
- Current code: `HaiberDyn/Substrate/ToolShed/local_storage_backend.py`
- Data models: `HaiberDyn/Substrate/ToolShed/storage_schema.py`

### Option 2: Finish Phase 2.1 Optimization (QUICK WIN)
**Time:** 1-2 hours | **Skills:** Python performance  
**Deliverable:** Reduced memory usage during import

```
Tasks to implement:
1. Integrate tools_compression.py into tools.py
2. Convert tools to use compressed format
3. Run profiler again to verify improvement
4. Document optimization results
```

**Reference:**
- Compression framework: `HaiberDyn/Substrate/ToolShed/tools_compression.py`
- Performance baseline: `HaiberDyn/Substrate/ToolShed/PERFORMANCE_BASELINE.md`
- Profiler: Run `python3 -m HaiberDyn.Substrate.ToolShed.profiler`

### Option 3: Begin Phase 2.3 (Task Schema)
**Time:** 2-3 hours | **Skills:** Python, data modeling  
**Deliverable:** Task lifecycle management system

```
Tasks to implement:
1. Design task dataclass with Substrate backend
2. Implement state transitions
3. Add task query/filter capabilities
4. Integrate with storage backend
```

**Reference:**
- ToolShed directory: `HaiberDyn/Substrate/ToolShed/`
- Storage schema: `HaiberDyn/Substrate/ToolShed/storage_schema.py`
- Phase 2 plan: `HANDOFF_AND_CONTINUATION/PHASE_2_HANDOFF_PROMPT.md`

### Option 4: Start Phase 2.5 (Agent Orchestrator)
**Time:** 4-5 hours | **Skills:** Python, HTTP client, agent design  
**Deliverable:** Working orchestrator + coding agent with 4-port Ollama

```
Requirements:
- Phase 2.3 task schema complete (blocking this phase)
- Ollama cluster operational (✅ already running)

Tasks:
1. Implement AgentOrchestrator role (queries Substrate, routes tasks)
2. Implement CodingAgent role (executes code tasks)
3. Wire to 4-port Ollama cluster (ports 11434-11437)
4. Test with mock tasks
```

**Reference:**
- Ollama architecture: See Infrastructure section below
- Phase 2 plan: `HANDOFF_AND_CONTINUATION/PHASE_2_HANDOFF_PROMPT.md`
- ToolShed implementation: `HaiberDyn/Substrate/ToolShed/architecture.py`

---

## Infrastructure Reference

### Docker Compose Services
```yaml
traefik              # Reverse proxy (7777/7778/7779)
substrate-memory    # Redis task storage (6379)
ollama-orchestrator  # qwen2.5-coder:3B (11434)
ollama-worker-a      # deepseek-coder:1.3B (11435)
ollama-worker-b      # deepseek-coder:1.3B (11436)
ollama-embeddings    # bge-m3 embeddings (11437)
open-webui          # Web UI (8080)
vaultwarden         # Credential manager (8888)
agent-task-router   # Task routing service (internal)
```

**Start infrastructure:**
```bash
cd /mnt/c/HaiberDyn-Local/github
docker-compose down --remove-orphans
docker system prune -f
sleep 3
docker-compose up -d
```

**Monitor:**
```bash
docker ps
docker logs traefik -f
docker logs ollama-orchestrator -f
```

### GPU Status
```bash
# Quick check
nvidia-smi

# Monitor in real-time
watch -n 1 nvidia-smi

# Profile memory during operations
for i in {1..30}; do echo "[$(date '+%H:%M:%S')] $(nvidia-smi --query-gpu=memory.used,memory.free --format=csv,nounits,noheader)"; sleep 1; done
```

### Model Status
```bash
# Check all models loaded
docker exec ollama-orchestrator ollama list
docker exec ollama-worker-a ollama list
docker exec ollama-worker-b ollama list
docker exec ollama-embeddings ollama list

# Test inference
curl -X POST http://localhost:11434/api/generate \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen2.5-coder:3b","prompt":"write hello world","stream":false}'
```

---

## Key Files Quick Access

### Infrastructure & Configuration
- **Compose manifest:** `compose.yml`
- **Reverse proxy config:** `traefik.yml`
- **Infrastructure docs:** `HANDOFF_AND_CONTINUATION/PHASE_2_HANDOFF_PROMPT.md` (Infrastructure Architecture section)

### ToolShed Implementation (Substrate Layer 4)
- **Main registry:** `HaiberDyn/Substrate/ToolShed/__init__.py` (350+ lines)
- **Tool definitions:** `HaiberDyn/Substrate/ToolShed/tools.py` (700+ lines)
- **DI container:** `HaiberDyn/Substrate/ToolShed/architecture.py` (520+ lines)
- **Approval workflows:** `HaiberDyn/Substrate/ToolShed/approval.py` (600+ lines)

### Phase 2 Progress
- **Current checkpoint:** `PHASE_2_PROGRESS_CHECKPOINT.md` (full status)
- **Phase 2 plan:** `HANDOFF_AND_CONTINUATION/PHASE_2_HANDOFF_PROMPT.md` (detailed tasks)
- **Storage plan:** `HaiberDyn/Substrate/ToolShed/PHASE_2_2_STORAGE_PLAN.md` (next phase details)
- **Performance baseline:** `HaiberDyn/Substrate/ToolShed/PERFORMANCE_BASELINE.md` (profiling results)

### Research & Planning
- **NIM research finding:** See PHASE_2_PROGRESS_CHECKPOINT.md (NIM Research Finding & Impact)
- **GPU validation:** See HANDOFF_AND_CONTINUATION/PHASE_2_HANDOFF_PROMPT.md (GPU Memory Profile)
- **Implementation guides:** `HaiberDyn/Substrate/ToolShed/IMPLEMENTATION_GUIDE.md`

---

## Performance Profiler Usage

```bash
# Run full profiler
cd /mnt/c/HaiberDyn-Local/github
python3 -m HaiberDyn.Substrate.ToolShed.profiler

# Check results
ls -la HaiberDyn/Substrate/ToolShed/profiler_results/
cat HaiberDyn/Substrate/ToolShed/profiler_results/profiler_report.json | jq .
```

**Expected Output:**
```
tools.py:          43 MB peak (+27 MB, 80.5% CPU)
approval.py:       59 MB peak (+20 MB, 82.3% CPU)
architecture.py:   60 MB peak (stable)
```

---

## Knowledge Preserved (Context Compression)

**Why this matters:** Context gets lossy-compressed when conversation is long. This document survives that.

**Critical preserved knowledge:**
1. ✅ 4-port Ollama architecture (separate instances, shared volume)
2. ✅ GPU memory validated (4.27 GB for dual agents = sustainable)
3. ✅ Performance bottlenecks identified (import-time spikes)
4. ✅ NIM unavailability on Jetson (pivot to TRT-LLM)
5. ✅ Storage & task schema architecture
6. ✅ All file paths and locations

---

## Session Workflow Recommendation

```
1. Start: Read this file (5 min)
2. Review: PHASE_2_PROGRESS_CHECKPOINT.md (10 min)
3. Check: Infrastructure running (docker ps, nvidia-smi)
4. Pick: One of the 4 options above
5. Execute: Follow the reference links
6. Verify: Run profiler, commit results
7. Document: Update this checkpoint with progress
8. Repeat: Until Phase 2.2 complete
```

---

## Emergency Contacts / References

- **Docker issues:** Check `docker logs SERVICE_NAME`
- **GPU issues:** Check `nvidia-smi`, verify CUDA drivers
- **Performance degradation:** Run profiler to identify bottleneck
- **Ollama not responding:** Check port (11434-11437 should be open)
- **Memory spike:** Check if compression integration is needed (Phase 2.1a)

---

**Next Session:** Continue Phase 2.2 or pick another option  
**Estimated Timeline:** 2-6 hours depending on which phase you tackle  
**Success Metric:** All Phase 2.2 cloud adapters implemented + tests passing  

Good luck! 🚀

