<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Polaris/DEPLOYMENT.md
PROCESSED: 2026-01-17T16:55:23.199523
NOTE: Original source file may no longer exist at this location.
-->

# Polaris MCP Production Deployment

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), memory/requirements (0.20)

> **TYPE**: ambiguous

# Polaris MCP Production Deployment

## Overview

Polaris MCP is now deployed as a production service on your laptop with:
- **MCP Memory Tools**: 8 memory management tools accessible to Copilot
- **Request Router**: Local bridge for routing commands to Jetson AGX Orin
- **Service Architecture**: Docker containers for reproducibility

## Architecture

```
Copilot (VS Code)
    ↓
Polaris MCP Service (port 8000)
    ├─ Memory Manager (agent persistence)
    ├─ MCP Handler (tool interface)
    └─ Health Monitor
    ↓
Request Router Service (port 9001)
    └─ Jetson Bridge (routes to AGX Orin)
```

## Quick Start

### 1. Install Docker & Docker Compose

```bash
# On Linux/WSL
sudo apt-get update && sudo apt-get install -y docker.io docker-compose

# Start Docker daemon
sudo systemctl start docker
```

### 2. Build & Run Services

```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Polaris

# Build images
docker-compose build

# Start services (detached)
docker-compose up -d

# View logs
docker-compose logs -f polaris-mcp
docker-compose logs -f polaris-router

# Check status
docker-compose ps
```

### 3. Verify Services are Running

```bash
# Health check MCP
curl http://localhost:8000/health

# Health check Router
curl http://localhost:9001/health
```

## API Usage

### Request Router (for Jetson commands)

**Route a command to Jetson:**
```bash
curl -X POST http://localhost:9001/route \
  -H "Content-Type: application/json" \
  -d '{
    "source": "copilot",
    "target": "jetson",
    "command": {
      "type": "jetson_task",
      "id": "task_001",
      "task": "run_inference",
      "model": "nemotron"
    }
  }'
```

**Get request status:**
```bash
curl http://localhost:9001/status/{request_id}
```

**Wait for response (blocks until complete):**
```bash
curl http://localhost:9001/response/{request_id}
```

**List all requests:**
```bash
curl http://localhost:9001/requests
curl http://localhost:9001/requests?state=completed
```

### Polaris MCP Tools (for Agent Memory)

Available tools:
- `save_memory`: Save agent memory to storage
- `load_memory`: Load agent memory by key
- `list_memories`: List all stored memories
- `checkpoint_memory`: Create memory checkpoint
- `restore_memory`: Restore from checkpoint
- `delete_memory`: Delete memory entry
- `memory_status`: Check storage status
- `send_agent_message`: Queue message for agent

## Configuration

### Environment Variables

Set before `docker-compose up`:

```bash
# Jetson IP address (required for actual Jetson commands)
export JETSON_HOST=192.168.1.100  # Set to your Jetson IP
export JETSON_PORT=9000

# Memory storage location (in container)
export POLARIS_MEMORY_DIR=/app/polaris_memory
```

### Configure Jetson Connection

Edit `docker-compose.yml` and set `JETSON_HOST`:

```yaml
environment:
  - JETSON_HOST=192.168.1.100  # Your Jetson IP
  - JETSON_PORT=9000
```

## Directory Structure

```
HaiberDyn/Polaris/
├── docker-compose.yml          # Service orchestration
├── Dockerfile.polaris          # MCP service image
├── Dockerfile.router           # Router service image
├── requirements.txt            # Python dependencies
├── polaris_service.py          # MCP service implementation
├── request_router.py           # Request routing logic
├── router_api.py               # HTTP API for router
├── polaris_server/             # Core MCP implementation
│   ├── __init__.py
│   ├── memory_server.py        # Memory persistence (310 lines)
│   └── mcp_handler.py          # MCP protocol handler (250 lines)
├── polaris_demo.py             # Standalone demo
└── validate_substrate.py        # (from Substrate)
```

## Monitoring & Debugging

### View Service Logs

```bash
# All services
docker-compose logs

# Specific service
docker-compose logs polaris-mcp
docker-compose logs polaris-router

# Follow logs in real-time
docker-compose logs -f

# Last 100 lines
docker-compose logs --tail=100
```

### Container Status

```bash
# List running containers
docker ps

# Inspect Polaris MCP
docker inspect polaris-mcp

# Get container IP
docker inspect polaris-mcp | grep '"IPAddress"'
```

### Test Router Directly

```bash
python3 HaiberDyn/Polaris/request_router.py
```

This runs the demo which:
- Routes a command to Jetson
- Waits for response
- Lists all requests

## Stop Services

```bash
# Stop all services
docker-compose down

# Stop and remove volumes (clears memory storage)
docker-compose down -v

# Stop one service
docker-compose stop polaris-mcp
```

## Integration with Copilot

Once running, Copilot can:
1. Use MCP tools to persist agent memory
2. Route commands to Jetson via the request router
3. Check command status and responses

The services are accessible from anywhere on your laptop via:
- **MCP**: `http://localhost:8000`
- **Router**: `http://localhost:9001`

## Next Steps

1. ✅ **Today (12/20)**: Services running on laptop
2. **Tomorrow (12/21)**: Admin UI integration + Jetson networking
3. **12/22**: Doc extraction + automated indexing
4. **12/23**: Deploy to Jetson AGX Orin

## Troubleshooting

### Services won't start
```bash
# Check if ports are in use
lsof -i :8000
lsof -i :9001

# Kill process using port
kill -9 <PID>
```

### Memory not persisting
```bash
# Check volume
docker volume ls
docker volume inspect polaris-mcp_polaris_memory

# View memory files
ls -la /var/lib/docker/volumes/polaris-mcp_polaris_memory/_data/
```

### Network issues with Jetson
```bash
# Test Jetson connectivity
ping 192.168.1.100
nc -zv 192.168.1.100 9000

# View router logs
docker-compose logs polaris-router
```

## Production Notes

- Services restart automatically if they crash (`restart: unless-stopped`)
- Memory is persisted in Docker volumes
- Logs are rotated (max 10MB per file, 3 files)
- Health checks run every 10 seconds
- Ready for integration with admin UI and Jetson deployment


