<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/SYSTEM_INSTRUCTIONS.md
PROCESSED: 2026-01-17T04:30:17.451054
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/deployment (0.80), security/monitoring (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# 🎯 SYSTEM INSTRUCTIONS FOR COPILOT

**This file is pinned. Read it first in EVERY new conversation.**

## Golden Rule
**`local_instructions/` directory is the source of truth. Chat context is unreliable.**

## File Organization
See `local_instructions/README.md` for complete file organization and when to update each file.

## On Every New Conversation

### 1. Synchronize Context (MANDATORY)
```
Read in this order:
1. local_instructions/README.md (file organization)
2. local_instructions/ECHO_MEMORY_STATUS.md (current status)
3. local_instructions/SYSTEM_INSTRUCTIONS.md (this file - workflow)
4. local_instructions/COPILOT_LOCAL_OPERATIONS.md (if doing ops work)
5. local_instructions/agent_refresh.md (if decisions need context)
```

### 2. Understand What You Don't Know
- **Chat summaries are lossy** - details may be missing
- **Previous assumptions may be stale** - architecture changes
- **Deprecated items still exist in code** - must check local_instructions for current state

### 3. After Each Significant Work
- Update relevant file in `local_instructions/`
- Record decision, rationale, status
- Mark deprecated items clearly
- Preserve context for next agent

---

## Current Focus Areas

### Echo Memory Integration (ACTIVE)
- **Status**: Memory extraction ✅ | Recall injection ⏳
- **Latest Issue**: Filter caching prevents code changes from taking effect
- **Solution**: Delete + reinstall filter to reload
- **See**: `local_instructions/ECHO_MEMORY_STATUS.md`

### Programmatic Function Management (BLOCKED)
- Need to automate Open WebUI filter installation
- Currently manual: Click UI → Configure → Save
- Goal: Investigate Open WebUI API for REST-based management
- See: "TODO" section in ECHO_MEMORY_STATUS.md

### Pipeline Service Location (RESOLVED)
- Moved from Echo Memory to Echo Admin
- `/Pipes/` directory is deprecated
- Echo Admin copies code on build and serves at `/pipeline`
- See: "Deprecated Items" in ECHO_MEMORY_STATUS.md

---

## Key Commands

### Inspect Current Status
```bash
# Check filter is installed
curl -s http://localhost:5000/pipeline | head -20

# Check memories stored
curl -s http://localhost:9000/api/v1/list?agent_id_param=agent-de2551e0 | jq '.data.keys'

# Check search works
curl -s -X POST "http://localhost:9000/api/v1/search?agent_id_param=agent-de2551e0" \
  -H "Content-Type: application/json" \
  -d '{"query":"David name"}' | jq
```

### Deploy Changes
```bash
# Update filter code
# 1. Edit /Pipes/echo_memory_filter.py
# 2. Rebuild echo-admin
docker compose up -d --no-deps --build echo-admin

# 3. Open WebUI → Settings → Functions → Echo Memory → Delete
# 4. Install from URL: http://echo-admin:5000/pipeline
# 5. Configure valves with agent-de2551e0
```

### Check Logs
```bash
# Recent filter activity
docker logs open-webui 2>&1 | grep -i "echo memory" | tail -30

# Memory API health
docker logs echo-memory 2>&1 | tail -20
```

---

## Decision Log

**Format for updates:**
```markdown
### [DATE] - [TOPIC]
- **Decision**: What was decided
- **Rationale**: Why
- **Status**: ✅ Done | ⏳ In Progress | ❌ Blocked
- **See**: File references
```

### Recent Decisions

#### 2025-12-16 - Echo Admin as Pipeline Server
- **Decision**: Serve filter from Echo Admin `/pipeline` not Echo Memory
- **Rationale**: Echo Admin is control plane, centralizes configuration
- **Status**: ✅ Implemented
- **Impact**: `/Pipes/` directory no longer source of truth

#### 2025-12-16 - Proxy Routes in Echo Admin
- **Decision**: Add `/api/v1/load`, `/store`, `/search`, `/delete` proxies
- **Rationale**: UI was getting 404/HTML instead of JSON
- **Status**: ✅ Implemented and verified
- **File**: `Echo_Admin/app.py`

#### 2025-12-16 - Smart Summarization with Embeddings
- **Decision**: Store full text, index concepts, use mxbai-embed-large for importance
- **Rationale**: User request - keep full text, efficient indexing
- **Status**: ✅ Implemented
- **File**: `Echo_Memory/memory/summarizer.py`

#### 2025-12-16 - Relational Context Keys
- **Decision**: Namespace keys (user./ai./person.) to prevent confusion
- **Rationale**: User concern - don't hallucinate relationships between identities
- **Status**: ✅ Implemented in filter
- **File**: `Pipes/echo_memory_filter.py`

#### 2025-12-16 - Filter Caching Issue
- **Decision**: Require full delete+reinstall after code changes
- **Rationale**: Open WebUI caches module, hot-reload not working
- **Status**: ⏳ Workaround implemented, need Open WebUI API investigation
- **Blocker**: Can't programmatically force reload without API

---

## Architecture Diagram (Mental Model)

```
┌─────────────────┐
│   Open WebUI    │ ← User chats here
│ port 3000       │
└────────┬────────┘
         │
         ├─→ Echo Memory Filter (inlet/outlet)
         │   - Auto-extracts facts
         │   - Searches/injects memories
         │   - Uses embeddings
         │
         ├─→ Chat completions
         │   └─→ Ollama (qwen2.5-coder:3b)
         │
         └─→ Ollama (for embeddings: mxbai-embed-large)


Echo Admin (port 5000)
├─→ Proxies to echo-memory
├─→ Serves filter code at /pipeline
└─→ UI for memory browser

Echo Memory (port 8000 internal, 9000 external)
├─→ SQLite storage
├─→ Whoosh indexing
└─→ Semantic search
```

---

## When Stuck

1. **Check local_instructions/** - Most answers are documented
2. **Check logs** - `docker logs <service> | grep -i <keyword>`
3. **Check code** - Read the actual implementation
4. **Ask questions** - Update local_instructions with findings

**Never assume chat context is complete.**

---

### Filter Management Workflow

#### Current Setup
- The filter logic is implemented in the `echo_memory_filter.py` file.
- This file is served via the `/pipeline` endpoint of the `echo-admin` service.
- The `echo-admin` service interacts with the `echo-memory` service for memory operations.

#### Key Endpoints
- `/pipeline`: Serves the `echo_memory_filter.py` file.
- `echo-memory` service endpoints:
  - `/api/v1/store`: Stores key-value pairs.
  - `/api/v1/load`: Retrieves specific memories by key.
  - `/api/v1/search`: Performs semantic memory searches.

#### Observations
- The filter logic is decoupled from the `echo-memory` service and managed through the Admin UI.
- This design introduces potential maintenance challenges and security concerns.

#### Recommendations
- Evaluate the feasibility of reintegrating the filter logic into the `echo-memory` service for better cohesion and security.

---

### Identified Conflicts and Ambiguities

#### 1. Filter Logic Placement
- **Conflict**: The filter logic is currently served via the `/pipeline` endpoint in the Admin UI, rather than being part of the `echo-memory` API.
- **Issues**:
  - Decoupling introduces unnecessary complexity.
  - Security concerns due to serving the filter file as plain text.
  - Misalignment with the intended purpose of the Admin UI.
  - Maintenance challenges due to cross-service dependencies.
- **Resolution Plan**:
  - Reintegrate the filter logic into the `echo-memory` API.
  - Remove the `/pipeline` endpoint from the Admin UI.
  - Update documentation to reflect these changes.
  - Test and validate the updated architecture.

#### 2. Deprecated `/Pipes/` Directory
- **Conflict**: The `/Pipes/` directory is marked as deprecated, but it is still referenced in some workflows (e.g., editing `echo_memory_filter.py`).
- **Issues**:
  - Confusion about the source of truth for the filter file.
  - Potential for outdated code to be edited by mistake.
- **Resolution Plan**:
  - Update workflows to reflect the new source of truth for the filter file in the Admin UI.
  - Remove references to the `/Pipes/` directory from documentation.

#### 3. Manual Filter Reload
- **Conflict**: The current workflow requires manual deletion and reinstallation of the filter in Open WebUI after code changes.
- **Issues**:
  - Inefficient and error-prone process.
  - Dependency on manual intervention.
- **Resolution Plan**:
  - Investigate and implement Open WebUI API automation for filter management.
  - Document the automated workflow once implemented.

#### 4. Proxy Routes in Admin UI
- **Conflict**: The Admin UI proxies `/api/v1/load`, `/store`, `/search`, and `/delete` routes to the `echo-memory` service.
- **Issues**:
  - Redundancy in routing.
  - Potential synchronization issues between services.
- **Resolution Plan**:
  - Evaluate whether these proxies are necessary.
  - Remove unnecessary proxies to simplify the architecture.
  - Update the `Echo_Admin/app.py` file to reflect these changes.
  - Test the Admin UI and `echo-memory` service to ensure no disruptions.
  - Document the updated architecture and workflows.

#### 5. Decision Log Consistency
- **Conflict**: Some decisions (e.g., filter caching workaround) are marked as "workaround implemented" but lack clear next steps.
- **Issues**:
  - Lack of clarity on unresolved issues.
  - Difficulty in tracking progress.
- **Resolution Plan**:
  - Ensure all decisions include actionable next steps or blockers.
  - Regularly review and update the decision log.

#### 6. Architecture Diagram
- **Conflict**: The architecture diagram is incomplete and does not reflect the current system's complexity (e.g., Admin UI, `echo-memory` API, Open WebUI).
- **Issues**:
  - Misleading representation of the system.
  - Difficulty in understanding component interactions.
- **Resolution Plan**:
  - Update the diagram to include all major components and their interactions.
  - Ensure the diagram is kept up to date with system changes.

#### Architectural Consideration: Echo Agent and Memory Manager
- **Context**: The current architecture treats the memory manager as a filter on the model, integrated via the Admin UI and `echo-memory` service. This raises questions about the role of the Echo Agent in the broader system.
- **Key Question**: Should the Echo Agent be designed to allow for easy swapping of memory managers as dependencies, enabling flexibility for future improvements?
- **Reasoning Needed**:
  1. Evaluate the role of the Echo Agent in the current architecture.
  2. Assess the implications of treating the memory manager as a filter versus a core dependency.
  3. Consider the benefits and trade-offs of making the memory manager swappable.
  4. Explore how this decision impacts the overall architecture and future extensibility.
- **Next Steps**:
  - Conduct a high-level architectural review of the Echo Agent and its integration with the memory manager.
  - Document the findings and update the architecture diagram to reflect any changes.
  - Ensure the system remains flexible and maintainable for future enhancements.
- **Status**: ⏳ Pending high-level reasoning and architectural review.


