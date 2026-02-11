<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/README_2.md
PROCESSED: 2026-01-17T04:30:17.443842
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: agent/implementation (1.00), memory/requirements (0.70), technical_architecture/architecture (0.80)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo_Agent - Intelligent Agent Service

> The reasoning and execution engine for the Echo system. Handles user queries, accesses memory, and coordinates with other services.

**Port**: 7701
**Type**: FastAPI service
**Language**: Python 3.12+
**Status**: Production ready with blockers (Phase 5+)

---

## Quick Overview

Echo_Agent is the intelligent core that:
- ✅ Processes user messages via HTTP API
- ✅ Accesses Echo_Memory for context and history
- ✅ Calls LLM (Ollama) for reasoning and responses
- ✅ Runs autonomous task loops (incomplete - BLOCKER 3)
- ✅ Maintains agent identity and context awareness
- ✅ Coordinates with Admin UI for user interaction

**What problem does it solve?**
Echo_Agent bridges the gap between stateless LLMs and stateful user interactions. It remembers context, fetches relevant memories, and reasons about problems.

---

## Project Structure

```
echo_agent/
├── README.md                    ← You are here
├── echo.py                      ← Agent logic (main entry point)
├── ollama_client.py             ← LLM integration
├── memory_http_client.py        ← Memory API client
├── requirements.txt             ← Python dependencies
│
└── tests/                        ← Test suite
    ├── test_echo.py
    ├── test_ollama.py
    └── test_memory.py
```

---

## Running Locally

### Prerequisites
- Python 3.12+
- Ollama running on port 11434
- Echo_Memory running on port 7700
- 2GB RAM

### Development Setup

```bash
cd HaiberDyn_Substrate/echo_agent

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start agent
python echo.py
# API runs on http://localhost:7701
```

### Configuration

Environment variables:
```bash
export ECHO_MEMORY_API=http://localhost:7700
export OLLAMA_BASE_URL=http://localhost:11434
export OLLAMA_MODEL=llama2
export AGENT_ID=echo_agent
export AGENT_PORT=7701
```

---

## API Usage

### Query Endpoint

**Send a message to the agent:**
```bash
curl -X POST http://localhost:7701/api/v1/query \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is my name?",
    "user_id": "david"
  }'
```

**Response:**
```json
{
  "response": "Based on your profile, your name is David.",
  "status": "ok",
  "context": {
    "user_identity": "David - Product Manager",
    "memory_used": ["user_identity"]
  },
  "execution_time_ms": 1250
}
```

### Health Check
```bash
curl http://localhost:7701/api/v1/health
```

### Full API docs
http://localhost:7701/docs (Swagger UI)

---

## How It Works

### Query Flow
```
1. User sends message via Admin UI (5000)
   ↓
2. Message routed to Agent API (7701)
   ↓
3. Agent queries Memory API (7700) for relevant context
   ↓
4. Agent calls LLM (Ollama) with context + message
   ↓
5. LLM generates response
   ↓
6. Agent stores interaction in memory
   ↓
7. Response returned to user
```

### Code Architecture

**echo.py** - Main agent logic
- `Agent` class: Core agent state and methods
- `query()` function: Handles incoming queries
- `autonomous_loop()` function: Runs ongoing tasks (INCOMPLETE)

**memory_http_client.py** - Memory integration
- HTTP calls to Echo_Memory API
- Handles store/load/search operations

**ollama_client.py** - LLM integration
- Calls Ollama inference endpoint
- Configurable model and parameters

---

## Integration with Echo System

### Communication with Memory (7700)
```python
# Store agent's understanding of user
memory.store(
    "user_context_david",
    json.dumps({
        "identity": "David",
        "role": "Product Manager",
        "preferences": "..."
    })
)

# Retrieve relevant memories before responding
memories = memory.search("david product decision")
```

### Communication with Admin UI (5000)
Admin UI sends POST to `/api/v1/query`:
```json
{
  "message": "user message",
  "user_id": "david"
}
```

### Communication with LLM (11434)
```python
response = ollama.generate(
    model="llama2",
    prompt=context + message,
    stream=False
)
```

---

## Known Issues & Blockers

**BLOCKER 1: Memory Persistence** 🔴
- **Issue**: Memories stored by agent don't persist across restarts
- **Status**: Investigation complete, fix ready
- **Reference**: `HaiberDyn_Docs/BLOCKER_1_MEMORY_PERSISTENCE_FIX.md`
- **Impact**: Agent can't recall previous conversations
- **ETA**: 2-4 hours to fix

**BLOCKER 3: Task Execution** 🟡
- **Issue**: Agent doesn't fetch/execute pending tasks
- **Status**: Design ready, implementation needed
- **Reference**: `HaiberDyn_Docs/BLOCKER_3_TASK_STATE_TRACKING_FIX.md`
- **Impact**: No autonomous workflow execution
- **ETA**: 4-6 hours to implement

---

## Testing

### Unit Tests
```bash
pytest tests/ -v
```

### Manual Test Flow
```bash
# 1. Start services
docker compose up -d echo-memory ollama

# 2. Start agent
python echo.py

# 3. Send test query
curl -X POST http://localhost:7701/api/v1/query \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello", "user_id": "test"}'

# 4. Check memory was updated
curl -X POST http://localhost:7700/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{"query": "test"}'
```

---

## Deployment

For production deployment, see: `HaiberDyn_Docs/echo/deployment/DOCKER_GUIDE.md`

In Docker:
```bash
docker compose up -d echo-agent

# Check logs
docker compose logs -f echo-agent

# Test
curl http://localhost:7701/api/v1/health
```

---

## Key Files to Know

| File | Purpose |
|------|---------|
| `echo.py` | Main agent logic |
| `memory_http_client.py` | Memory API wrapper |
| `ollama_client.py` | LLM inference wrapper |
| `requirements.txt` | Python dependencies |

---

## Agent Identity & Context

The agent maintains:
- **Agent ID**: Unique identifier (e.g., "echo_agent")
- **Model Configuration**: Which LLM model to use
- **Memory Namespace**: Where to store agent data
- **System Prompt**: Agent's personality and directives

---

## Autonomous Loop (INCOMPLETE)

The agent is designed to run a continuous task loop:

```python
async def autonomous_loop():
    while running:
        # Get next pending task from Memory
        task = memory.get_next_task(agent_id)
        
        # Execute task
        result = await execute_task(task)
        
        # Update task status
        memory.update_task_status(task.id, "completed", result)
        
        # Sleep before next iteration
        await asyncio.sleep(5)
```

Currently **NOT IMPLEMENTED** - see BLOCKER 3.

---

## Next Steps

### Immediate (Next Session)
1. **Fix BLOCKER 1**: Memory persistence (enables context recall)
2. **Implement BLOCKER 3**: Task loop (enables autonomous workflows)

### Medium Term
1. Add streaming responses (long-running operations)
2. Implement fallback behaviors (if Memory/LLM down)
3. Add request validation and rate limiting
4. Implement monitoring and metrics

### Long Term
1. Support multiple agent instances
2. Agent coordination framework
3. Advanced reasoning patterns
4. Custom model selection per task

---

## Troubleshooting

**Agent won't start**
```bash
# Check logs
docker compose logs echo-agent

# Verify dependencies
curl http://localhost:7700/api/v1/health  # Memory
curl http://localhost:11434/api/tags      # Ollama

# Check Python syntax
python3 -m py_compile echo.py
```

**Queries timeout**
```bash
# Check Ollama is responsive
curl http://localhost:11434/api/generate \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{"model": "llama2", "prompt": "test", "stream": false}'

# May need to increase timeout in memory_http_client.py
```

**Memory not accessible**
```bash
# Verify Memory API running
curl http://localhost:7700/api/v1/health

# Check config in echo.py
grep MEMORY_API echo.py

# Check agent can reach Memory
docker exec echo-agent curl http://echo-memory:7700/api/v1/health
```

---

## Related Documentation

- **Architecture**: `HaiberDyn_Docs/architecture/MEMORY_MODEL.md`
- **Deployment**: `HaiberDyn_Docs/echo/deployment/DOCKER_GUIDE.md`
- **Blockers**: `HaiberDyn_Docs/BLOCKERS_IMPLEMENTATION_ROADMAP.md`
- **BLOCKER 1**: `HaiberDyn_Docs/BLOCKER_1_MEMORY_PERSISTENCE_FIX.md`
- **BLOCKER 3**: `HaiberDyn_Docs/BLOCKER_3_TASK_STATE_TRACKING_FIX.md`

---

**Last Updated**: December 18, 2025
**Maintainer**: Claude (Haiku 4.5)
**Status**: Production query handling working, autonomous loop not yet implemented (BLOCKER 3)

