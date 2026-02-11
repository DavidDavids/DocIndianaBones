<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/PRODUCTION_DEPLOYMENT.md
PROCESSED: 2026-01-17T04:30:17.441052
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.80), security/governance (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# HaiberDyn Production Deployment v1.2.0.0

**Status**: Production-Ready for User Testing Phase
**Release Date**: 2025-12-18
**Version**: 1.2.0.0 (prod-v1.2.0.0 tag)

---

## 🎯 What's New in v1.2.0.0

This is the first production release combining:
- **OpenAI Chat Completions API Compatibility**: Full dual-format support for OpenAI-compatible clients
- **Unified Admin UI**: Searchable Selector component for agent selection and memory filtering
- **Production-Ready Chatbot**: Memory context, agent capabilities, stable API
- **Comprehensive Testing**: All E2E tests passing

**Key Capability**: The system functions as a production-ready conversational agent with persistent memory context. It can:
- Accept messages in OpenAI Chat Completions format (for integration with GPT-4, Claude, etc.)
- Maintain conversation context across turns
- Search and retrieve memories from agent-scoped and shared namespaces
- Display agent capabilities and status through admin UI
- Support multiple concurrent agents

---

## 📋 Deployment Checklist

### Prerequisites
- Docker and Docker Compose installed
- At least 2GB free disk space for volumes
- Ollama running on host (for local LLM inference)
- Ports available: 7701 (Memory API), 7702 (Admin UI), Agent API (no exposed port)

### Quick Start (5 minutes)

```bash
# Navigate to deployments directory
cd HaiberDyn_Substrate/deployments

# Build images for production
docker-compose -f docker-compose.prod.yml build --no-cache

# Start production stack
docker-compose -f docker-compose.prod.yml up -d

# Check status
docker-compose -f docker-compose.prod.yml ps

# View logs (follow mode)
docker-compose -f docker-compose.prod.yml logs -f
```

### Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| Admin UI | http://localhost:7702 | Dashboard, agent chat, memory browser |
| Memory API | http://localhost:7701 | REST API for memory operations |
| Health Check | http://localhost:7701/api/health | System health status |

### Default Credentials
- **Username**: admin
- **Password**: haiberdyn2025 (change in production)
- **Secret Key**: Auto-generated per deployment

---

## 🔌 API Endpoints

### Primary Interface: `/api/v1/query`

**Endpoint**: `POST http://localhost:7701/api/v1/query`

**Request Format (OpenAI Compatible)**:
```json
{
  "model": "echo-agent",
  "messages": [
    {"role": "user", "content": "What do you know about David?"}
  ],
  "user": {
    "id": "user123",
    "email": "iris@haiberdyn.local",
    "name": "Iris"
  }
}
```

**Response Format (OpenAI Compatible)**:
```json
{
  "id": "chatcmpl-xxx",
  "object": "chat.completion",
  "created": 1703024820,
  "model": "echo-agent",
  "usage": {
    "prompt_tokens": 50,
    "completion_tokens": 100,
    "total_tokens": 150
  },
  "choices": [
    {
      "message": {
        "role": "assistant",
        "content": "I found information about David in my memory..."
      },
      "finish_reason": "stop",
      "index": 0
    }
  ]
}
```

**Also Supports Native Format**:
```json
{
  "message": "What do you know about David?",
  "agent_id": "agent-prod-001",
  "user_id": "user123"
}
```

### Memory API Endpoints

**Search Memories**:
```bash
curl -X POST http://localhost:7701/api/v1/memories/search \
  -H "Content-Type: application/json" \
  -d '{"query": "David", "agent_id": "agent-prod-001"}'
```

**Store Memory**:
```bash
curl -X POST http://localhost:7701/api/v1/memories \
  -H "Content-Type: application/json" \
  -d '{
    "key": "agent-prod-001:research-notes",
    "value": {"notes": "Research findings..."},
    "metadata": {"type": "conversation"}
  }'
```

---

## 🗂️ Production Configuration

### Environment Variables

Edit `docker-compose.prod.yml` before deployment:

```yaml
environment:
  - ADMIN_USER=admin              # Admin username
  - ADMIN_PASS=haiberdyn2025      # Change this!
  - ADMIN_EMAIL=admin@haiberdyn.local
  - LOG_LEVEL=INFO                # DEBUG, INFO, WARNING, ERROR
  - MEMORY_INDEX_DIR=/app/index   # Vector store location
  - VECTOR_MODEL=all-MiniLM-L6-v2 # Embedding model
```

### Resource Limits

Configured in `docker-compose.prod.yml`:
- **Memory API**: 1GB reserved, 2GB limit
- **Admin UI**: 256MB reserved, 512MB limit
- **Agent**: 1GB reserved, 2GB limit

Adjust these based on your environment.

---

## 📊 Monitoring & Maintenance

### Check Service Health
```bash
# Memory API health
curl http://localhost:7701/api/health

# Admin UI
curl -s http://localhost:7702 | head -20

# Docker logs
docker-compose -f docker-compose.prod.yml logs haiberdyn-memory-prod --tail 50
```

### View Memory Storage
```bash
# List all memories
docker exec haiberdyn-memory-prod curl -s http://localhost:8000/api/v1/memories

# Memory statistics
docker exec haiberdyn-memory-prod curl -s http://localhost:8000/api/v1/memories/stats
```

### Backup Memories
```bash
# Copy volume to local backup
docker run --rm -v haiberdyn-memory-data-prod:/data -v $(pwd):/backup \
  busybox tar czf /backup/memory-backup-$(date +%s).tar.gz -C /data .
```

### Restore from Backup
```bash
# Stop services
docker-compose -f docker-compose.prod.yml down

# Clear volume
docker volume rm haiberdyn-memory-data-prod

# Restore
docker volume create haiberdyn-memory-data-prod
docker run --rm -v haiberdyn-memory-data-prod:/data -v $(pwd):/backup \
  busybox tar xzf /backup/memory-backup-TIMESTAMP.tar.gz -C /data

# Restart
docker-compose -f docker-compose.prod.yml up -d
```

---

## 🧪 User Testing Workflow

### Phase 1: Verify Deployment (10 minutes)
1. Start production stack
2. Open Admin UI: http://localhost:7702
3. Login with admin/haiberdyn2025
4. Check dashboard stats (agents count, memory count)
5. Verify "API Latency" shows green

### Phase 2: Test Chat Interface (15 minutes)
1. Navigate to Dashboard
2. Select an agent from "Chat with Agent"
3. Send test message: "Hello, who are you?"
4. Verify response appears in chat history
5. Send follow-up: "What do you remember about me?"
6. Check that context is maintained

### Phase 3: Test Memory Browser (10 minutes)
1. Navigate to Memories page
2. Use Agent filter to select an agent
3. Try searching for a keyword
4. Click on a memory to view details
5. Verify memory type and timestamps display correctly

### Phase 4: Test Admin Operations (10 minutes)
1. Navigate to Agents page
2. Verify running agents list shows current system state
3. Navigate to Backup & Restore
4. Verify backup creation
5. Navigate to Operations
6. Check system logs and statistics

---

## 🚀 Next Development Phase

After user testing validates the current chatbot functionality:

**Branch**: `agent-development`
- Already created and ready for work
- Branched from v1.2.0.0 production tag
- For implementing tool execution and autonomy

**Priority Features** (in order):
1. **Tool Execution** (80% of agent value)
   - Wire up Tool Shed
   - Enable agents to call defined tools
   - Implement tool result feedback loop

2. **Autonomy Loops**
   - Event-driven execution
   - Multi-step task execution
   - State persistence between steps

3. **State Management**
   - Track agent state across operations
   - Session management
   - Context preservation

4. **Entity Resolution** (documented in ARCHITECTURE_NOTES.md)
   - Cross-domain search
   - Unified entity lookup
   - Admin UI integration

---

## 🔧 Troubleshooting

### Memory API Won't Start
```bash
# Check logs
docker-compose -f docker-compose.prod.yml logs haiberdyn-memory-prod

# Verify port not in use
lsof -i :7701

# Rebuild image
docker-compose -f docker-compose.prod.yml down
docker-compose -f docker-compose.prod.yml build --no-cache haiberdyn-memory-prod
docker-compose -f docker-compose.prod.yml up -d
```

### Admin UI Shows "API Unreachable"
```bash
# Check network connectivity
docker exec haiberdyn-admin-prod curl -v http://haiberdyn-memory-prod:8000/api/health

# Check environment variables
docker exec haiberdyn-admin-prod env | grep MEMORY_API

# Restart admin UI
docker-compose -f docker-compose.prod.yml restart haiberdyn-admin-prod
```

### Agent Not Responding
```bash
# Check agent logs
docker-compose -f docker-compose.prod.yml logs haiberdyn-agent-prod

# Verify Ollama connectivity
docker exec haiberdyn-agent-prod curl http://host.docker.internal:11434/api/tags

# Restart agent
docker-compose -f docker-compose.prod.yml restart haiberdyn-agent-prod
```

### Out of Memory Errors
```bash
# Check resource usage
docker stats --no-stream

# Increase limits in docker-compose.prod.yml
# Then rebuild and restart:
docker-compose -f docker-compose.prod.yml down
docker-compose -f docker-compose.prod.yml up -d
```

---

## 📝 Support & Feedback

This is a production-ready release for user testing.

**Testing Goals**:
- Validate chatbot functionality in real usage scenarios
- Collect feedback on admin UI usability
- Identify edge cases in memory retrieval
- Measure performance under load

**Reporting Issues**:
1. Document the issue and reproduction steps
2. Check logs: `docker-compose -f docker-compose.prod.yml logs --tail 100`
3. Share logs and issue description
4. For token efficiency, use GPT-4o for task assignment

---

## 📌 Git References

- **Production Tag**: `prod-v1.2.0.0`
- **Development Branch**: `agent-development` (for next phase work)
- **Main Branch**: Stable production code

```bash
# Pull production tag
git checkout prod-v1.2.0.0

# Switch to development branch
git checkout agent-development

# Compare versions
git diff prod-v1.2.0.0...HEAD
```

---

**Version**: 1.2.0.0
**Last Updated**: 2025-12-18
**Status**: Production-Ready for User Testing

