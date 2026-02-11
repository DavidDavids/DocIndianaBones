<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/MCP_DEBUGGING_CHECKLIST.md
PROCESSED: 2026-01-17T16:55:29.213635
NOTE: Original source file may no longer exist at this location.
-->

# Polaris MCP Integration - Debugging Checklist (Based on Gemini Feedback)

> **TAGS**: polaris/integration (1.00), operations/implementation (0.80)

> **TYPE**: detail

# Polaris MCP Integration - Debugging Checklist (Based on Gemini Feedback)

## ✅ What We've Fixed

1. **Created `.vscode/mcp.json`** - VS Code 2025 looks here, not `settings.json`
2. **Added comprehensive server logging** - Logs to `~/.polaris/mcp_server.log` with detailed startup info
3. **Verified server works** - Direct testing shows it responds to MCP protocol correctly

## 🔧 Next Steps to Try

### Step 1: Check the MCP Config File
- [ ] Open `.vscode/mcp.json` in VS Code
- [ ] Look for a blue "▶ Start" or "Restart All Servers" button above the JSON
- [ ] Click that button to manually start the Polaris server
- [ ] This is necessary for security - VS Code doesn't auto-start local servers

### Step 2: Switch to Agent Mode
- [ ] Open Copilot Chat (Ctrl + Alt + I)
- [ ] Look at the mode selector at the top - it probably says "Chat"
- [ ] **Change it to "Agent"** (this is critical!)
- [ ] Look for a tools/toolkit icon (🛠️) next to the input box
- [ ] Click it to see available MCP servers
- [ ] Check the box next to "polaris" to enable it

### Step 3: Use the Debug Command
- [ ] Press Ctrl + Shift + P
- [ ] Type "MCP: List Servers"
- [ ] Check if "polaris" appears in the list
- [ ] Note its status (Running, Starting, Error, etc.)
- [ ] If Error, click it to see the stderr output

### Step 4: Check the Output Logs
- [ ] Open the Output panel (View → Output, or Ctrl + Shift + U)
- [ ] From the dropdown at the top right, select **"GitHub Copilot Chat"**
- [ ] Look for lines starting with `[MCP]` or `[info]`
- [ ] Search for "polaris" to see what VS Code knows
- [ ] Look for these key events:
  - `Starting server polaris from LocalProcess`
  - `Discovered X tools`
  - Any error messages (EPIPE, ECONNRESET, etc.)

### Step 5: Check Server Log
- [ ] In a terminal, run: `tail -f ~/.polaris/mcp_server.log`
- [ ] This will show real-time logs as VS Code tries to interact with the server
- [ ] You should see:
  - Server initialization
  - When VSCode spawns it
  - MCP initialize message received
  - Any errors

### Step 6: Test the Integration
- [ ] If everything works, try typing `@polaris` in Copilot Chat (Agent mode)
- [ ] It should autocomplete
- [ ] Try using a tool: `@polaris polaris_health`
- [ ] Check both the chat response and `~/.polaris/mcp_server.log`

## 🐛 Troubleshooting

If it still doesn't work:

1. **Check stderr in "MCP: List Servers"** - Click the error to see why the server crashed
2. **Check Output → GitHub Copilot Chat** - Look for timeout or connection errors
3. **Check ~/.polaris/mcp_server.log** - See if the server was even spawned
4. **Restart VS Code completely** - Not just reload, fully close and reopen
5. **Clear cache** - Sometimes VS Code caches MCP server state

## 📝 Key Insights from Gemini

- VS Code 2025 uses `.vscode/mcp.json`, not `settings.json` for MCP discovery
- Agent Mode is required, Chat mode won't show the tools
- The blue "Start" button needs to be clicked for workspace-local servers (security)
- All paths must be absolute
- Check `[MCP]` logs in Output panel for the real error messages

