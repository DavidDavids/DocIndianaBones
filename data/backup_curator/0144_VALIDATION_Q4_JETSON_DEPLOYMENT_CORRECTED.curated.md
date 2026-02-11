<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/VALIDATION_Q4_JETSON_DEPLOYMENT_CORRECTED.md
PROCESSED: 2026-01-17T16:55:24.012104
NOTE: Original source file may no longer exist at this location.
-->

# VALIDATION #4: JETSON DEPLOYMENT (CORRECTED)

> **TAGS**: technical_architecture/architecture (1.00), memory/integration (0.70), agent/implementation (0.30)

> **TYPE**: ambiguous

# VALIDATION #4: JETSON DEPLOYMENT (CORRECTED)
## 64GB Model with HOT (Redis) + WARM + COLD (Qdrant) Unified Memory
**Status:** CORRECTED  
**Jetson Model:** 64GB (not 24GB)  
**Critical Path:** 72 hours to unified memory working

---

## Corrected Jetson Reality

**Hardware:** Jetson AGX Orin 64GB (3x more than I initially thought)
**Container tool:** Need to research (K3s? Microk8s? K0s?)
**Models:** NVIDIA NIMs (not Ollama)
**Memory:** Unified HOT/WARM/COLD architecture

---

## Resource Allocation on 64GB Jetson

```
Much more comfortable than 24GB version:

OS + Docker daemon:        2GB
Redis (HOT tier):          2GB  ← For real-time memory
Working memory (WARM):     4GB  ← Fuzzy associative recall
Qdrant (COLD tier):        3GB  ← Semantic doc/code storage
Echo agent:                2GB
Psychologist agent:        2GB
Task Router:               1GB
NIM models (local):       30GB  ← NVIDIA-optimized LLMs
Buffer/headroom:          16GB

TOTAL: ~64GB (comfortable, room to spare)
```

**This means:**
- ✅ All three memory tiers running locally
- ✅ Local NIM models for agent inference
- ✅ Redis for real-time state
- ✅ Full autonomy (no cloud dependency during holidays)
- ✅ Room to scale Phase 2

---

## The MVP Stack (Corrected)

### Services Running on Jetson

**Core Memory System:**
1. **Redis** (HOT tier)
   - Real-time working memory
   - Agent state caching
   - Fast context retrieval

2. **Working Memory Layer** (WARM tier)
   - Associative memory implementation
   - Fuzzy matching engine
   - Learns patterns from agent interactions

3. **Qdrant** (COLD tier)
   - Semantic vector storage
   - 68 docs + relevant code indexed
   - Graph relationships as metadata

**Agent System:**
4. **Echo Agent** (main orchestrator)
5. **Psychologist** (governance)
6. **Task Router** (capability matching)

**Model Inference:**
7. **NVIDIA NIM containers** (local LLM inference)
   - Custom-sized models (not standard Ollama)
   - GPU-optimized by NVIDIA
   - Runs locally on Jetson GPU

---

## Unified Memory API

What the system exposes:

```python
# Single interface agents use
@memory.query(
    what="How does authentication work?",
    for_task="Implement OAuth flow",
    max_results=10
)

# System internally:
# 1. Queries Redis (HOT) - instant
# 2. Queries WARM memory - fuzzy matching
# 3. Queries Qdrant (COLD) - semantic search
# 4. Merges all three by relevance
# 5. Returns unified context

# Agent gets back:
{
  "hot": [memory hits from Redis],
  "warm": [associative matches],
  "cold": [doc/code hits + graph relations],
  "merged": [all ranked by relevance for this task]
}
```

---

## 72-Hour Deployment Path (Corrected)

### Friday 12/20 (Tonight)
- Validate this corrected understanding ✓
- Prepare working directories
- Understanding: Memory is unified, not separate tools

### Saturday 12/21 (4-5 hours)
- Extract 20 critical docs (manually for quality)
- Test Redis locally (HOT tier proof-of-concept)
- Test Qdrant locally (COLD tier proof-of-concept)
- Create docker-compose with all 3 tiers

**Deliverable:** `docker-compose.yml` with Redis + Qdrant + agents

### Sunday 12/22 (5-6 hours)
- Run automated doc extraction on 48 remaining docs
- Index docs into Qdrant (vectors + graph metadata)
- Test unified `@memory.query()` locally
- Package everything for transfer
- Verify WARM tier working (associative memory)

**Deliverable:** Full system tested locally, ready to deploy

### Monday 12/23 (2-3 hours)
- Jetson arrives
- Deploy docker-compose (all services)
- Populate Qdrant with docs
- Start Echo + Psychologist
- Test `@memory.query()` on Jetson
- Verify all 3 tiers responding
- Test agent asking questions, getting unified context

**Deliverable:** Agents on Jetson with unified memory working

---

## What Gets Built This Week

### Scripts Needed

**1. Memory API Orchestrator** (NEW - unifies all 3 tiers)
```python
# memory_api.py
class UnifiedMemoryAPI:
    def __init__(self, redis_client, warm_memory, qdrant_client):
        self.hot = redis_client      # Tier 1
        self.warm = warm_memory      # Tier 2
        self.cold = qdrant_client    # Tier 3
    
    def query(self, what, for_task, max_results=10):
        # Query all 3 tiers in parallel
        hot_results = self.query_hot(what)
        warm_results = self.query_warm(what, for_task)
        cold_results = self.query_cold(what, for_task)
        
        # Merge by relevance
        merged = self.merge_and_rank(
            hot_results,
            warm_results,
            cold_results,
            for_task  # Context affects ranking
        )
        
        return {
            "hot": hot_results,
            "warm": warm_results,
            "cold": cold_results,
            "merged": merged[:max_results]
        }
```

**2. Doc Extraction** (same as before)
- Manual: Extract from 20 docs
- Automated: Claude API on remaining 48

**3. Qdrant Indexing** (same as before)
- Embed docs
- Add graph relationships as metadata
- Make queryable

**4. docker-compose.yml** (UPDATED)
```yaml
version: '3.8'

services:
  redis:
    image: redis:7-alpine
    ports: ["6379:6379"]
    volumes: ["redis_data:/data"]
    # HOT tier - real-time memory

  qdrant:
    image: qdrant/qdrant:latest
    ports: ["6333:6333"]
    volumes: ["qdrant_data:/qdrant/storage"]
    # COLD tier - semantic storage

  memory_api:
    image: haiberdyn/memory_api:latest
    ports: ["8001:8001"]
    environment:
      - REDIS_URL=redis://redis:6379
      - QDRANT_URL=http://qdrant:6333
    depends_on: [redis, qdrant]
    # Orchestrator - unifies all tiers

  echo:
    image: haiberdyn/echo:latest
    environment:
      - MEMORY_API_URL=http://memory_api:8001
      - NIM_ENDPOINT=http://localhost:9000  # Local NIM
    depends_on: [memory_api]
    # Main agent

  psychologist:
    image: haiberdyn/psychologist:latest
    environment:
      - MEMORY_API_URL=http://memory_api:8001
    depends_on: [memory_api]
    # Governance

volumes:
  redis_data:
  qdrant_data:
```

---

## Testing Checklist (MVP Success)

By Monday 12/23 EOD:

**Tier 1 (HOT):**
- [ ] Redis responds to ping
- [ ] Agent can store/retrieve from Redis
- [ ] Latency < 1ms

**Tier 2 (WARM):**
- [ ] Associative memory working
- [ ] "permission" matches "authentication"
- [ ] Latency < 50ms

**Tier 3 (COLD):**
- [ ] Qdrant has 68 docs indexed
- [ ] Semantic search working
- [ ] Graph relationships included
- [ ] Latency < 500ms

**Unified Interface:**
- [ ] `@memory.query()` returns from all 3 tiers
- [ ] Results ranked by relevance
- [ ] Agent can ask once, get unified context
- [ ] No separate search/memory confusion

**Models:**
- [ ] At least one NIM model running locally
- [ ] Can infer without network

---

## Container Orchestration Decision

You mentioned tools over K8s for easier management. Need to research:
- K3s (lightweight Kubernetes)
- Microk8s (Canonical's minimal Kubernetes)
- K0s (bare-bones Kubernetes for edge)
- Or just docker-compose for MVP?

**For Jetson MVP:** docker-compose is sufficient
- Simpler to deploy
- No Kubernetes complexity
- Can upgrade to K3s later if needed

---

## Critical Success Factors

1. **All 3 tiers working** - Not just COLD (Qdrant), but HOT (Redis) and WARM too
2. **Unified interface** - Agents never see separate tools
3. **Graph in metadata** - Qdrant metadata contains relationships (not separate DB)
4. **Fast enough** - Merged results in <1 second
5. **Natural feeling** - Agents ask once, get back complete context

---

## The Real Jetson MVP

Not: "Graph database running on Jetson"

But: **"Unified memory system that makes agents feel like they remember naturally"**

Three tiers, one interface, zero confusion.

That's what you build in 72 hours.

