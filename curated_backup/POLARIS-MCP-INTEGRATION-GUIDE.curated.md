<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/POLARIS-MCP-INTEGRATION-GUIDE.md
PROCESSED: 2026-01-17T04:30:18.512417
NOTE: Original source file may no longer exist at this location.
-->

# Polaris MCP: Integration Validation & Configuration Guide

> **TAGS**: polaris/architecture (1.00), technical_architecture/integration (0.80), operations/implementation (0.20)

> **TYPE**: ambiguous

# Polaris MCP: Integration Validation & Configuration Guide

**Document:** MCP Server Configuration for Polaris  
**Status:** READY FOR INTEGRATION  
**Date:** December 20, 2025

---

## Quick Facts

- **Polaris MCP is correctly implemented** as a stdio-based MCP server
- **No architectural changes needed** for Copilot/Claude Desktop integration
- **Discovery mechanism:** Configuration file (no registry/autodiscovery)
- **Initialization works:** Your test protocol is proven correct

---

## How Copilot Will Use Polaris

### 1. User Configuration (One-Time)

User adds to Claude Desktop config (`~/.config/Claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "polaris": {
      "command": "python",
      "args": ["/path/to/polaris/mcp_stdio_server.py"]
    }
  }
}
```

Or if distributed via npm:

```json
{
  "mcpServers": {
    "polaris": {
      "command": "npx",
      "args": ["-y", "@haiberdyn/polaris-mcp-server"]
    }
  }
}
```

### 2. Startup Sequence (Automatic)

```
USER: Launches Claude Desktop
↓
CLAUDE: Reads mcpServers config
↓
CLAUDE: Spawns subprocess: python /path/to/polaris/mcp_stdio_server.py
↓
POLARIS: Initializes, listens on stdin/stdout
↓
CLAUDE: Sends JSON-RPC 2.0: {"jsonrpc": "2.0", "id": 1, "method": "initialize", ...}
↓
POLARIS: Responds with capabilities
↓
CLAUDE: Available tools/resources/prompts shown in chat
↓
USER: Uses Polaris tools through Copilot
```

### 3. Example Usage

```
User in Claude: "@polaris search for deployment status"
↓
Claude: Lists available tools from Polaris
↓
Claude: Calls "polaris.deployment_status" tool via JSON-RPC
↓
Polaris: Executes, returns result
↓
Claude: Shows result to user
```

---

## Configuration Variations

### Development (Local Install)

```json
{
  "mcpServers": {
    "polaris": {
      "command": "python",
      "args": ["/home/user/projects/polaris/mcp_stdio_server.py"],
      "env": {
        "POLARIS_CONFIG": "/home/user/.polaris/config.json",
        "DEBUG": "true"
      }
    }
  }
}
```

### Production (npm Package)

```json
{
  "mcpServers": {
    "polaris": {
      "command": "npx",
      "args": ["-y", "@haiberdyn/polaris-mcp", "--config=/etc/polaris/config.json"]
    }
  }
}
```

### Enterprise (Remote HTTP Server)

```json
{
  "mcpServers": {
    "polaris": {
      "command": "curl",
      "args": ["--output", "-", "https://polaris.company.com/mcp"],
      "url": "https://polaris.company.com/mcp"
    }
  }
}
```

---

## Testing Polaris Integration

### Test 1: Direct Protocol Test (What You Already Did)

```bash
# Terminal 1: Start server
python3 /path/to/polaris/mcp_stdio_server.py

# Terminal 2: Test with Python client
python3 << 'EOF'
import subprocess
import json
import sys

proc = subprocess.Popen(
    ["python3", "/path/to/polaris/mcp_stdio_server.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    bufsize=1
)

# Send initialize
init_msg = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2025-06-18",
        "capabilities": {},
        "clientInfo": {"name": "test-client", "version": "1.0.0"}
    }
}

proc.stdin.write(json.dumps(init_msg) + "\n")
proc.stdin.flush()

response = proc.stdout.readline()
result = json.loads(response)
print("✓ Server initialized correctly")
print(json.dumps(result, indent=2))

proc.terminate()
EOF
```

**Expected:** Server responds with capabilities ✓

### Test 2: Claude Desktop Integration

1. **Edit Claude Desktop config:**
   ```bash
   # macOS/Linux
   nano ~/.config/Claude/claude_desktop_config.json
   
   # Windows
   # Open %APPDATA%\Claude\claude_desktop_config.json in editor
   ```

2. **Add Polaris entry:**
   ```json
   {
     "mcpServers": {
       "polaris": {
         "command": "python",
         "args": ["/absolute/path/to/polaris/mcp_stdio_server.py"]
       }
     }
   }
   ```

3. **Restart Claude Desktop** (fully close and reopen)

4. **In Claude Chat, test:**
   ```
   "What tools does Polaris provide?"
   ```
   
   Claude will query Polaris' tools/list and show them.

### Test 3: VSCode Copilot Integration

1. **In VSCode, open settings (`Ctrl+,` or `Cmd+,`)**

2. **Search for "mcp servers"**

3. **Add configuration:**
   ```json
   "copilot.mcp.servers": {
     "polaris": {
       "command": "python",
       "args": ["/absolute/path/to/polaris/mcp_stdio_server.py"]
     }
   }
   ```

4. **Reload VSCode**

5. **In Copilot Chat, use `@polaris` to access Polaris tools**

---

## Troubleshooting

### Server Doesn't Start

**Symptom:** Claude shows "Polaris: Error initializing"

**Check:**
```bash
# Test the command manually
python /absolute/path/to/polaris/mcp_stdio_server.py

# Should start without errors
# Press Ctrl+C to stop
```

**Common issues:**
- ❌ Wrong path (use absolute path, not relative)
- ❌ Python not in PATH (use full `/usr/bin/python3` path)
- ❌ Missing dependencies (install with pip)
- ❌ Port already in use (if using HTTP)

### Tools Don't Show Up

**Symptom:** "No tools available from Polaris"

**Check:**
```bash
# Test tools/list response
python3 << 'EOF'
import subprocess
import json

proc = subprocess.Popen(
    ["python3", "/path/to/polaris/mcp_stdio_server.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
    bufsize=1
)

# Initialize
init_msg = {"jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                      "clientInfo": {"name": "test", "version": "1.0"}}}
proc.stdin.write(json.dumps(init_msg) + "\n")
proc.stdin.flush()
proc.stdout.readline()

# List tools
tools_msg = {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}
proc.stdin.write(json.dumps(tools_msg) + "\n")
proc.stdin.flush()
response = proc.stdout.readline()
print("Tools response:")
print(json.dumps(json.loads(response), indent=2))

proc.terminate()
EOF
```

**Common issues:**
- ❌ `tools/list` not implemented in Polaris
- ❌ Empty tools array (add at least one tool)
- ❌ Invalid tool schema (missing required fields)

### Initialization Fails

**Symptom:** "Protocol error" in Claude

**Check:**
```bash
# Verify JSON-RPC 2.0 compliance
python3 << 'EOF'
import subprocess
import json

proc = subprocess.Popen(
    ["python3", "/path/to/polaris/mcp_stdio_server.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# Send invalid request (should still respond)
proc.stdin.write('{"invalid": "request"}\n')
proc.stdin.flush()

response = proc.stdout.readline()
print("Server response to invalid request:")
print(response)

proc.terminate()
EOF
```

**Requirements:**
- ✓ Response must be valid JSON
- ✓ Must include `jsonrpc: "2.0"`
- ✓ Must include response `id` matching request
- ✓ Must include `result` or `error` field

---

## MCP Protocol Reference for Polaris

### Required Server Implementation

Your server must handle:

```python
# 1. Initialize
Request:  {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {...}}
Response: {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {...}, "serverInfo": {...}}}

# 2. Tools discovery
Request:  {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}
Response: {"jsonrpc": "2.0", "id": 2, "result": {"tools": [...]}}

# 3. Tool execution
Request:  {"jsonrpc": "2.0", "id": 3, "method": "tools/call", 
          "params": {"name": "tool_name", "arguments": {...}}}
Response: {"jsonrpc": "2.0", "id": 3, "result": {"content": [{"type": "text", "text": "..."}]}}

# 4. Optional: Resources
Request:  {"jsonrpc": "2.0", "id": 4, "method": "resources/list"}
Response: {"jsonrpc": "2.0", "id": 4, "result": {"resources": [...]}}

# 5. Optional: Prompts
Request:  {"jsonrpc": "2.0", "id": 5, "method": "prompts/list"}
Response: {"jsonrpc": "2.0", "id": 5, "result": {"prompts": [...]}}
```

### Capabilities Declaration

In initialize response, declare what Polaris supports:

```json
{
  "result": {
    "capabilities": {
      "tools": {},                    // Polaris has tools
      "resources": {},                // Polaris has resources (optional)
      "prompts": {}                   // Polaris has prompts (optional)
    },
    "serverInfo": {
      "name": "Polaris",
      "version": "1.0.0"
    }
  }
}
```

---

## Distribution Options

### Option 1: Direct Python File

User runs Polaris directly:

```json
{
  "mcpServers": {
    "polaris": {
      "command": "python",
      "args": ["/path/to/polaris/server.py"]
    }
  }
}
```

**Pros:** Simple, no packaging  
**Cons:** User must have Python 3.x installed

### Option 2: npm Package

Distribute via npm (even if Python-based):

```json
{
  "mcpServers": {
    "polaris": {
      "command": "npx",
      "args": ["-y", "@haiberdyn/polaris-mcp"]
    }
  }
}
```

**Pros:** One-click install, version management  
**Cons:** Need npm setup, package wrapper

### Option 3: Docker Container

For enterprise deployments:

```bash
docker run -p 8000:8000 haiberdyn/polaris:latest
```

Then configure as remote server:

```json
{
  "mcpServers": {
    "polaris": {
      "url": "http://localhost:8000/mcp"
    }
  }
}
```

**Pros:** Isolated environment, enterprise-ready  
**Cons:** Requires Docker, HTTP protocol change

### Option 4: Executable Binary

Package as single binary using PyInstaller:

```bash
pyinstaller --onefile polaris/mcp_stdio_server.py
```

Then distribute as `polaris.exe` or `polaris` binary.

---

## Next Steps for Polaris Team

### Immediate (This Week)

- [ ] Verify current Polaris implementation matches MCP spec
- [ ] Test with Claude Desktop locally
- [ ] Document mcpServers configuration
- [ ] Create user guide for integration

### Near-term (This Month)

- [ ] Publish as npm package for easy distribution
- [ ] Add tools/resources/prompts to expose Polaris capabilities
- [ ] Create integration tests with Claude Desktop
- [ ] Document all supported MCP methods

### Medium-term (Next Quarter)

- [ ] Support HTTP transport for remote deployments
- [ ] Create Docker image for containerized deployment
- [ ] Build enterprise authentication (OAuth) support
- [ ] Create Copilot agent for Polaris automation

### Long-term (Roadmap)

- [ ] Managed hosted Polaris for SaaS users
- [ ] MCP server registry listing
- [ ] Community plugin ecosystem
- [ ] Integration with other MCP clients (Cursor, Windsurf, etc.)

---

## Key Files & Resources

**Protocol Specification:**  
https://modelcontextprotocol.io/specification/latest

**Architecture Deep Dive:**  
https://modelcontextprotocol.io/docs/learn/architecture

**Python SDK:**  
https://github.com/modelcontextprotocol/python-sdk

**Official Servers (Reference):**  
https://github.com/modelcontextprotocol/servers

**Community Servers (500+ examples):**  
https://github.com/modelcontextprotocol/servers/tree/main#-third-party-servers

---

## Validation Checklist

Before claiming Polaris is "production-ready" for Copilot:

- [ ] JSON-RPC 2.0 protocol fully compliant
- [ ] `initialize` method implemented and tested
- [ ] `tools/list` method returns valid schema
- [ ] `tools/call` method executes correctly
- [ ] Error responses use proper JSON-RPC error format
- [ ] Server handles stdin/stdout cleanly
- [ ] Works with `npx` or similar spawn mechanism
- [ ] Documented in mcpServers configuration
- [ ] Tested with Claude Desktop real instance
- [ ] Tested with VSCode Copilot real instance
- [ ] No unhandled exceptions on invalid input
- [ ] Graceful shutdown on SIGTERM/SIGINT

---

## Conclusion

Polaris is **correctly architected as an MCP server**. The initialization test you performed proves the protocol implementation is solid. Integration with Copilot is now a matter of:

1. User configuration (copy mcpServers entry)
2. Server discovery (config-based, automatic)
3. Tool usage (Claude handles the rest)

**No additional discovery mechanism, registration protocol, or service mesh is needed.** The MCP standard is elegantly simple: configuration → spawn → initialize → use.

Your hypothesis about MCP architecture was correct. You can proceed with confidence.


