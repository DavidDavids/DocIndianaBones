<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/README_3.md
PROCESSED: 2026-01-17T04:30:17.444577
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/architecture (1.00), security/implementation (0.80), technical_architecture/integration (0.20)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo_Memory - Persistent Memory Engine

> A lightweight, persistent memory service with semantic search for multi-turn AI agent conversations.

**Port**: 7700
**Type**: FastAPI HTTP service
**Language**: Python 3.12+
**Status**: Production ready (Phase 5+)

---

## Quick Overview

Echo_Memory is the core persistence layer for the Echo agent system. It stores key-value data with:
- ✅ Persistent JSON storage (survives restarts)
- ✅ Full-text semantic search via Whoosh
- ✅ HTTP REST API
- ✅ Multi-agent support with namespacing
- ✅ Metadata tracking (created, updated, last_accessed, access_count)

**What problem does it solve?**
LLM agents have context window limits. Echo_Memory lets agents remember across sessions by storing and retrieving important information.

---

## Project Structure

```
echo_memory/
├── README.md                    ← You are here
├── api_server.py               ← FastAPI server (main entry point)
├── memory_config.json          ← Runtime configuration
├── requirements.txt            ← Python dependencies
│
├── memory/                      ← Core engine
│   ├── __init__.py
│   ├── client.py               ← Python client interface
│   ├── store.py                ← JSON-based key-value store
│   ├── selector.py             ← Search/query logic
│   ├── indexer.py              ← Whoosh full-text indexing
│   ├── logger.py               ← Structured logging
│   ├── lexical.py              ← Text processing
│   ├── task_manager.py         ← Task lifecycle management (new)
│   └── admin_auth.py           ← Authentication helpers
│
├── tests/                       ← Test suite (67+ tests)
│   ├── test_store.py
│   ├── test_client.py
│   ├── test_indexer.py
│   └── ...
│
└── docs/                        ← API documentation
    └── openapi.json
```

---

## Running Locally

### Prerequisites
- Python 3.12+
- 2GB RAM
- 500MB disk space

### Development Setup

```bash
cd HaiberDyn_Substrate/echo_memory

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/ -v

# Start server (IMPORTANT: run from this directory)
python api_server.py
# Server runs on http://localhost:8000
# Data persists to: ./data/memory.json
# Index persists to: ./data/index/
```

### Configuration

Default `memory_config.json` (auto-created, edit to customize):
```json
{
  "persistence_enabled": true,
  "storage_path": "data/memory.json",
  "index_dir": "data/index",
  "use_indexing": true
}
```

**Development Mode Notes**:
- Data directory (`data/`) is created automatically on first run
- Storage path is relative to current working directory
- IMPORTANT: Run `python api_server.py` from the `echo_memory/` folder for proper persistence
- Data survives process restarts (persists to disk)

Environment variables override config file:
```bash
export MEMORY_STORAGE_PATH=/data/memory.json
export MEMORY_INDEX_DIR=/data/index
export MEMORY_USE_INDEXING=true
export API_HOST=0.0.0.0
export API_PORT=9000
```

---

## API Usage

**Store a value:**
```bash
curl -X POST http://localhost:9000/api/v1/store \
  -H "Content-Type: application/json" \
  -d '{"key": "user_identity", "value": "David - Product Manager"}'
```

**Search memory:**
```bash
curl -X POST http://localhost:9000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{"query": "manager product", "limit": 5}'
```

**Load value by key:**
```bash
curl -X POST http://localhost:9000/api/v1/load \
  -H "Content-Type: application/json" \
  -d '{"key": "user_identity"}'
```

**Full API docs**: http://localhost:9000/docs (Swagger UI)

---

## Integration with Echo System

### From Echo_Agent
```python
import requests

# Store memory
requests.post(
    "http://localhost:7700/api/v1/store",
    json={"key": "conversation_state", "value": "..."}
)

# Search memory
response = requests.post(
    "http://localhost:7700/api/v1/search",
    json={"query": "previous conversation"}
)
```

### From Echo_Admin
Admin UI proxies to this service at `http://localhost:7700`.

### In Docker
```bash
# Start with docker-compose
docker compose up -d echo-memory

# Check logs
docker compose logs -f echo-memory

# Test health
curl http://localhost:9000/api/v1/health
```

---

## Known Issues & Blockers

**BLOCKER 1: Memory Persistence** ✅ **FIXED**
- **Issue**: Data not persisting across service restarts
- **Status**: FIXED - changes committed
- **Root Cause**: Relative paths + missing directory creation
- **What Was Fixed**:
  - Updated default paths to `data/memory.json` and `data/index`
  - Added automatic directory creation in MemoryStore and api_server.py
  - Updated documentation with development setup notes
- **How to Verify**:
  ```bash
  cd HaiberDyn_Substrate/echo_memory
  python api_server.py
  # Store data: curl -X POST http://localhost:8000/api/v1/store -H "Content-Type: application/json" -d '{"key": "test", "value": "hello"}'
  # Ctrl+C to stop
  # Restart: python api_server.py
  # Load data: curl -X POST http://localhost:8000/api/v1/load -H "Content-Type: application/json" -d '{"key": "test"}'
  # Should return: {"status":"ok","data":"hello"}
  ```
- **Reference**: `HaiberDyn_Docs/BLOCKER_1_MEMORY_PERSISTENCE_FIX.md`

---

## Testing

Run full test suite:
```bash
pytest tests/ -v
```

Run specific test:
```bash
pytest tests/test_store.py -v
```

With coverage:
```bash
pytest tests/ --cov=memory --cov-report=html
```

---

## Deployment

For production deployment, see: `HaiberDyn_Docs/echo/deployment/DOCKER_GUIDE.md`

Key checklist:
- [ ] Volume mount configured for data persistence
- [ ] Storage path is absolute (not relative)
- [ ] Health check passes: `curl http://localhost:9000/api/v1/health`
- [ ] Memory.json exists and is writable
- [ ] Restart test: store data → restart service → verify data loads

---

## Key Files to Know

| File | Purpose | When to modify |
|------|---------|-----------------|
| `api_server.py` | HTTP API endpoints | Adding new API routes |
| `memory/store.py` | Core persistence logic | Changing storage format |
| `memory/selector.py` | Search/query | Improving search algorithms |
| `memory/indexer.py` | Full-text indexing | Tweaking Whoosh indexing |
| `memory_config.json` | Runtime settings | Changing storage paths |

---

## Data Model

### Store Format
```json
{
  "data": {
    "key1": "value1",
    "key2": "value2"
  },
  "metadata": {
    "key1": {
      "created": "2025-12-18T10:30:00Z",
      "updated": "2025-12-18T11:45:00Z",
      "last_accessed": "2025-12-18T12:00:00Z",
      "access_count": 5
    }
  }
}
```

### Task Storage (New)
Tasks stored in dedicated namespaces:
- `tasks:all` - All tasks
- `tasks:pending` - Queue of pending tasks
- `tasks:completed` - Completed/archived tasks
- `task:{task_id}` - Specific task with full history

See: `HaiberDyn_Docs/BLOCKER_3_TASK_STATE_TRACKING_FIX.md`

---

## Troubleshooting

**API won't start**
```bash
# Check logs
docker compose logs echo-memory

# Verify port not in use
lsof -i :9000

# Restart
docker compose restart echo-memory
```

**Memory not persisting**
```bash
# Check storage path
ls -la /data/memory.json

# Check config
cat memory_config.json

# See `BLOCKER_1_MEMORY_PERSISTENCE_FIX.md` for investigation steps
```

**Search not working**
```bash
# Rebuild index
rm -rf /data/index
docker compose restart echo-memory

# Re-index existing data
curl -X POST http://localhost:9000/api/v1/reindex
```

---

## Next Steps

1. **Fix BLOCKER 1**: Memory persistence (follow investigation guide)
2. **Implement Tasks**: Add TaskManager integration (BLOCKER 3)
3. **Performance**: Add caching layer for frequently accessed keys
4. **Monitoring**: Implement Prometheus metrics
5. **Security**: Add rate limiting and request validation

---

## Related Documentation

- **Architecture**: `HaiberDyn_Docs/architecture/MEMORY_MODEL.md`
- **Deployment**: `HaiberDyn_Docs/echo/deployment/DOCKER_GUIDE.md`
- **Blockers**: `HaiberDyn_Docs/BLOCKERS_IMPLEMENTATION_ROADMAP.md`
- **Full Docs**: `HaiberDyn_Docs/echo/memory/README.md` (detailed reference)

---

**Last Updated**: December 18, 2025
**Maintainer**: Claude (Haiku 4.5)
**Status**: Production ready, BLOCKER 1 pending fix

