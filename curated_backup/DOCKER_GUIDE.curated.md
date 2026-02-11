<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/DOCKER_GUIDE.md
PROCESSED: 2026-01-17T04:30:17.408961
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/deployment (1.00), operations/implementation (0.20), security/governance (0.10)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Docker Deployment Guide

## Overview

This guide covers deploying the Echo System (Echo_Memory, Echo_Agent, and Ollama) using Docker and Docker Compose.

## Architecture

The Docker stack consists of three main services:

1. **echo-memory**: HTTP API server for Echo_Memory operations
2. **echo-agent**: CLI/REPL interface for Echo_Agent
3. **ollama**: LLM service for advanced features (summarization, Q&A)

All services communicate over a shared Docker network (`echo-network`) and use persistent volumes for data storage.

## Prerequisites

- Docker Engine 20.10 or later
- Docker Compose 2.0 or later
- Minimum 4GB RAM (8GB recommended for Ollama)
- 10GB free disk space

## Quick Start

### 1. Build and Start Services

```bash
# From the repository root
docker-compose up -d
```

This will:
- Build Docker images for Echo_Memory and Echo_Agent
- Pull the Ollama image
- Create persistent volumes
- Start all services

### 2. Initialize Ollama (First Time Only)

```bash
# Pull the LLM model
docker exec -it echo-ollama ollama pull llama2

# Or use a different model
docker exec -it echo-ollama ollama pull mistral
```

### 3. Verify Services

```bash
# Check service status
docker-compose ps

# Check Echo_Memory API health
curl http://localhost:8000/api/v1/health

# View logs
docker-compose logs -f
```

## Using the Services

### Echo_Memory API (HTTP)

The API is available at `http://localhost:8000`. OpenAPI documentation is auto-generated at `http://localhost:8000/docs`.

#### Example API Calls

```bash
# Store a value
curl -X POST http://localhost:8000/api/v1/store \
  -H "Content-Type: application/json" \
  -d '{"key": "test", "value": "Hello from Docker"}'

# Load a value
curl -X POST http://localhost:8000/api/v1/load \
  -H "Content-Type: application/json" \
  -d '{"key": "test"}'

# Search
curl -X POST http://localhost:8000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{"query": "docker"}'

# List all keys
curl http://localhost:8000/api/v1/list
```

### Echo_Agent CLI

Access the interactive REPL:

```bash
docker exec -it echo-agent python echo.py

# Or run individual commands
docker exec echo-agent python echo.py storemem mykey "my value"
docker exec echo-agent python echo.py loadmem mykey
docker exec echo-agent python echo.py searchmem "search query"
```

## Configuration

### Environment Variables

Configure services via environment variables in `docker-compose.yml`:

#### Echo_Memory
- `API_HOST`: API bind address (default: 0.0.0.0)
- `API_PORT`: API port (default: 8000)
- `MEMORY_STORAGE_PATH`: Path to memory.json (default: /data/memory.json)
- `MEMORY_INDEX_DIR`: Path to search index (default: /data/index)

#### Echo_Agent
- `OLLAMA_BASE_URL`: Ollama service URL (default: http://ollama:11434)
- `OLLAMA_MODEL`: LLM model to use (default: llama2)

### Volumes

Persistent data is stored in Docker volumes:

- `echo-memory-data`: Memory storage and search index
- `ollama-data`: Ollama models and configuration

View volume location:
```bash
docker volume inspect echo-memory-data
docker volume inspect ollama-data
```

## Development Workflow

### Local Development with Docker

```bash
# Rebuild after code changes
docker-compose build

# Restart specific service
docker-compose restart echo-memory

# View real-time logs
docker-compose logs -f echo-memory
```

### Running Tests in Docker

```bash
# Run Echo_Memory tests
docker-compose run --rm echo-memory pytest tests/ -v

# Run Echo_Agent tests
docker-compose run --rm echo-agent pytest tests/ -v
```

## Production Considerations

### Resource Limits

Add resource constraints in `docker-compose.yml`:

```yaml
services:
  echo-memory:
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 1G
        reservations:
          memory: 512M
```

### Security

1. **Network Isolation**: Services use an isolated bridge network
2. **API Authentication**: Add authentication middleware for production
3. **Environment Secrets**: Use Docker secrets or external secret managers
4. **Volume Permissions**: Ensure proper file permissions on mounted volumes

### Scaling

Scale the API service for high availability:

```bash
docker-compose up -d --scale echo-memory=3
```

Note: You'll need a load balancer (e.g., nginx) to distribute traffic.

## Troubleshooting

### Service Won't Start

```bash
# Check logs
docker-compose logs echo-memory

# Inspect container
docker inspect echo-memory

# Check network
docker network inspect echo-network
```

### Memory Issues

```bash
# Check memory usage
docker stats

# Increase Docker memory limit in Docker Desktop settings
```

### Ollama Model Issues

```bash
# List available models
docker exec echo-ollama ollama list

# Remove and re-pull model
docker exec echo-ollama ollama rm llama2
docker exec echo-ollama ollama pull llama2
```

### Data Persistence

```bash
# Backup volumes
docker run --rm -v echo-memory-data:/data -v $(pwd):/backup \
  alpine tar czf /backup/echo-memory-backup.tar.gz /data

# Restore volumes
docker run --rm -v echo-memory-data:/data -v $(pwd):/backup \
  alpine tar xzf /backup/echo-memory-backup.tar.gz -C /
```

## Maintenance

### Cleaning Up

```bash
# Stop all services
docker-compose down

# Stop and remove volumes (WARNING: deletes all data)
docker-compose down -v

# Remove images
docker-compose down --rmi all
```

### Updates

```bash
# Pull latest Ollama image
docker pull ollama/ollama:latest

# Rebuild custom images
docker-compose build --no-cache

# Restart with new images
docker-compose up -d
```

## Monitoring

### Health Checks

Echo_Memory includes built-in health checks:

```bash
# Check via Docker
docker inspect --format='{{.State.Health.Status}}' echo-memory

# Check via API
curl http://localhost:8000/api/v1/health
```

### Logs

```bash
# Follow all logs
docker-compose logs -f

# Logs from specific service
docker-compose logs -f echo-memory

# Last 100 lines
docker-compose logs --tail=100
```

## Advanced Configuration

### Custom Memory Config

Create a custom `memory_config.json` and mount it:

```yaml
services:
  echo-memory:
    volumes:
      - ./custom_config.json:/app/memory_config.json:ro
      - echo-memory-data:/data
```

### Custom Ports

Change exposed ports in `docker-compose.yml`:

```yaml
services:
  echo-memory:
    ports:
      - "8080:8000"  # Map host:8080 to container:8000
```

## Pre-Deployment Checklist

Before deploying to production, verify:

### ✅ Infrastructure Readiness
- [ ] Docker Engine 20.10+ installed and running
- [ ] Docker Compose 2.0+ installed and running
- [ ] System has minimum 4GB RAM (8GB recommended)
- [ ] At least 10GB free disk space available
- [ ] Network connectivity between intended deployment machine and services

### ✅ Configuration
- [ ] `docker-compose.yml` created and configured
- [ ] Environment variables set correctly
- [ ] Volume mounts configured for data persistence
- [ ] Port mappings verified and available
- [ ] Network isolation configured appropriately

### ✅ Service Verification
- [ ] Echo_Memory API health check passes: `curl http://localhost:8000/api/v1/health`
- [ ] Echo_Agent initializes without errors
- [ ] Ollama service connects and loads model
- [ ] All services communicate over docker network
- [ ] Persistent volumes mount correctly

### ✅ Data & Security
- [ ] Memory storage path writable and accessible
- [ ] Search index directory created and writable
- [ ] Backup strategy for persistent volumes defined
- [ ] Authentication configured (if required)
- [ ] API secured (firewall rules, TLS if production)

### ✅ Performance
- [ ] Resource limits set appropriately
- [ ] Memory usage monitoring configured
- [ ] Log aggregation set up (optional)
- [ ] Performance baseline established

### ✅ Documentation
- [ ] Deployment runbook created
- [ ] Configuration documented
- [ ] Contact/escalation procedures defined
- [ ] Rollback procedures documented

### ✅ Testing
- [ ] API endpoints tested with sample requests
- [ ] Memory operations verified (store/load/search)
- [ ] Log output verified and accessible
- [ ] Service restart procedures tested
- [ ] Failure recovery tested

## Next Steps

- Integrate with MCA (Master Control Agent) - See Phase 6
- Set up continuous pipelines - See Phase 7
- Configure autonomous loops - See Phase 8

