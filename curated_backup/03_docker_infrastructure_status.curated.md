<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/special_research/03_docker_infrastructure_status.md
PROCESSED: 2026-01-17T04:30:18.025672
NOTE: Original source file may no longer exist at this location.
-->

# Docker Infrastructure Status & Deployment Map

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.70), state_management/requirements (0.30)

> **TYPE**: ambiguous

# Docker Infrastructure Status & Deployment Map

**Date:** December 27, 2025
**Status:** Current deployment snapshot
**Purpose:** Quick reference for what's running, what's broken, what's needed

---

## Current Deployment: What's Running

```
RUNNING (✅)                          FAILING (⚠️)                    MISSING (❌)
├─ ollama-orchestrator               ├─ agent-task-router            ├─ qdrant
│  └─ Qwen 2.5:7b LLM               └─ (restarting)                 │  └─ Vector search
├─ ollama-embeddings                                                ├─ temporal
│  └─ nomic-embed-text                                              │  └─ Long-running workflows
├─ substrate-memory                                                 ├─ ray
│  └─ 3-tier memory API                                             │  └─ Distributed compute
├─ polaris-mcp                                                      ├─ prometheus
│  └─ MCP server                                                    │  └─ Metrics collection
├─ vaultwarden                                                      ├─ grafana
│  └─ Secrets management                                            │  └─ Monitoring UI
├─ searxng                                                          └─ kubernetes
│  └─ Web search                                                       └─ Cloud orchestration
└─ traefik
   └─ API gateway
```

---

## Container Status Detail

### 1. ollama-orchestrator ✅
**Purpose:** Foundation model inference (Layer 1)
**Model:** Qwen 2.5:7b-instruct-q4_K_M
**Used for:** Classification, reasoning, task execution
**Hardware:** Laptop (GPU available) → Jetson (arriving)
**Status:** Stable
**Performance:** ~100ms per inference (temperature 0.1, deterministic)

---

### 2. ollama-embeddings ✅
**Purpose:** Semantic embeddings (Layer 9)
**Model:** nomic-embed-text
**Used for:** DBSCAN clustering in SubstrateLoom, semantic search prep
**Hardware:** CPU-friendly
**Status:** Stable
**Performance:** Fast, low overhead

---

### 3. substrate-memory ✅
**Purpose:** Multi-tier memory system (Layer 5)
**Architecture:**
- Working memory: Redis or in-process (seconds-hours)
- Persistent memory: SQLite (days-months)
- Archive memory: Filesystem/S3 (months-years)
**API:**
```
POST /api/v1/memory/write    - Save to tier
GET  /api/v1/memory/read     - Retrieve from tier
POST /api/v1/memory/tier     - Move between tiers
```
**Status:** Operational
**Issue:** Automatic tiering not yet implemented
**Hardware:** Jetson-friendly

---

### 4. agent-task-router ⚠️
**Purpose:** Task routing and agent assignment (Layers 2 & 8)
**Status:** FAILING - container restarting
**Last known issue:** Unknown (requires debug)
**Critical impact:** Without this, task queue doesn't work
**Dependency:** Upstream for all agent execution
**Fix priority:** WEEK 1 CRITICAL

---

### 5. polaris-mcp ✅
**Purpose:** Claude Desktop integration (Layer 4)
**Protocol:** Model Context Protocol
**Used for:** Tools access, context injection
**Status:** Operational
**Next:** Jetson bridge (designed but not connected)

---

### 6. vaultwarden ✅
**Purpose:** Secrets management (Layer 12)
**Used for:** API keys, credentials, encryption keys
**Status:** Operational
**Secure:** Run-locally only (not exposed)

---

### 7. searxng ✅
**Purpose:** Web search and scraping (Layer 7)
**Used for:** Information retrieval, perception
**Status:** Operational
**Privacy:** Local instance, no external logging

---

### 8. traefik ✅
**Purpose:** API gateway and service discovery (Layer 10)
**Role:** Routes traffic between containers
**Used for:** Unified interface, load balancing
**Status:** Operational

---

## Missing Components (Blocking Issues)

### CRITICAL BLOCKER: No Vector Database

**Problem:**
- SubstrateLoom generates embeddings
- Embeddings written to Markdown shards
- No way to SEARCH the knowledge substrate
- Agents can't query semantic information

**Solution:** Add Qdrant
```yaml
qdrant:
  image: qdrant/qdrant:latest
  volumes:
    - ./qdrant_data:/qdrant/storage
  ports:
    - "6333:6333"
  environment:
    QDRANT_API_KEY: <from vaultwarden>
```

**Integration Point:** SubstrateLoom must upsert vectors when writing shards

**Timeline:** Week 1

---

### MISSING: Evaluation Framework

**Problem:** No systematic measurement of:
- Classification accuracy
- Knowledge retrieval quality
- Agent consistency
- System health

**Solution:** Add RAGAS
```python
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy

# Evaluate substrate quality
results = evaluate(dataset, metrics=[faithfulness, answer_relevancy])
```

**Timeline:** Week 1

---

### MISSING: Observability Stack

**Prometheus + Grafana**
- Metrics collection
- Performance dashboards
- Alert configuration

**Current Gap:** No metrics, manual monitoring

**Timeline:** Week 2

---

## Jetson Integration (In Progress)

**Hardware:** Jetson (arriving, needs UPS + storage)
**Timeline:** Days away from operational

**Deployment Plan:**
1. Install Docker on Jetson
2. Copy docker-compose.yml to Jetson
3. Point to same network as laptop
4. Start containers on Jetson
5. Test cross-machine substrate access

**Services Priority on Jetson:**
- Week 1: ollama (inference), substrate-memory (local cache)
- Week 2: polaris-mcp (Jetson bridge)
- Week 3-4: Domain fine-tuning services
- Week 5+: Full substrate replication

**Hardware Constraints:**
- Qwen 2.5:7b = maximum safe load
- No room for larger models
- Must use 4-bit quantization
- Storage: 256GB added (installing)

---

## Cloud Deployment (Future)

**Current Plan:** Laptop + Jetson for 8 weeks, then cloud

**Design:**
- Edge: NaturalAssistant (Jetson) - inference, user interaction
- Cloud: Substrate operations - orchestration, knowledge, training
- Communication: Secure API (TLS 1.3, mutual certs)

**Why NOT cloud now:**
- Cost ($50-200/month minimum)
- Security concerns (moving IP/knowledge)
- Development velocity (local iteration faster)

**When TO cloud:**
- Revenue-generating products (EVE Auxilium)
- Need distributed compute for orchestration
- Regulatory requirements for data residency

---

## Critical Path: Weeks 1-8

### Week 1: Foundation
- [ ] **DEBUG:** agent-task-router failures (BLOCKER)
- [ ] **ADD:** Qdrant vector database
- [ ] **ADD:** RAGAS evaluation framework
- [ ] **TEST:** SubstrateLoom → Qdrant ingestion pipeline
- [ ] **VERIFY:** Semantic search working

**Go/No-Go:** If agent-task-router not fixed, entire system is blocked

---

### Week 2: Tools & Monitoring
- [ ] **ADD:** Browser automation (Playwright)
- [ ] **ADD:** SQL query tools
- [ ] **ADD:** Prometheus metrics collection
- [ ] **ADD:** Grafana dashboards
- [ ] **TEST:** End-to-end task execution with new tools

---

### Week 3: Coordination
- [ ] **IMPLEMENT:** Hierarchical supervisor pattern
- [ ] **IMPLEMENT:** A2A protocol for agent communication
- [ ] **TEST:** Multi-agent workflows (parallel tasks)
- [ ] **INTEGRATE:** ReAct reasoning pattern

---

### Week 4: Partnership & Memory
- [ ] **REACH OUT:** Ai2/Anthropic collaboration proposals
- [ ] **IMPLEMENT:** Mem0-style memory enhancements
- [ ] **SETUP:** Continuous ingestion pipeline
- [ ] **TRACK:** Model fine-tuning preparation

---

### Week 5: Jetson Migration
- [ ] **SETUP:** Jetson hardware (UPS, storage, network)
- [ ] **INSTALL:** Docker on Jetson
- [ ] **MIGRATE:** Core services (ollama, substrate-memory)
- [ ] **TEST:** Cross-machine substrate access
- [ ] **VERIFY:** Performance acceptable

---

### Week 6: Model Fine-Tuning
- [ ] **CURATE:** EVE medical knowledge dataset
- [ ] **FINE-TUNE:** OLMo-7B or Phi-3 with QLoRA
- [ ] **EVALUATE:** RAGAS metrics on domain-adapted model
- [ ] **ITERATE:** Improve classification accuracy

---

### Week 7: Hardening
- [ ] **TEST:** Full end-to-end NaturalAssistant flow
- [ ] **OPTIMIZE:** Performance bottlenecks
- [ ] **VERIFY:** All critical systems stable
- [ ] **DOCUMENT:** Deployment procedures

---

### Week 8: Launch Readiness
- [ ] **FINAL QA:** Classification, routing, execution
- [ ] **BACKUP:** All data protected
- [ ] **CLOUD READY:** Deployment pipeline documented
- [ ] **READY:** For EVE Auxilium revenue launch

---

## Deployment Topology: What Talks to What

```
┌─────────────────────────────────────────────────┐
│ LAPTOP (Development)                             │
├─────────────────────────────────────────────────┤
│ Container Network (Docker Bridge)                │
│                                                  │
│  ┌─ ollama-orchestrator (Qwen 2.5)             │
│  ├─ ollama-embeddings (nomic-embed-text)       │
│  ├─ substrate-memory ──────────┐               │
│  ├─ agent-task-router (BROKEN) │               │
│  ├─ polaris-mcp                │               │
│  ├─ vaultwarden ───────────────┤               │
│  ├─ searxng                     │               │
│  └─ traefik ◄────────────────── ┴─ routes all  │
│                                  │              │
│  [MISSING: Qdrant would go here] │              │
│                                  │              │
└──────────────┬───────────────────┘              │
               │                                   │
               ▼                                   │
    Localhost port mapping                        │
    (9000 = substrate-memory)                    │
    (9001 = polaris-mcp)                         │
    (etc.)                                        │

       ▼▼▼ NETWORK BARRIER ▼▼▼

┌─────────────────────────────────────────────────┐
│ JETSON (Soon: Production Inference)              │
├─────────────────────────────────────────────────┤
│ (Same docker-compose, different hardware)       │
│                                                  │
│  ├─ ollama-orchestrator (4-bit quantization)   │
│  ├─ substrate-memory (fast cache)              │
│  ├─ polaris-mcp (Jetson bridge)                │
│  └─ traefik                                     │
│                                                  │
│  [Connects back to laptop for orchestration]    │
│                                                  │
└─────────────────────────────────────────────────┘
```

---

## Known Issues

1. **agent-task-router restarting** - ROOT CAUSE UNKNOWN
   - Check logs: `docker logs agent-task-router`
   - Check dependencies: ports, network, volumes
   - Fix priority: WEEK 1, BLOCKING

2. **No vector search** - Cannot query substrate
   - Qdrant needed to enable semantic retrieval
   - SubstrateLoom needs to upsert vectors
   - Fix priority: WEEK 1, BLOCKING

3. **Memory tiering incomplete** - Not automatic
   - Transitions between tiers are manual
   - Should be rules-based (age, access frequency, size)
   - Priority: WEEK 4, important but not blocking

4. **Jetson not integrated** - Hardware pending
   - Bridge between laptop and Jetson not built
   - Polaris designed but not connected
   - Priority: WEEK 5, major milestone

---

## Debugging Commands

```bash
# Check all containers
docker ps -a

# View logs
docker logs -f agent-task-router
docker logs -f substrate-memory
docker logs -f traefik

# Test connectivity
curl http://localhost:9000/api/v1/health           # substrate-memory
curl http://localhost:9001/api/v1/tasks            # (if exposed)
curl http://localhost:6333/health                  # qdrant (when added)

# Restart failing container
docker restart agent-task-router

# Inspect network
docker network inspect substrate_default
```

---

## Files Associated with Infrastructure

**Docker Compose:**
- Location: (need to find - not shown in context)
- Services defined above

**Running on Laptop:**
- OS: WSL2 (Windows Subsystem for Linux)
- Docker: Installed and operational
- Storage: /mnt/c/HaiberDyn-Local/github/

**Running on Jetson (Soon):**
- OS: JetPack (Ubuntu 20.04 or 22.04)
- Storage: 256GB (being installed)
- Network: Connected to laptop via LAN
- Power: UPS (being installed)

---

## Next Steps for Infrastructure

1. **Week 1:** Debug agent-task-router, add Qdrant
2. **Week 2:** Add monitoring (Prometheus + Grafana)
3. **Week 5:** Jetson setup & integration
4. **Ongoing:** Monitor performance, collect metrics

---

**Created:** December 27, 2025
**Last Updated:** December 27, 2025
**Maintenance:** Update weekly after changes

