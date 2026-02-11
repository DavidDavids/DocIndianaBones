<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory/README.md
PROCESSED: 2026-01-17T16:55:26.237404
NOTE: Original source file may no longer exist at this location.
-->

# Memory System: Multi-Tier Persistence

> **TAGS**: memory/architecture (1.00), technical_architecture/implementation (0.80), operations/deployment (0.20)

> **TYPE**: ambiguous

# Memory System: Multi-Tier Persistence

**Status:** 🟡 Operational (tiering in progress)  
**Location:** `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory/`  
**Purpose:** Fast + durable + scalable memory for agent context and task results

---

## What Does This Do?

The **Memory System** provides three tiers of data storage optimized for different access patterns:

1. **Working Memory** - Fast, temporary (seconds to hours)
   - Used for: Active task context, agent scratch space, recent results
   - Storage: Redis or in-process cache
   - Speed: Sub-millisecond

2. **Persistent Memory** - Durable, queryable (hours to months)
   - Used for: Task results, agent history, training data
   - Storage: SQLite (dev) → PostgreSQL (production)
   - Speed: Milliseconds

3. **Archive Memory** - Long-term, cost-effective (months to years)
   - Used for: Historical data, backups, analytics
   - Storage: S3 or cloud storage
   - Speed: Seconds

---

## Architecture

```
┌──────────────────────────────────────┐
│   Agent Task System (agent_task_system/)
│   - Creates tasks
│   - Needs context
└──────────────────┬───────────────────┘
                   │ saves/retrieves
                   ▼
┌──────────────────────────────────────┐
│         Memory FastAPI (Memory/)      │
│  GET/POST /api/v1/memory/*           │
└──────────────────┬───────────────────┘
                   │
    ┌──────────────┼──────────────┐
    │              │              │
    ▼              ▼              ▼
WORKING      PERSISTENT      ARCHIVE
(Redis)      (PostgreSQL)     (S3)
```

**API:**
```
FastAPI Application (app/main.py)
├── GET  /api/v1/health                    - Service is running
├── GET  /api/v1/ready                     - Service is ready
├── POST /api/v1/memory/write              - Save to memory
├── GET  /api/v1/memory/read/{key}         - Retrieve from memory
├── GET  /api/v1/memory/search             - Query memory
└── POST /api/v1/memory/tier               - Move between tiers
```

---

## Core Components

### 1. FastAPI Application (`app/main.py`)

Provides HTTP endpoints for memory operations:

```python
@app.get("/api/v1/health")
async def health():
    """Health check - is service responding?"""
    return JSONResponse({"status": "healthy"})

@app.get("/api/v1/ready")
async def readiness():
    """Readiness check - can it handle requests?"""
    return JSONResponse({"ready": True, "storage": MEMORY_STORAGE_PATH})
```

**Environment Variables:**
```
MEMORY_STORAGE_PATH    = /data/memory.json        # Where persistent data lives
MEMORY_INDEX_DIR       = /data/index              # Where search indexes stored
MEMORY_ARCHIVE_BUCKET  = s3://haiberdyn-archive   # S3 bucket for archive
MEMORY_MAX_WORKING     = 1gb                      # Max working memory size
MEMORY_TTL_WORKING     = 3600                     # Working memory expiry (seconds)
MEMORY_TTL_PERSISTENT  = 2592000                  # Persistent TTL (30 days)
```

---

## How Each Tier Works

### Working Memory (Fast Cache)

**Purpose:** Store temporary context during task execution  
**Typical Lifespan:** 5 minutes to 2 hours  
**Example Use:** Agent working on task stores intermediate results

```python
# How agents use working memory
async with httpx.AsyncClient() as client:
    # Save intermediate result
    await client.post(
        "http://memory:8000/api/v1/memory/write",
        json={
            "key": "task-123-analysis",
            "value": {
                "progress": 0.5,
                "intermediate_findings": [...],
                "next_steps": [...]
            },
            "tier": "working",
            "ttl_seconds": 3600
        }
    )
```

**Storage Options:**
- Redis (distributed, fast, for production)
- In-process Python cache (simple, single-machine)

**TTL Policy:** Expires after configured time, automatic cleanup

---

### Persistent Memory (Durable Storage)

**Purpose:** Store task results, agent history, training data  
**Typical Lifespan:** Hours to months  
**Example Use:** After task completes, save full results and metrics

```python
# Save completed task to persistent memory
async with httpx.AsyncClient() as client:
    await client.post(
        "http://memory:8000/api/v1/memory/write",
        json={
            "key": "task-123-results",
            "value": {
                "task_id": "task-123",
                "status": "completed",
                "duration_seconds": 1847,
                "metrics": {
                    "files_created": 5,
                    "tests_passed": 42,
                    "code_quality": 8.7
                },
                "results": {...},
                "completed_at": "2025-12-22T15:30:00Z"
            },
            "tier": "persistent"
        }
    )
```

**Storage:**
- SQLite (development, small deployments)
- PostgreSQL (production, scalable)

**Query Capabilities:** Full SQL queries on indexed fields

**TTL Policy:** Configurable retention (default 30 days)

---

### Archive Memory (Long-Term Storage)

**Purpose:** Keep historical data for analytics and compliance  
**Typical Lifespan:** Months to years  
**Example Use:** End of month, move task data to S3

```python
# Move old data to archive
async with httpx.AsyncClient() as client:
    await client.post(
        "http://memory:8000/api/v1/memory/tier",
        json={
            "keys": ["task-123-*", "agent-data-*"],
            "from_tier": "persistent",
            "to_tier": "archive",
            "filter": {
                "completed_at": {"before": "2025-11-22"}
            }
        }
    )
```

**Storage:** S3 or compatible (MinIO, etc.)

**Compression:** Stored as gzipped JSON for cost efficiency

---

## Usage Examples

### Example 1: Agent Saving Work in Progress

```python
import httpx
import json

async def agent_working_loop():
    async with httpx.AsyncClient() as client:
        # Start task - save to working memory
        await client.post(
            "http://memory:8000/api/v1/memory/write",
            json={
                "key": f"task-{task_id}-checkpoint",
                "value": {
                    "status": "analyzing_files",
                    "files_processed": 15,
                    "errors": [],
                    "checkpoint": "line_1847"
                },
                "tier": "working",
                "ttl_seconds": 7200  # 2 hours
            }
        )
        
        # Do work...
        
        # Task complete - move to persistent
        await client.post(
            "http://memory:8000/api/v1/memory/write",
            json={
                "key": f"task-{task_id}-final",
                "value": {
                    "status": "completed",
                    "duration_seconds": 847,
                    "results": {
                        "metrics": {...},
                        "files_created": [...],
                        "recommendations": [...]
                    }
                },
                "tier": "persistent"
            }
        )
```

### Example 2: Querying Agent History

```python
# Find all tasks completed by researcher-1 in last 7 days
response = await client.get(
    "http://memory:8000/api/v1/memory/search",
    params={
        "tier": "persistent",
        "query": {
            "agent_id": "researcher-1",
            "completed_at": {"after": "2025-12-15"}
        }
    }
)
results = response.json()
print(f"Found {len(results)} completed tasks")
for task_result in results:
    print(f"  - {task_result['key']}: {task_result['metrics']}")
```

### Example 3: Memory Tiering (Automatic)

```python
# System automatically moves data based on age and access patterns
# Configuration:
# - Working memory data > 24 hours → move to persistent
# - Persistent data > 30 days → move to archive
# - Can also be triggered manually:

await client.post(
    "http://memory:8000/api/v1/memory/tier",
    json={
        "keys": ["*"],  # All keys matching pattern
        "from_tier": "persistent",
        "to_tier": "archive"
        "filter": {
            "created_at": {"before": "2025-11-22"}
        }
    }
)
```

---

## Docker Deployment

### Build Image

```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory
docker build -t substrate-memory:latest .
```

### Run Container

```bash
docker run -d \
  --name substrate-memory \
  -p 8000:8000 \
  -e MEMORY_STORAGE_PATH=/data/memory.json \
  -e MEMORY_INDEX_DIR=/data/index \
  -v memory-data:/data \
  substrate-memory:latest
```

### Check Health

```bash
curl http://localhost:8000/api/v1/health
# {"status": "healthy"}

curl http://localhost:8000/api/v1/ready
# {"ready": true, "storage": "/data/memory.json"}
```

---

## Configuration

### Environment Variables

| Variable | Default | Purpose |
|----------|---------|---------|
| `MEMORY_STORAGE_PATH` | `/data/memory.json` | Persistent storage location |
| `MEMORY_INDEX_DIR` | `/data/index` | Full-text search index directory |
| `MEMORY_ARCHIVE_BUCKET` | `s3://haiberdyn-archive` | S3 bucket for archive tier |
| `MEMORY_MAX_WORKING` | `1gb` | Maximum working memory size |
| `MEMORY_TTL_WORKING` | `3600` | Working tier TTL in seconds (1 hour) |
| `MEMORY_TTL_PERSISTENT` | `2592000` | Persistent tier TTL in seconds (30 days) |
| `REDIS_HOST` | `localhost` | Redis connection (if using Redis) |
| `REDIS_PORT` | `6379` | Redis port |

### Storage Backend Selection

**Development (Single Machine):**
```
MEMORY_BACKEND=memory
MEMORY_STORAGE_PATH=/tmp/memory.json
```

**Production (Small Deployment):**
```
MEMORY_BACKEND=sqlite
MEMORY_STORAGE_PATH=/data/memory.db
REDIS_HOST=redis-server
```

**Production (Large Deployment):**
```
MEMORY_BACKEND=postgresql
DATABASE_URL=postgresql://user:pass@db-server/memory
REDIS_HOST=redis-cluster
ARCHIVE_BACKEND=s3
AWS_BUCKET=haiberdyn-archive
```

---

## Current Implementation Status

| Feature | Status | Notes |
|---------|--------|-------|
| Working tier (cache) | ✅ | Basic implementation |
| Persistent tier (DB) | ✅ | SQLite working, PostgreSQL ready |
| Archive tier (S3) | 🟡 | Designed, implementation in progress |
| Health checks | ✅ | `/health` and `/ready` endpoints |
| TTL/expiration | ✅ | Automatic cleanup implemented |
| Search/query | ✅ | Basic full-text search |
| Tiering API | 🟡 | Manual tiering works, auto-tiering partial |
| Backup/restore | 🟡 | Backup design ready, restore in progress |
| Monitoring | 🟡 | Basic metrics, detailed dashboards pending |

---

## Limitations 🟡

1. **No distributed cache** - Redis support designed but not tested at scale
2. **Limited query language** - Only basic key/value and full-text search
3. **No encryption at rest** - Planned for next phase
4. **No compression** - Raw storage, not optimized for archive
5. **Basic authentication** - Service assumes internal network
6. **Single-region** - Archive assumes single S3 bucket
7. **Manual tiering** - Automatic promotion rules not yet implemented

---

## Integration with Other Components

```
agent_task_system/
    ├─ Creates tasks
    └─ Needs context
         ▼
    Memory API
         ▼
ToolShed/
    ├─ Tools store results
    └─ Tools read context
         ▼
    Memory stores tool outputs
```

**Flow:**
1. TaskManager creates task
2. Agent retrieves context from working memory
3. Agent executes tools via ToolShed
4. Tools store intermediate results in working memory
5. Task completes, final results → persistent memory
6. Old data → archive automatically (when implemented)

---

## File Structure

```
Memory/
├── README.md                    ← YOU ARE HERE
├── app/
│   ├── __init__.py
│   └── main.py                  - FastAPI application
├── Dockerfile                   - Container definition
├── requirements.txt             - Python dependencies
└── [Future]
    ├── storage/
    │   ├── memory_backend.py
    │   ├── sqlite_backend.py
    │   └── s3_backend.py
    ├── tiering/
    │   └── auto_tiering.py
    └── encryption/
        └── encryption.py
```

---

## Next Steps

**Immediate (Sprint 3):**
- [ ] Implement PostgreSQL backend
- [ ] Add automatic tiering logic
- [ ] Implement S3 archive backend
- [ ] Add data compression

**Short-term (Sprint 4):**
- [ ] Redis cache layer
- [ ] Query language (SQL-like DSL)
- [ ] Backup/restore procedures
- [ ] Monitoring dashboard

**Medium-term (Sprint 5+):**
- [ ] Encryption at rest
- [ ] Multi-region support
- [ ] Advanced indexing
- [ ] Analytics queries

---

## Testing

```bash
# Run memory system tests (when available)
docker run substrate-memory pytest

# Manual testing
curl -X POST http://localhost:8000/api/v1/memory/write \
  -H "Content-Type: application/json" \
  -d '{"key": "test", "value": {"data": 123}, "tier": "working"}'

curl http://localhost:8000/api/v1/memory/read/test
```

---

## Related Documentation

- [Parent: Substrate/README.md](../README.md)
- [Sibling: agent_task_system/README.md](../agent_task_system/README.md) - Task execution
- [Sibling: ToolShed/README.md](../ToolShed/README.md) - Tool result storage
- [Architecture: PHASE_3_ARCHITECTURE_DESIGN.md](../docs/PHASE_3_ARCHITECTURE_DESIGN.md)

---

## Questions?

- **Where is my data stored?** → See "Architecture" and "Storage Backend Selection"
- **How do I save task results?** → See "Persistent Memory" section
- **When does data get deleted?** → See "TTL Policy" in each tier section
- **Can I query my data?** → Yes, via `/api/v1/memory/search` endpoint
- **How do I move data between tiers?** → See "Example 3: Memory Tiering"

---

**Last Updated:** December 22, 2025  
**Current Version:** 0.1.0

