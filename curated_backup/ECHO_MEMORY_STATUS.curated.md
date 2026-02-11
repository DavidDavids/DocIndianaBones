<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/ECHO_MEMORY_STATUS.md
PROCESSED: 2026-01-17T04:30:17.412852
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/architecture (1.00), operations/implementation (0.80), security/governance (0.20)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo Memory - Current Status & Architecture

**Always update this file after significant changes. See README.md for file organization.**

## File Organization
- Active files: This directory root (6 files)
- Legacy/archive: `ARCHIVE/` subdirectory (15+ files)
- See `README.md` for details

## Development Cleanup Reminder
After debugging with Playwright or screenshots:
- Move all debug images to `screenshots/` folder
- Delete after debugging complete
- Do NOT commit to root directory

### 3. Context Files Are Source of Truth
- Chat summaries may be incomplete or stale
- Local files are always current
- If conflict: **local files win**

### 4. Never Rely On
- Previous conversation history alone
- User remembering what happened
- Copilot's last response accuracy


<!-- BLOCK_SEPARATOR -->

# ECHO MEMORY - CURRENT STATUS

## Architecture (Latest)

### Pipeline Service Location
- **CURRENT**: Served from Echo Admin `/pipeline` endpoint (port 5000)
- **PREVIOUS**: Was in Echo Memory (port 8000) ❌ DEPRECATED
- **RATIONALE**: Consolidated UI/config service - Echo Admin acts as control plane
- **NOTE**: `/Pipes/` directory is **NOT USED** - code copied to Echo Admin on build
- **IMPLEMENTATION**: Echo Admin Dockerfile copies `/Pipes/echo_memory_filter.py` on build, serves at `/pipeline`

### Function Installation in Open WebUI
- **Method**: URL-based import: Open WebUI → Settings → Functions → "+" → `http://echo-admin:5000/pipeline`
- **Config Storage**: Open WebUI database (NOT synced to files)
- **Code Changes Require**: 
  1. Update `/Pipes/echo_memory_filter.py`
  2. Rebuild echo-admin: `docker compose up -d --no-deps --build echo-admin`
  3. Delete old filter: Open WebUI Settings → Functions → Echo Memory → Delete
  4. Reinstall from pipeline URL
  5. Configure valves
- **Known Issue**: Cached old code until reinstall - requires full delete+reinstall cycle

### Valve Configuration (Must Be Set)
- **Agent Id**: `agent-de2551e0` (your EchoOne agent)
- **Echo Memory Url**: `http://echo-memory:8000` (internal Docker network)
- **Enable Auto Memory**: `true` (default)
- **Enable Intelligent Memory**: `true` (embeddings)
- **Ollama Url**: `http://ollama:11434`

---

## Storage & Indexing

### Memory Keys (Relational Context)
```
user.name         → "The user's name is David"
ai.name           → "The AI assistant's name is Echo"
ai.role           → "The AI assistant is a research assistant specializing in AI systems"
person.sarah      → "Sarah is the user's manager at HaiberDyn"
person.mike       → "Mike works on the research team with the user"
```

### Index Strategy (Smart Summarization)
- **Stored**: Full text preserved (100%)
- **Indexed**: Concepts only (50-70% size reduction)
  - Removes: articles, prepositions, pronouns, question words
  - Keeps: proper nouns, key verbs, long words (7+ chars)
- **Retrieved**: Full text always returned

### Embeddings
- **Model**: `mxbai-embed-large` via Ollama
- **Use**: Importance scoring (1-10) and semantic search
- **Keep Alive**: 10m (prevents cold starts, models stay resident)

---

## Services & Networking

```
echo-memory:8000      (Internal API, port 9000 external via docker-compose)
echo-admin:5000       (UI + pipeline server)
open-webui:3000       (Chat interface)
ollama:11434          (LLM + embeddings)
```

### Echo Admin Proxy Routes (IMPORTANT)
Echo Admin proxies these endpoints to echo-memory:
- `/api/v1/load` - Retrieve memory by key
- `/api/v1/store` - Store memory
- `/api/v1/search` - Semantic search
- `/api/v1/delete` - Delete memory

Without these proxies, UI calls fail with "Unexpected token '<'" (getting HTML error page).

---

## Authentication

### Internal (within Docker network)
- **Method**: `?agent_id_param=agent-de2551e0` query parameter
- **Used by**: Echo Admin UI, filters, internal tools
- **Simple**: No encryption needed

### External (future)
- **Method**: `X-Agent-API-Key` header (encrypted)
- **Status**: NOT YET IMPLEMENTED

---

## Current Issues & Status

### ✅ FIXED - Echo Admin UI "[Error loading]"
- **Was**: All memories showed "[Error loading]"
- **Cause**: `/api/v1/load` not proxied in Echo Admin → requests went to wrong port
- **Fix**: Added proxy routes in `Echo_Admin/app.py`
- **Verified**: Using Playwright, memories now display with VALUE + METADATA

### ✅ FIXED - Memory Extraction (Facts)
- Extracts user name, AI name/role, relationships
- Uses relational context (user./ai./person.)
- Embedding-based importance scoring (1-10)
- Verified storing in Echo Memory database

### ⏳ IN PROGRESS - Memory Recall (Injection)
- **Extract works**: Facts stored in database ✓
- **Search works**: API returns matches ✓
- **Injection broken**: Filter inlet not searching/injecting in Open WebUI ✗
- **Current debug**: Added logging, need filter reinstall to pick up code changes
- **Issue**: Filter caching in Open WebUI, requires delete+reinstall to reload

### 🔧 NEXT STEPS (Priority Order)
1. Delete and reinstall Echo Memory filter (pick up debug code)
2. Send "What's my name?" in NEW chat
3. Check logs for search/injection debug output
4. If still not working: debug inlet() method in filter
5. Investigate Open WebUI API for programmatic function management

---

## Programmatic Function Management (TODO)

**Goal**: Automate filter installation/configuration via API instead of manual clicks

**Investigation Areas**:
- Open WebUI endpoint: `/app/backend/open_webui/routers/functions.py`
- Query Open WebUI DB programmatically
- Installation endpoint (if REST available)
- Valve update endpoint (if REST available)

**Benefit**: Deploy filter updates without manual reinstall cycle

---

## Deprecated Items (DO NOT USE)

❌ `/Pipes/` directory - Code no longer sourced from here  
❌ Echo Memory pipeline endpoint `/api/v1/pipeline` - Moved to Echo Admin  
❌ Manual function.py copy/paste into Open WebUI - Use URL import  
❌ `Auto Store` valve - Not functional, use `Enable Intelligent Memory`  
❌ External API key authentication - Simplified to agent_id_param internally  

---

## Files to Review

- `local_instructions/COPILOT_LOCAL_OPERATIONS.md` - Operational procedures
- `local_instructions/agent_refresh.md` - Vision and long-term strategy
- `local_instructions/FEATURE_STATUS_INTERNAL.md` - Feature matrix
- `Echo_Admin/app.py` - Proxy routes, Flask app
- `Pipes/echo_memory_filter.py` - Filter implementation (v2.0 with embeddings)
- `Echo_Memory/memory/summarizer.py` - Smart summarization logic

---

## Agent Authentication (Consolidated from ARCHIVE/AGENT_AUTHENTICATION_COMPLETE.md)

### Overview
Secure agent authentication prevents unauthorized access and agent impersonation through cryptographically-signed API keys.

### Agent Management API
- **Endpoints**:
  - `POST /api/v1/agents` - Create agent and receive API key (one-time)
  - `GET /api/v1/agents` - List all registered agents
  - `GET /api/v1/agents/{agent_id}` - Get agent details
  - `DELETE /api/v1/agents/{agent_id}` - Delete agent and revoke access

### API Key System
- **Format**: `ema_{base64_urlsafe(agent_id|signature|secret)}`
- **Features**:
  - Cryptographically secure with `secrets` module
  - Agent ID embedded in key (prevents impersonation)
  - SHA256 hash storage (no plaintext keys)
  - One-time visibility (shown only on creation)
  - Automatic validation on all memory operations

---

## Connector Features (Consolidated from ARCHIVE/CONNECTOR_FEATURES.md)

### Core Settings
| Valve | Default | Description |
|-------|---------|-------------|
| **ECHO_MEMORY_URL** | `http://echo-memory:8000` | Echo Memory API endpoint URL |
| **ENABLE_AUTO_MEMORY** | `true` | Automatically inject relevant memories into conversations |
| **SEARCH_LIMIT** | `5` | Maximum number of memories to inject as context |

### Namespace Behavior
When `USE_USER_NAMESPACE` is enabled, the connector automatically builds hierarchical namespaces:
```
[AGENT_ID]:[user:USER_EMAIL]:[namespace]
```
**Examples:**
```
agent1:user:alice@example.com:project1
agent1:user:bob@example.com:project2
```

---

## Critical Architecture Decisions (Consolidated from ARCHIVE/CRITICAL_DECISIONS.md.deprecated)

### Pipeline Service Location
- **CURRENT**: Served from Echo Admin `/pipeline` endpoint (port 5000)
- **PREVIOUS**: Was in Echo Memory (port 8000)
- **RATIONALE**: Consolidated UI/config service - Echo Admin acts as control plane
- **NOTE**: `/Pipes/` directory is **DEPRECATED** - do NOT depend on `/Pipes/*` for anything
- **IMPLEMENTATION**: Echo Admin copies `/Pipes/echo_memory_filter.py` on build, serves at `/pipeline`

### Storage Model
- **Full text stored**: No summarization/loss on write
- **Smart summary indexed**: Key concepts only (50-70% smaller)
- **Perfect retrieval**: Original text returned always

### Memory Keys with Relational Context
```
user.name         → "The user's name is David"
ai.name           → "The AI assistant's name is Echo"
ai.role           → "The AI assistant is a research assistant"
person.sarah      → "Sarah is the user's manager"
person.mike       → "Mike works with the user"
project.current   → "Working on HaiberDyn research lab"
```


