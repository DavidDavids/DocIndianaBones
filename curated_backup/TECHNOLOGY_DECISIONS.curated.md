<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/TECHNOLOGY_DECISIONS.md
PROCESSED: 2026-01-17T04:30:17.455548
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), memory/architecture (0.80), security/governance (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn


<!-- BLOCK_SEPARATOR -->

# TECHNOLOGY_DECISIONS.md
**Why We Chose This Stack for Phase 1**
**Last Updated:** December 18, 2025

---

## Architecture: Local-First Multi-Agent System

### Core Decision
**Run agents as Python processes on local hardware (laptop → Jetson)**
- NOT cloud-first
- NOT microservices initially
- NOT containerized until Phase 2

### Why
- Zero infrastructure cost
- Zero ongoing subscription fees
- Can iterate quickly
- No network latency (critical for agent responsiveness)
- Single point of control (easier to manage 2-3 processes than distributed system)

---

## Database & Memory Tier Stack

### HOT MEMORY (Fast, Volatile Context)
**Decision:** In-Memory Python Dicts + SQLite for backup

**Technology:** Python `dict` + sqlite3 (stdlib)
**Not:** Redis, Memcached
**Cost:** $0
**TTL:** Manual cleanup (agents expire old entries)
**Performance:** <1ms reads (in-memory)

**Why NOT Redis:**
- Requires separate process (laptop overhead)
- Memory footprint (10-20MB minimum)
- Operational complexity (one more thing to manage)
- Cost ($10/month if cloud-hosted later)
- Phase 1 laptop has enough RAM (8-16GB available)

**When Redis Makes Sense:** Phase 2 when:
- Jetson is primary (can dedicate resources to Redis)
- Revenue supports $10/month
- Multiple agents compete for cache

### WARM MEMORY (Searchable, Persistent)
**Decision:** SQLite + JSONL Files + Simple Full-Text Search

**Database:** SQLite (file-based, zero deps)
**Format:** JSONL (one JSON object per line)
**Indexing:** Simple keyword indexing (Python regex / sqlite FTS)
**Not:** PostgreSQL, MongoDB, Qdrant (external deps)
**Cost:** $0

**Schema (Simple):**
```python
CREATE TABLE memory (
    id TEXT PRIMARY KEY,
    domain TEXT,  # personal, operational, business, knowledge, interaction
    tier TEXT,    # hot, warm, cold
    content TEXT, # JSON blob
    created_at TIMESTAMP,
    accessed_at TIMESTAMP,
    importance INT,  # 1-10
    tags TEXT      # comma-separated for search
);
CREATE INDEX idx_domain_tier ON memory(domain, tier);
CREATE INDEX idx_tags ON memory(tags);
CREATE FULLTEXT TABLE memory_ft (content);
```

**Performance:**
- Reads: ~10-50ms (SQLite can search 100K entries)
- Writes: ~5-20ms
- Deletes: <5ms

**When This Breaks:** 10M+ entries (move to Qdrant in Phase 2)

**When Qdrant Happens:** Phase 2 when:
- Have embeddings model running (Jetson GPU)
- Need semantic search (similar meaning, not keyword)
- Revenue supports infrastructure

### COLD MEMORY (Archive & Audit Trail)
**Decision:** Gzip-Compressed JSONL Archives + SQLite Metadata Index

**Format:** `archive_YYYY_MM_DD.jsonl.gz` (daily files)
**Metadata:** SQLite table with archive references
**Not:** S3, Google Cloud Storage, data lakes
**Cost:** $0 (just disk space)

**Structure:**
```
/memory/archive/
  ├── archive_2025_12_18.jsonl.gz
  ├── archive_2025_12_17.jsonl.gz
  └── archive_2025_12_01.jsonl.gz

SELECT * FROM archive_metadata WHERE date >= '2025-12-01' AND agent_id = 'agent-123'
// Returns references to which archive file contains data
```

**Retention:** Keep all (immutable audit trail)
**Cost:** ~100KB per day per agent (compress 100:1 ratio)

---

## Search & Retrieval

### Phase 1: Simple Full-Text Search
**Technology:** SQLite FTS5
```python
INSERT INTO memory_fts(rowid, content) VALUES (memory.id, memory.content)
SELECT * FROM memory_fts WHERE memory_fts MATCH 'keyword AND another'
```

**Performance:** <100ms for 100K entries
**Cost:** $0

### Phase 2: Semantic Search (Deferred)
**Technology:** Qdrant + embeddings
**When:** Phase 2 (Jetson + GPU available)
**Why deferred:** No GPU on laptop, Phase 1 keyword search sufficient

---

## Agent Runtime

### Core Framework: Python Processes + Async
**Technology:** Python asyncio + multiprocessing
**Not:** Kubernetes, Docker Swarm, systemd
**Cost:** $0

**Agent Lifecycle:**
```python
class Agent:
    async def run(self):
        while not self.terminated:
            await self.step()
            await asyncio.sleep(0.1)

# Main orchestrator
agents = {}
tasks = [asyncio.create_task(agent.run()) for agent in agents.values()]
await asyncio.gather(*tasks)
```

**Why NOT Kubernetes:** 
- Laptop can't run K8s efficiently
- Jetson can, but not until Phase 2
- Simple process management is sufficient for <5 agents
- K8s adds 50+ MB overhead per node

**When K8s Makes Sense:** Phase 4 (when running 20+ agents across multiple machines)

### Orchestration: Central Coordinator Agent
**Technology:** Single Python process
**Role:** 
- Listens for directives
- Spawns specialized agents
- Routes work between agents
- Monitors health
- Persists state to memory

**NOT:** Service mesh, API gateway, complex networking

---

## API Layer

### HTTP Control Interface
**Technology:** FastAPI (already used in Echo)
**Endpoints:**
```
POST /agents/create          # new agent
GET  /agents/{id}/status     # check status
POST /agents/{id}/directive  # assign work
GET  /agents/{id}/memory     # read memory
POST /agents/{id}/terminate  # stop agent
```

**Cost:** $0 (FastAPI included in dependencies)
**Performance:** ~50ms per request

**Why FastAPI:**
- Already integrated with Echo
- Async-native (fits agent model)
- Zero new dependencies
- Fast enough for this use case

---

## Logging & Observability

### Phase 1: File-Based Logging
**Technology:** Python `logging` module + structured JSON output
**Format:** JSONL to disk
```python
logger.info(json.dumps({
    'agent_id': agent.id,
    'event': 'directive_accepted',
    'goal': directive.goal,
    'timestamp': datetime.now().isoformat()
}))
```

**Storage:** `logs/agents_YYYY_MM_DD.jsonl`
**Retention:** Keep all (searchable archive)
**Cost:** $0

### Phase 2: Metrics & Dashboards
**When:** Phase 2
**Technology:** Prometheus (optional) + simple web UI
**Why deferred:** Simple logging sufficient for Phase 1

---

## Testing

### Framework: pytest
**Technology:** pytest + fixtures
**Coverage:** Unit + integration tests
**Not:** Complex mocking, Mockito, etc.

**Example:**
```python
@pytest.mark.asyncio
async def test_agent_accepts_directive():
    agent = BaseAgent("test-1", config)
    directive = AgentDirective(goal="test goal")
    result = agent.accept_directive(directive)
    assert result['status'] == 'accepted'
```

**Cost:** $0 (pytest included)

---

## Models & Inference

### LLM: Ollama (Local)
**Technology:** Ollama + qwen:3b or mistral:7b
**Not:** OpenAI API (too expensive), Remote GPU (no cloud budget)
**Cost:** $0 (open-source)

**When:** Phase 1 development + Phase 2 deployment
**Why:** Free, runs locally, no API costs

**For Code Generation:** gpt-4o (external resource, not core infra)

---

## Dependency Philosophy

### Minimize External Dependencies
**Allowed:**
- FastAPI (HTTP)
- sqlalchemy (optional, stick with sqlite3)
- pydantic (data validation)
- httpx (HTTP client)

**Not Allowed:**
- Redis (external process)
- PostgreSQL (external DB)
- Elasticsearch (external search)
- Message brokers (Kafka, RabbitMQ)
- Load balancers (nginx, HAProxy)
- Monitoring platforms (Datadog, New Relic)

**Justification:** $0 cost, single-machine deployment

---

## Scalability Path

### Phase 1 Limits
- Max 3-5 agents (laptop resources)
- Max 100K memory entries (SQLite soft limit)
- Max 1000 directives/day (reasonable throughput)

### Upgrade Path When Needed
| Resource | Phase 1 Limit | Phase 2 (Jetson) | Phase 3+ (Cloud) |
|----------|---------------|------------------|------------------|
| Agents | 3-5 | 20-50 | 100+ |
| Memory | 100K | 10M | 1B+ |
| Throughput | 1K/day | 100K/day | 1M/day |
| Search | Keywords | Semantic | Distributed |
| Cost | $0 | $0-20/mo | $50-500/mo |

**Key:** Each upgrade is adopted WHEN revenue justifies cost

---

## Decision Reversibility

### Reversible (Can change later):
- ✅ SQLite → PostgreSQL (schema migration possible)
- ✅ JSON files → Qdrant (re-embed everything)
- ✅ Local models → Cloud APIs (swap inference layer)
- ✅ Python processes → Kubernetes (containerize + orchestrate)

### Not Reversible (Choose carefully):
- ❌ Agent framework (LangGraph vs CrewAI - affects core design)
- ❌ Memory schema (changes to core model are expensive)
- ❌ API contract (exposed endpoints are locked in)

**Action:** Make irreversible decisions consciously, document reasoning

---

## Alternatives Considered & Rejected

### Redis vs. In-Memory Dict
- **Rejected:** Redis
- **Reason:** Laptop can't sustain separate process; insufficient ROI
- **Revisit:** Phase 2 when Jetson available

### PostgreSQL vs. SQLite
- **Rejected:** PostgreSQL
- **Reason:** Requires external process; laptop can't sustain
- **Revisit:** Phase 3+ when cloud infrastructure exists

### Kubernetes vs. Python Processes
- **Rejected:** Kubernetes
- **Reason:** 50MB overhead per node; insufficient agents to justify
- **Revisit:** Phase 4 when 20+ agents across 3+ machines

### OpenAI API vs. Local Models
- **Rejected:** OpenAI (for core inference)
- **Reason:** $15-30/month per agent; $0 budget
- **Accepted:** gpt-4o for development (external resource, not core system)

---

## Success Metrics for Tech Stack

1. **Phase 1 (Laptop):** All agents operational without external services
2. **Phase 2 (Jetson):** 20+ agents running 24/7, memory search <100ms
3. **Phase 3 (Hybrid):** Can survive Jetson failure, auto-failover to cloud
4. **Phase 4 (Scaling):** Can deploy to kubernetes without rewrite

**If any metric fails:** Revisit technology decision for next phase

