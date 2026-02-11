<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/echo/memory/README.md
PROCESSED: 2026-01-17T16:55:28.671311
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/implementation (1.00), technical_architecture/architecture (0.60), agent/philosophy (0.40)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# Echo_Memory

> A lightweight, persistent memory engine with semantic search capabilities for intelligent agent systems.

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## Echo_Memory — A Practical Approach to Memory for Agents

Echo_Memory didn't come from a grand theory. It came from something much simpler: after working with LLMs long enough, I kept losing important details to short context windows. Plans disappeared, decisions evaporated, and conversations lost their thread. It became clear that if an agent was ever going to behave with any real continuity, it needed a way to hold onto the things that mattered — the echoes of its past work — without relying on fragile prompts or giant context windows.

Echo_Memory is my attempt to build that.

It isn't trying to mimic human memory or claim any deep cognitive insight. It's just a small, practical system that lets an agent remember what's important, carry forward its own history, and stay oriented across longer spans of time.

### Core Principles

#### 1. Memory should be visible and understandable  
Everything Echo_Memory stores lives in plain JSON. You can open it, inspect it, edit it, or back it up. There's no hidden state.

#### 2. Memory should grow gradually, not endlessly  
Instead of dumping everything into a vector store, Echo_Memory keeps small, structured entries. Pipelines can summarize or consolidate them so the system doesn't drown in its own history.

#### 3. Memory should help the agent stay grounded  
Tasks, summaries, observations, and decisions can all be stored. This gives the agent a sense of continuity — a way to pick up where it left off.

#### 4. Memory should be flexible  
Echo_Memory doesn't force a single strategy. It supports raw text, structured objects, summaries, and long‑term consolidated knowledge.

#### 5. Memory should be model‑agnostic  
It works with any LLM backend. If you change models, the memory stays intact.

#### 6. Memory should be shaped by the agent, not just the developer  
While you *can* store things manually, the agent can also ask the model:  
"Given this interaction, what is worth remembering?"  
This lets the system maintain tasks, plans, commitments, summaries, and long‑term knowledge. Pipelines can refine or reorganize memory over time.

### Recognition as the doorway to deeper recall

One idea that shaped Echo_Memory is that recognition often comes before recall. Humans don't always remember something outright — but when we see a familiar detail, it triggers deeper memories. A name, a phrase, a location, a pattern… these small cues help us retrieve the larger story behind them.

Echo_Memory tries to give agents a similar ability. It stores small, structured entries that act as "recognition cues." When the agent encounters something related, it can search, retrieve, summarize, or expand based on those cues. This helps bridge the gap between short‑term model context and longer‑term continuity.

### Why this exists

Echo_Memory fills a gap between short‑term context windows, long‑term vector databases, and the real needs of an agent that works over hours, days, or weeks. It's not trying to be a perfect memory system. It's just trying to give an agent a way to hold onto the things that matter — the echoes of its past work — so it can build on them instead of starting over every time the context resets.

---

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Features](#features)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Memory Operations](#memory-operations)
- [Configuration](#configuration)
- [Testing](#testing)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Development](#development)
- [License](#license)

---

## Overview

**Echo_Memory** is the core memory engine for the Echo system, a multi-agent AI orchestration platform. It provides persistent, searchable key-value storage with semantic indexing powered by Whoosh full-text search.

### Design Principles

- **Lightweight**: Minimal dependencies, fast startup, container-ready
- **Deterministic**: Predictable behavior across environments
- **Safe**: Graceful error handling, never crashes user applications
- **Extensible**: Modular architecture supports pipelines, indexing, and orchestration

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   FastAPI HTTP Server                    │
│            (api_server.py - Port 8000/9000)             │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│                  Memory Client API                       │
│            (memory/client.py - Facade)                  │
└─┬──────────────────┬──────────────────┬─────────────────┘
  │                  │                  │
┌─▼────────┐  ┌─────▼──────┐  ┌────────▼────────┐
│ Store    │  │  Selector  │  │    Indexer      │
│ (JSON)   │  │  (Search)  │  │    (Whoosh)     │
└──────────┘  └────────────┘  └─────────────────┘
```

---

## Features

- ✅ **Persistent Storage**: JSON-backed key-value store
- ✅ **Semantic Search**: Full-text search with Whoosh indexing
- ✅ **HTTP REST API**: FastAPI server with OpenAPI docs
- ✅ **Docker Ready**: Complete containerization
- ✅ **Python Client**: Native Python library
- ✅ **Test Coverage**: 67+ passing tests

---

## Quick Start

### Docker (Recommended)

\`\`\`bash
# Start all services
docker compose up -d

# Test the API
curl http://localhost:9000/api/v1/health

# Access docs: http://localhost:9000/docs
\`\`\`

### Local Development

\`\`\`bash
cd Echo_Memory
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest tests/ -v
python api_server.py
\`\`\`

---

## Usage

### HTTP API Examples

#### Store a Value
\`\`\`bash
curl -X POST http://localhost:9000/api/v1/store \\
  -H "Content-Type: application/json" \\
  -d '{"key": "note1", "value": "Important meeting notes"}'
\`\`\`

#### Search Memory
\`\`\`bash
curl -X POST http://localhost:9000/api/v1/search \\
  -H "Content-Type: application/json" \\
  -d '{"query": "meeting"}'
\`\`\`

#### List All Keys
\`\`\`bash
curl http://localhost:9000/api/v1/list
\`\`\`

### Python Client

\`\`\`python
from memory.client import MemoryClient

client = MemoryClient()

# Store and search
client.store("key1", "value with content")
results = client.search("content")
print(results)
\`\`\`

---

## API Documentation

- **Swagger UI**: http://localhost:9000/docs
- **ReDoc**: http://localhost:9000/redoc
- **OpenAPI Spec**: [docs/openapi.json](docs/openapi.json)

See [docs/README.md](docs/README.md) for complete API documentation.

---

## Configuration

**File**: \`memory_config.json\`

\`\`\`json
{
  "storage_path": "memory.json",
  "use_indexing": true,
  "index_dir": "index"
}
\`\`\`

**Environment Variables**:
- \`API_HOST\`: Server bind address (default: 0.0.0.0)
- \`API_PORT\`: Server port (default: 8000)
- \`MEMORY_STORAGE_PATH\`: Storage file path
- \`MEMORY_INDEX_DIR\`: Index directory

---

## Testing

\`\`\`bash
# Run all tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=memory

# Specific tests
pytest tests/test_client.py -v
\`\`\`

**Coverage**: 67+ tests across all modules

---

## Troubleshooting

### Container Issues
\`\`\`bash
# Check logs
docker compose logs echo-memory

# Rebuild
docker compose up -d --build
\`\`\`

### API Issues
\`\`\`bash
# Health check
curl http://localhost:9000/api/v1/health

# Check storage
ls -la memory.json
\`\`\`

### Index Issues
\`\`\`bash
# Rebuild index
rm -rf index/
docker compose restart echo-memory
\`\`\`

---

## Open WebUI Integration

Echo Memory includes a **self-serve connector** that can be imported directly into Open WebUI with zero configuration.

### Quick Import

1. Open WebUI → Settings → Functions → "+ New Function"
2. Click "Import from URL"
3. Paste: `http://localhost:9000/api/v1/integrations/openwebui/connector`
4. Save and enable

✨ **Auto-configured!** The connector is pre-set with your API URL.

### How It Works

The `/api/v1/integrations/openwebui/connector` endpoint serves a complete Python Pipeline class that:
- **Stores memories**: `/store <namespace> <content>`
- **Searches memories**: `/search <query>`
- **Recalls recent**: `/recall`
- **Auto-injects context**: Relevant memories automatically added to conversations

### Architecture

```
┌──────────────┐
│  Open WebUI  │
└──────┬───────┘
       │ Import URL
       ▼
┌─────────────────────────────────────────────┐
│  /api/v1/integrations/openwebui/connector  │  ← Returns Python code
└─────────────────────────────────────────────┘
       │ Connector uses API
       ▼
┌─────────────────────────────────────────────┐
│  /api/v1/* (store, search, load, etc)      │  ← Memory operations
└─────────────────────────────────────────────┘
```

### Benefits

- ✅ **Zero configuration** - Works immediately
- ✅ **Self-contained** - No GitHub required
- ✅ **Version synced** - Connector matches API version
- ✅ **Airgap friendly** - Works offline/private networks
- ✅ **Auto-discovery** - API URL automatically configured

### Endpoint Details

**Path**: `/api/v1/integrations/openwebui/connector`  
**Method**: `GET`  
**Returns**: `text/plain; charset=utf-8`  
**Content**: Complete Python Pipeline class (~6.4 KB)  
**Tag**: `integrations` (see Swagger UI)

View in API docs: http://localhost:9000/docs#/integrations

---

## License

MIT License - See LICENSE file for details.

---

**Echo_Memory** - Persistent memory for intelligent agents 🧠

## Alignment with Agent_Context
- **Partially Incorporated**: Core principles of memory visibility, flexibility, and grounding are partially reflected in `General_Strategy.md` and `Collaboration_Principles.md`.

