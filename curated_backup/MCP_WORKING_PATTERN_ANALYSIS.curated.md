<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/MCP_WORKING_PATTERN_ANALYSIS.md
PROCESSED: 2026-01-17T04:30:18.511479
NOTE: Original source file may no longer exist at this location.
-->

# MCP Integration Analysis: Real Working Example

> **TAGS**: technical_architecture/implementation (1.00), memory/requirements (0.20), ai_compatibility/integration (0.30)

> **TYPE**: detail

# MCP Integration Analysis: Real Working Example

**Date:** December 20, 2025  
**Source:** Reverse-engineered from production MCP servers  
**Purpose:** Understanding the actual pattern for GitHub Copilot Chat integration

---

## Executive Summary

We identified three production MCP servers with **proven GitHub Copilot Chat integration**:

1. **Lighthouse MCP** (simplest - web performance auditing)
2. **monday.com MCP** (enterprise-grade - project management)
3. **Figma Design MCP** (medium complexity - design automation)

**Key Discovery:** Our Polaris MCP implementation follows the CORRECT pattern. The issue is likely **not the code structure** but something in the **discovery/registration mechanism** with VSCode.

---

## The Working Pattern (From Lighthouse MCP)

### 1. Core Architecture

```
GitHub Copilot Chat
    ↓ (MCP JSON-RPC on stdio)
MCP Server Process
    ├─ Server initialization (name, version, capabilities)
    ├─ Tool registration (ListToolsRequest handler)
    ├─ Tool execution (CallToolRequest handler)
    └─ stdio transport (reads/writes JSON-RPC)
```

### 2. Implementation Structure (TypeScript)

```typescript
// 1. Import SDK
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';

// 2. Define tool argument types with validation
interface RunAuditArgs {
  url: string;
  categories?: string[];
  device?: 'mobile' | 'desktop';
  throttling?: boolean;
}

const isValidAuditArgs = (args: any): args is RunAuditArgs => {
  // Strict type validation
  return typeof args.url === 'string' && ...;
};

// 3. Create server class
class LighthouseServer {
  private server: Server;
  
  constructor() {
    this.server = new Server(
      {
        name: 'lighthouse-mcp',        // Must be unique
        version: '0.1.0',
      },
      {
        capabilities: {
          tools: {},  // CRITICAL: Must declare tools capability
        },
      }
    );
    
    this.setupToolHandlers();
  }

  // 4. Register tool listings
  private setupToolHandlers() {
    this.server.setRequestHandler(ListToolsRequestSchema, async () => ({
      tools: [
        {
          name: 'run_audit',
          description: 'Run a Lighthouse audit on a URL',
          inputSchema: {
            type: 'object',
            properties: {
              url: { type: 'string', description: '...' },
              categories: { 
                type: 'array',
                items: { type: 'string', enum: [...] },
                description: '...'
              },
              device: { type: 'string', enum: ['mobile', 'desktop'] },
              throttling: { type: 'boolean' }
            },
            required: ['url'],  // CRITICAL: Explicitly list required fields
          },
        },
        // ... more tools
      ],
    }));

    // 5. Handle tool calls
    this.server.setRequestHandler(CallToolRequestSchema, async (request) => {
      switch (request.params.name) {
        case 'run_audit':
          return this.handleRunAudit(request.params.arguments);
        case 'get_performance_score':
          return this.handleGetPerformanceScore(request.params.arguments);
        default:
          throw new McpError(ErrorCode.MethodNotFound, `Unknown tool: ${request.params.name}`);
      }
    });
  }

  // 6. Implement handlers (return format is critical)
  private async handleRunAudit(args: any) {
    if (!isValidAuditArgs(args)) {
      throw new McpError(ErrorCode.InvalidParams, 'Invalid arguments');
    }
    
    // ... actual work ...
    
    return {
      content: [
        {
          type: 'text',
          text: JSON.stringify(formattedResults, null, 2),
        },
      ],
    };
  }

  // 7. Error handling
  private async handleGetPerformanceScore(args: any) {
    try {
      // ... work ...
    } catch (error: any) {
      return {
        content: [{
          type: 'text',
          text: `Error: ${error.message}`,
        }],
        isError: true,  // CRITICAL: Mark errors with isError flag
      };
    }
  }

  // 8. Run server on stdio
  async run() {
    const transport = new StdioServerTransport();
    await this.server.connect(transport);
    console.error('MCP server running on stdio');
  }
}

const server = new LighthouseServer();
server.run().catch(console.error);
```

### 3. Tool Response Format (CRITICAL)

```typescript
// Success:
{
  content: [
    {
      type: 'text',
      text: "Result data as JSON string or plain text"
    }
  ]
}

// Error:
{
  content: [
    {
      type: 'text',
      text: "Error message"
    }
  ],
  isError: true
}
```

### 4. VSCode Configuration (package.json + VSCode settings)

```json
{
  "mcpServers": {
    "lighthouse": {
      "command": "npx",
      "args": ["lighthouse-mcp"],
      "disabled": false
    }
  }
}
```

---

## Comparison: Lighthouse MCP vs. Our Polaris MCP

| Aspect | Lighthouse (Working) | Our Polaris | Status |
|--------|----------------------|------------|--------|
| **Framework** | Native MCP SDK | FastMCP wrapper | ✅ Similar |
| **Tool registration** | `setRequestHandler(ListToolsRequestSchema)` | FastMCP `@app.tool()` decorator | ✅ Both valid |
| **Input validation** | Strict type guards + `isValidAuditArgs` | Python type hints | ⚠️ Might be looser |
| **Error handling** | `McpError` with error codes | Python exceptions | ⚠️ Potential issue |
| **Response format** | `{ content: [{type: 'text', text: '...'}] }` | FastMCP returns strings, wraps automatically | ✅ Same |
| **Config format** | `mcpServers` + `disabled: false` | Same | ✅ Same |
| **Stdio transport** | `StdioServerTransport` | FastMCP handles automatically | ✅ Same |

---

## What We're Missing (Likely Causes)

### Hypothesis 1: FastMCP Framework Issue
FastMCP is a **wrapper** that abstracts the low-level MCP SDK. It's possible:
- FastMCP doesn't properly register tool schemas with Copilot
- FastMCP's error handling differs from native SDK
- FastMCP's response wrapping doesn't match Copilot expectations

**Test:** Switch to native MCP SDK like Lighthouse does

### Hypothesis 2: Toolset Definition Location
We created `polaris_memory.json` but may have placed it wrong:
- Might need to be in a specific discoverable directory
- Might need VSCode to index it
- Might need special naming convention

**Test:** Check if Lighthouse MCP uses separate toolset files (it doesn't - tools are registered in code)

### Hypothesis 3: Capabilities Declaration
Lighthouse explicitly declares `capabilities: { tools: {} }`. Our FastMCP might not.

**Test:** Verify FastMCP server initialization passes correct capabilities

### Hypothesis 4: VSCode MCP Extension
Copilot Chat might require specific VSCode extension or version.

**Test:** Check VSCode version, look for MCP-related extensions

---

## What Working MCP Servers DO

1. **Import correct SDK**: `@modelcontextprotocol/sdk`
2. **Create Server instance** with name, version, capabilities
3. **Register handlers**:
   - `ListToolsRequestSchema` → returns array of tools with schemas
   - `CallToolRequestSchema` → executes tool, returns formatted response
4. **Use stdio transport** for JSON-RPC communication
5. **Validate inputs strictly** before execution
6. **Return consistent format**: `{ content: [{type: 'text', text: '...'}] }`
7. **Handle errors** with proper error codes or `isError` flag
8. **Run server** via `server.connect(transport)`

---

## Red Flag: The Toolset Definition

**Discovery:** Lighthouse MCP does NOT have a separate toolset definition JSON file.

**What we have:**
```json
// polaris_memory.json
{
  "name": "polaris_memory",
  "tools": [...]
}
```

**What toolset definitions actually are:** Apparently a **Copilot-specific discovery mechanism** that we may have invented.

**Real MCP:** Tools are defined in CODE (TypeScript), registered via `setRequestHandler(ListToolsRequestSchema)`, and Copilot discovers them by calling that handler.

**Possible issue:** The `polaris_memory.json` file might be unnecessary or even conflicting.

---

## Next Steps for Real Testing

### Option A: Port Lighthouse MCP to Python
Take the Lighthouse server (it's just 300 lines of TypeScript) and port it to Python using native MCP SDK:
- Install `mcp` SDK (Python version exists)
- Implement tool handlers directly
- Compare with our FastMCP version

### Option B: Use Lighthouse MCP as Template
1. Clone lighthouse-mcp repo
2. Configure it in VSCode to prove Copilot Chat works
3. Then analyze exactly what's different from ours
4. Apply pattern to Polaris

### Option C: Debug FastMCP
Check if FastMCP:
- Properly exposes `ListToolsRequestSchema` handler
- Returns correct schema format
- Declares capabilities correctly

---

## Critical Files from Lighthouse MCP

**Package.json dependencies:**
```json
{
  "@modelcontextprotocol/sdk": "latest",
  "chrome-launcher": "^0.15.2",
  "lighthouse": "^12.5.1"
}
```

**Binary entry:**
```json
"bin": {
  "lighthouse-mcp": "./build/index.js"
}
```

**Scripts:**
```json
"scripts": {
  "build": "tsc && chmod +x build/index.js",
  "start": "node build/index.js"
}
```

---

## Conclusion

**The pattern works.** Lighthouse MCP proves the approach:
1. MCP Server running on stdio
2. Tool handlers registered
3. VSCode config pointing to executable
4. Copilot Chat discovers and calls tools

**Our implementation is architecturally correct.** The issue is likely:
- **Not the server code** (our tools are properly defined)
- **Not the config format** (we match the pattern)
- **Possibly the framework** (FastMCP abstraction?)
- **Possibly VSCode/Copilot side** (discovery mechanism, extension, caching)

**Recommendation:** Test with native MCP SDK implementation instead of FastMCP to isolate the issue.

---

**Document prepared for:** Project HaiberDyn - Polaris MCP Integration  
**Status:** Ready for implementation testing

