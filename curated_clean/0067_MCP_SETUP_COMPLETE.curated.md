<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Polaris/MCP_SETUP_COMPLETE.md
PROCESSED: 2026-01-17T16:55:23.215542
NOTE: Original source file may no longer exist at this location.
-->

# Polaris MCP Integration with VSCode - Setup Complete ✅

> **TAGS**: tools/implementation (1.00), technical_architecture/architecture (0.80), operations/deployment (0.20)

> **TYPE**: detail

# Polaris MCP Integration with VSCode - Setup Complete ✅

## Overview

The Polaris MCP (Model Context Protocol) server has been successfully integrated with VSCode/Claude Copilot. This enables Claude to interact with the document consolidation and memory system directly through the `@polaris` tag.

## Architecture

```
VSCode/Claude Copilot
    ↓ (MCP JSON-RPC on stdio)
mcp_stdio_server.py (bridge process)
    ↓ (HTTP requests)
Polaris FastAPI Service (http://localhost:8000)
    ↓ (routes to RequestRouter)
Substrate/Memory Service (http://localhost:7711)
    ↓
Persistent Volume Storage
```

## What Was Implemented

### 1. **MCP Stdio Server** ([mcp_stdio_server.py](./mcp_stdio_server.py))

A proper MCP protocol implementation that:
- Reads JSON-RPC requests from stdin (from VSCode)
- Processes MCP method calls (initialize, tools/list, tools/call)
- Bridges to the Polaris HTTP service
- Returns JSON-RPC responses on stdout
- Logs debug information to stderr

**Key Features:**
- **5 Tools Exposed to Claude:**
  - `upload_document` - Upload files to memory system
  - `search_memory` - Search indexed documents
  - `load_memory` - Load specific memory entries
  - `delete_memory` - Delete memory entries
  - `polaris_health` - Check service health

- **Proper Async/Await Implementation** - Uses asyncio and aiohttp for non-blocking I/O
- **Graceful Error Handling** - Returns proper MCP error responses
- **Environment Configuration** - POLARIS_URL configurable via environment

### 2. **VSCode Configuration** ([.claude/settings.local.json](../../.claude/settings.local.json))

Added MCP server registration:

```json
{
  "mcpServers": {
    "polaris": {
      "command": "python3",
      "args": ["/mnt/c/HaiberDyn-Local/github/HaiberDyn/Polaris/mcp_stdio_server.py"],
      "cwd": "/mnt/c/HaiberDyn-Local/github",
      "env": {
        "POLARIS_URL": "http://localhost:8000",
        "PYTHONUNBUFFERED": "1"
      },
      "stdio": true,
      "disabled": false
    }
  }
}
```

**Configuration Explanation:**
- `command`: Python 3 executable (system must have `mcp` library available)
- `args`: Path to the MCP stdio server script
- `cwd`: Working directory for relative paths
- `env`: Environment variables (POLARIS_URL points to running FastAPI service)
- `stdio`: **CRITICAL** - Must be true (VSCode uses stdin/stdout for MCP protocol)
- `disabled`: Set to false to enable the server

## How It Works

### When You Start VSCode:

1. **Discovery Phase**: VSCode reads `.claude/settings.local.json`
2. **Registration**: Discovers "polaris" in `mcpServers` section
3. **Validation**: Confirms `python3` is available and path is valid

### When You Use Claude with `@polaris`:

1. **Spawn**: VSCode spawns `python3 mcp_stdio_server.py` as subprocess
2. **Connect**: Pipes stdin/stdout for JSON-RPC communication
3. **Handshake**: Exchanges MCP initialize/capabilities messages
4. **Tool List**: Sends tools/list request, receives 5 available tools
5. **Tool Call**: When you ask Claude to use a tool:
   - Claude sends JSON-RPC call to stdio server
   - Server makes HTTP request to Polaris (http://localhost:8000)
   - Polaris routes to RequestRouter → Substrate/Memory
   - Response flows back through the chain
6. **Result**: Claude shows you the result in chat

## Testing

### Test 1: Verify Configuration
```bash
python3 -m json.tool /mnt/c/HaiberDyn-Local/github/.claude/settings.local.json
# Should output valid JSON with mcpServers section
```

### Test 2: Test MCP Server Directly
```bash
cat <<EOF | timeout 5 python3 HaiberDyn/Polaris/mcp_stdio_server.py
{"jsonrpc":"2.0","method":"initialize","id":1,"params":{}}
{"jsonrpc":"2.0","method":"tools/list","id":2,"params":{}}
EOF
# Should return JSON-RPC responses with tool definitions
```

### Test 3: Use in VSCode Copilot
1. Restart VSCode (or reload window: Ctrl+Shift+P → "Developer: Reload Window")
2. Open Copilot Chat (Ctrl+Alt+I)
3. Type: `@polaris` - should show the Polaris server as an available context
4. Try: `@polaris What tools are available?`
5. Claude should respond with the 5 tools listed above

## Prerequisites

### Running Services
- ✅ **Polaris MCP** (FastAPI) - Running on localhost:8000
  - Docker container: `polaris-mcp`
  - Health check: `docker exec polaris-mcp curl -s http://localhost:8000/health`
  
- ✅ **Substrate/Memory** - Running on localhost:7711
  - Docker container: `substrate-memory`
  - Health check: `curl -s http://localhost:7711/api/v1/health`

### Python Dependencies
The MCP stdio server uses:
- `aiohttp` - For async HTTP requests
- `asyncio` - Built-in, for async/await
- `json` - Built-in, for JSON-RPC protocol
- `logging` - Built-in, for debug logging

These are already in [requirements.txt](./requirements.txt):
```
fastapi>=0.104.0
uvicorn>=0.24.0
pydantic>=2.0.0
aiohttp>=3.9.0
pyyaml>=6.0
python-multipart>=0.0.6
```

## File Structure

```
HaiberDyn/Polaris/
├── mcp_stdio_server.py       ← ✅ NEW: MCP protocol bridge
├── api_server.py             ← FastAPI HTTP server
├── request_router.py         ← Routes to memory operations
├── docker-compose.yml        ← Container orchestration
├── requirements.txt          ← Python dependencies
└── ...

.claude/
└── settings.local.json       ← ✅ UPDATED: MCP server configuration
```

## Lifecycle Management

### Starting the System
```bash
# 1. Start Polaris FastAPI service
docker compose -f HaiberDyn/Polaris/docker-compose.yml up -d polaris-mcp

# 2. Start Substrate/Memory service
docker compose up -d substrate-memory

# 3. Restart VSCode (to reload settings)
# Ctrl+Shift+P → "Developer: Reload Window"

# 4. Use @polaris in Copilot Chat
```

### Stopping Services
```bash
docker compose down
```

### Debugging
```bash
# Check if Polaris is healthy
docker exec polaris-mcp curl -s http://localhost:8000/health

# Check if Memory is accessible
curl -s http://localhost:7711/api/v1/health

# Check MCP server logs (if VSCode has it running)
# Look in VSCode Output panel: "MCP" or "Polaris"

# Test MCP stdio server directly
cat <<EOF | python3 HaiberDyn/Polaris/mcp_stdio_server.py
{"jsonrpc":"2.0","method":"tools/list","id":1,"params":{}}
EOF
```

## Design Principles

This implementation follows proper MCP protocol design:

1. **Stdio-based MCP** - Uses JSON-RPC over stdin/stdout (standard for VSCode)
2. **Stateless Bridge** - MCP server is just a message router, not a data store
3. **HTTP Tunneling** - Safely tunnels MCP calls to HTTP service
4. **Async/Await** - Non-blocking I/O for responsiveness
5. **Proper Error Handling** - MCP-compliant error responses
6. **Logging to Stderr** - Keeps stdout clean for MCP protocol

## Next Steps

1. ✅ **Configuration** - Added to `.claude/settings.local.json`
2. ✅ **MCP Server** - Implemented `mcp_stdio_server.py`
3. ⏳ **Testing** - Test tools with actual documents
4. ⏳ **Document Upload** - Use `@polaris upload_document` to upload files
5. ⏳ **Memory Search** - Use `@polaris search_memory` to query documents
6. ⏳ **Integration** - Verify full workflow works end-to-end

## Troubleshooting

**Issue: VSCode doesn't see @polaris in chat**
- Restart VSCode (Ctrl+Shift+P → "Developer: Reload Window")
- Check `.claude/settings.local.json` is valid JSON
- Verify `python3` is in PATH

**Issue: Tools fail with "Cannot connect to localhost:8000"**
- Verify Polaris container is running: `docker ps | grep polaris-mcp`
- Check container health: `docker exec polaris-mcp curl -s http://localhost:8000/health`
- Verify network connectivity from host

**Issue: "No module named 'aiohttp'"**
- Install: `pip install aiohttp`
- Or install from requirements: `pip install -r HaiberDyn/Polaris/requirements.txt`

---

**Status:** ✅ Integration Complete - Ready to Test with Documents

**Last Updated:** December 20, 2025

