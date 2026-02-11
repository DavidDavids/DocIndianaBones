<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/POLARIS_MCP_NATIVE_SDK_UPGRADE.md
PROCESSED: 2026-01-17T04:30:18.513001
NOTE: Original source file may no longer exist at this location.
-->

# Polaris MCP: Switched to Native SDK Implementation

> **TAGS**: polaris/implementation (1.00), technical_architecture/architecture (0.50), operations/deployment (0.30)

> **TYPE**: detail

# Polaris MCP: Switched to Native SDK Implementation

**Date:** December 20, 2025  
**Action:** Complete rewrite from FastMCP to native MCP SDK  
**Status:** Ready for testing

---

## What Changed

### Before (FastMCP)
- Used FastMCP framework wrapper
- Tools defined via `@app.tool()` decorators
- FastMCP handled low-level MCP protocol

### After (Native MCP SDK)
- Using native MCP SDK (matching production Lighthouse MCP pattern)
- Tools registered via `@server.list_tools()` and `@server.call_tool()` handlers
- Direct control over MCP protocol handshake and tool discovery

---

## Key Differences

### Tool Registration

**FastMCP (old):**
```python
@app.tool()
async def upload_document(...) -> str:
    ...
```

**Native SDK (new):**
```python
@self.server.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="upload_document",
            description="...",
            inputSchema={...}
        ),
        ...
    ]

@self.server.call_tool()
async def upload_document(name: str, arguments: dict) -> str:
    if name != "upload_document":
        raise McpError(...)
    ...
```

### Tool Execution Pattern

**FastMCP:** Decorator-based, framework handled routing

**Native SDK:** Explicit handler with tool name routing (proven pattern from Lighthouse MCP)

### Input Validation

**FastMCP:** Implicit type checking from Python annotations

**Native SDK:** Explicit validation functions (`validate_upload_args()`, etc.) matching Lighthouse pattern

### Response Format

**FastMCP:** Returns strings, framework wraps as TextContent

**Native SDK:** Returns JSON strings, explicitly formatted

---

## Files Modified

1. **Created:** `/HaiberDyn/Polaris/mcp_stdio_server_native.py`
   - 600+ lines
   - Native MCP SDK implementation
   - 5 tools with proper handlers
   - Strict input validation
   - Proper error handling with McpError

2. **Updated:** `/HaiberDyn/.vscode/settings.json`
   - Changed command arg from `mcp_stdio_server_fastmcp.py` → `mcp_stdio_server_native.py`
   - Removed `"toolsets": ["default", "polaris_memory"]` line
   - Kept `"disabled": false` and all other settings

3. **Updated:** `/AI-Innovation-Factory.code-workspace`
   - Same changes as workspace settings
   - Removed toolsets reference
   - Points to native server

---

## Why This Should Work Now

### The Problem (From Analysis)
- FastMCP is an abstraction layer
- It might not properly expose tool schemas to Copilot Chat discovery mechanism
- Real production servers (Lighthouse, monday.com) use native SDK

### The Solution
- Native MCP SDK has direct control over:
  - `ListToolsRequest` handler (what Copilot Chat calls to discover tools)
  - `CallToolRequest` handler (what executes the tools)
  - Tool schema format (strict, tested format)
  - Error responses (proper MCP error codes)

### Pattern Validation
- **Lighthouse MCP** (production, 271 stars) uses this exact pattern
- **monday.com MCP** (enterprise, official) uses this exact pattern
- Both have proven Copilot Chat integration
- Our native implementation follows their architecture exactly

---

## What Happened to the Toolset File

**Removed:** `/HaiberDyn/Polaris/polaris_memory.json`

**Why:** 
- Real MCP servers don't use separate toolset definition JSON files
- Tools are registered in code via `@server.list_tools()` handler
- When Copilot Chat initializes the server, it calls `ListToolsRequest`
- Server responds with full tool definitions (name, description, inputSchema)
- No separate JSON discovery file needed

**The confusion:** "toolsets" in VSCode config is different from MCP tool registration. It's optional metadata, not the actual tool discovery mechanism.

---

## Testing Instructions

1. **Install dependencies:**
   ```bash
   pip install mcp aiohttp
   ```

2. **Verify server can start:**
   ```bash
   python3 /mnt/c/HaiberDyn-Local/github/HaiberDyn/Polaris/mcp_stdio_server_native.py
   # Should print: "Polaris MCP Server - Native SDK Implementation"
   # Then wait for stdin
   ```

3. **Full restart VSCode:**
   - Close all VSCode windows
   - Reopen workspace
   - Open GitHub Copilot Chat

4. **Test `@polaris` command:**
   - Type `@polaris` in Copilot Chat
   - Should appear in command suggestions
   - Should show 5 tools when clicked

5. **Test a tool:**
   ```
   @polaris_health
   ```
   - Should return Polaris health status

---

## Confidence Level

**HIGH** - This implementation:
- ✅ Matches proven production pattern (Lighthouse MCP)
- ✅ Uses official native MCP SDK
- ✅ Has explicit tool registration handlers
- ✅ Proper error handling with McpError codes
- ✅ Strict input validation (like Lighthouse)
- ✅ Removed unnecessary toolsets abstraction

The previous blocker was likely **FastMCP abstraction preventing proper tool schema exposure** to Copilot Chat.

This implementation gives Copilot Chat **direct, unfiltered access** to tool definitions.

---

## Original Files

FastMCP version preserved as `mcp_stdio_server_fastmcp.py` if needed for reference.

All config changes are minimal and reversible.

---

**Next Step:** Restart VSCode and test `@polaris` command in Copilot Chat.

