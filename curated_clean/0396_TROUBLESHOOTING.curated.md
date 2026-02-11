<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/vscode-magic/docs/TROUBLESHOOTING.md
PROCESSED: 2026-01-17T16:55:26.497071
NOTE: Original source file may no longer exist at this location.
-->

# Troubleshooting PROJECT MAGIC

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.60), memory/operations (0.40)

> **TYPE**: detail

# Troubleshooting PROJECT MAGIC

## Common Issues

### MCP Server Won't Start

**Problem**: `ModuleNotFoundError` or server crashes on startup

**Solutions**:
1. Verify Python 3.12+ installed:
   ```bash
   python --version
   ```

2. Verify requirements installed:
   ```bash
   pip install -r requirements.txt
   ```

3. Check .env file exists:
   ```bash
   cp .env.example .env
   ```

4. Check vscode-magic is on Python path:
   ```bash
   cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/vscode-magic
   python -c "import config.settings; print(config.settings.REPO_ROOT)"
   ```

### Substrate Services Not Running

**Problem**: `Connection refused` errors when querying

**Solution**: Start Substrate services:
```bash
bash scripts/start_services.sh
```

Verify services are up:
```bash
curl http://localhost:7701/health  # Substrate/Agent
curl http://localhost:7700/health  # Substrate/Memory
```

### Query Returns Empty Results

**Problem**: Asking about files but getting no results

**Solutions**:
1. Verify repository is indexed:
   ```bash
   python scripts/index_repo.py
   ```

2. Check indexing status:
   ```bash
   python scripts/test_mcp.py
   ```

3. Verify REPO_ROOT in .env points to correct HaiberDyn folder

### Slow Queries

**Problem**: Substrate queries take >5 seconds

**Solutions**:
1. Check Substrate services aren't under load:
   ```bash
   docker stats  # If using Docker
   ```

2. Check network connectivity to Substrate
   ```bash
   curl -w "Time: %{time_total}s\n" http://localhost:7701/health
   ```

3. Reduce INDEX_SCOPE in .env if indexing too much:
   - Change `INDEX_SCOPE=all` to `INDEX_SCOPE=code` or `docs`

### VS Code Doesn't See PROJECT MAGIC Tools

**Problem**: Copilot can't access query_substrate, etc.

**Solutions**:
1. Verify MCP config in `~/.claude/settings.local.json`:
   ```json
   {
     "mcpServers": {
       "project-magic": {
         "command": "python",
         "args": ["/path/to/vscode-magic/mcp_server.py"]
       }
     }
   }
   ```

2. Verify path is absolute and correct

3. Restart VS Code (Command Palette → Reload Window)

4. Check MCP server logs:
   ```bash
   python mcp_server.py  # Run directly to see errors
   ```

### Docker/Docker Compose Issues

**Problem**: Can't start services with script

**Solutions**:
1. Verify Docker is running:
   ```bash
   docker ps
   ```

2. Check docker-compose.yml exists:
   ```bash
   ls /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docker-compose.yml
   ```

3. Check existing containers:
   ```bash
   docker ps -a | grep substrate
   ```

4. Stop and remove old containers:
   ```bash
   docker-compose down -v
   bash scripts/start_services.sh
   ```

## Debug Mode

Enable verbose logging:

```bash
# In .env:
LOG_LEVEL=DEBUG

# Or run MCP server directly:
LOG_LEVEL=DEBUG python mcp_server.py
```

## Getting Help

If none of the above work:

1. Check logs in `.env` with `LOG_LEVEL=DEBUG`
2. Run test script: `python scripts/test_mcp.py`
3. Verify Substrate directly:
   ```bash
   curl -v http://localhost:7701/health
   curl -v http://localhost:7700/health
   ```

4. Check IMPLEMENTATION_PLAN.md for Phase 3 (core logic should be complete by then)

## Still Stuck?

The architecture is in [ARCHITECTURE.md](ARCHITECTURE.md) - understanding the flow helps diagnose issues.

