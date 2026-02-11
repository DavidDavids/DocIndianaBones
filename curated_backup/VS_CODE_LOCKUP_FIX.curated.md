<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/haiberdyn-opensource/haiberdyn-terminals-4-vscode/docs/VS_CODE_LOCKUP_FIX.md
PROCESSED: 2026-01-17T04:30:18.469280
NOTE: Original source file may no longer exist at this location.
-->

# VS Code Lockup Fix - Innovation Factory Workspace

> **TAGS**: technical_architecture/integration (1.00), operations/deployment (0.80), security/testing (0.20)

> **TYPE**: detail

# VS Code Lockup Fix - Innovation Factory Workspace

## Issues Found and Fixed

### Issue 1: Duplicate MCP Configuration Files (CRITICAL)
**Problem:** Two separate MCP configuration files were present:
- `.vscode/mcp.json` - containing "polaris" server config
- `.vscode/mcp_servers.json` - containing "haiberdyn-knowledge" server config

VS Code was loading both files, causing **duplicate initialization** of MCP servers, which manifested as duplicate log messages appearing twice and causing resource contention.

**Fix:** 
- Consolidated both configurations into a single `.vscode/mcp.json` file
- Deleted the conflicting `.vscode/mcp_servers.json` file

### Issue 2: Crashing MCP Console Automation Service (CRITICAL)
**Problem:** The mcp-console-automation service was throwing repeated errors every 15 seconds:
```
TypeError: Cannot read properties of undefined (reading 'shouldTriggerInteractiveRecovery')
```

This error was occurring in `/usr/lib/node_modules/mcp-console-automation/dist/core/ConsoleManager.js` at line 7797, repeating every 15 seconds and actively hanging VS Code.

**Fix:**
- Disabled the `haiberdyn-knowledge` MCP server which depends on mcp-console-automation
- Kept the `polaris` server enabled

## Configuration Changes Made

### New `.vscode/mcp.json`:
```json
{
    "mcpServers": {
        "polaris": {
            "command": "/mnt/c/HaiberDyn-Local/github/polaris_venv/bin/python",
            "args": [
                "/mnt/c/HaiberDyn-Local/github/HaiberDyn/Polaris/mcp_stdio_server.py"
            ],
            "env": {
                "POLARIS_URL": "http://mcp.haiberdyn.local:7777",
                "PYTHONUNBUFFERED": "1"
            },
            "disabled": false
        },
        "haiberdyn-knowledge": {
            "command": "python",
            "args": [
                "/mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/haiberdyn_knowledge_mcp.py"
            ],
            "env": {
                "MEMORY_API_URL": "http://localhost:7700",
                "PYTHONPATH": "/mnt/c/HaiberDyn-Local/github"
            },
            "disabled": true
        }
    }
}
```

## Next Steps

1. **Delete cache:** Close VS Code completely and clear the .vscode extension cache:
   ```bash
   rm -rf ~/.vscode/extensions/GitHub.copilot-*
   ```

2. **Clear workspace logs:** The old error logs can be cleared:
   ```bash
   rm /mnt/c/Haiberdyn-Local/github/logs/mcp-*.log
   ```

3. **Restart VS Code:** Open the workspace fresh - the lockup should be resolved.

4. **Monitor:** Keep an eye on the output logs for any recurring errors. If issues persist, check:
   - `~/.vscode/extensions/GitHub.copilot-*/logs`
   - The workspace logs directory

## Root Cause Summary

The lockup was caused by a combination of:
1. **Duplicate MCP server initialization** leading to race conditions
2. **A buggy mcp-console-automation service** with a null reference error that was crashing every 15 seconds
3. Both running simultaneously, creating a feedback loop of failures and hangs

Disabling the problematic server and consolidating the configuration should restore VS Code stability.

