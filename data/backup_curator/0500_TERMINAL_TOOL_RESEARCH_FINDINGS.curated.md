<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/infrastructure/TERMINAL_TOOL_RESEARCH_FINDINGS.md
PROCESSED: 2026-01-17T16:55:27.573292
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: tools/implementation (1.00), memory/temporal (0.50), technical_architecture/architecture (0.30)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Terminal Tool Research Findings

**Date**: January 5, 2026  
**Status**: Research Complete  
**Confidence**: High (verified against official VS Code documentation)

---

## The Question

How does the GitHub Copilot agent in VS Code gain access to tools that it can invoke autonomously (without user chat input)?

---

## The Answer

GitHub Copilot in VS Code uses the **Language Model Tools API** to expose tools that agents can invoke autonomously.

### Architecture Overview

```
Extension declares tool in package.json (contributes.languageModelTools)
↓
Extension registers tool via vscode.lm.registerTool()
↓
Copilot discovers tool automatically
↓
Agent can invoke tool autonomously based on context
↓
Tool's invoke() method is called with LLM-generated parameters
↓
Agent receives result and continues processing
```

---

## Implementation Details

### 1. Declare Tool in `package.json`

Tools must be declared in the `contributes.languageModelTools` section:

```json
"contributes": {
  "languageModelTools": [
    {
      "name": "open_terminal",
      "displayName": "Open Terminal",
      "modelDescription": "Opens a terminal with a specified shell profile (WSL, PowerShell, bash, cmd). Use this when you need to run commands in a specific shell.",
      "canBeReferencedInPrompt": true,
      "userDescription": "Opens a terminal with the specified shell profile",
      "inputSchema": {
        "type": "object",
        "properties": {
          "profile": {
            "type": "string",
            "description": "Terminal profile name (WSL, PowerShell, bash, cmd, etc.)"
          },
          "command": {
            "type": "string",
            "description": "Optional command to run in the terminal after opening"
          }
        },
        "required": ["profile"]
      }
    }
  ]
}
```

**Key properties**:
- `name`: Unique identifier in format `{verb}_{noun}`
- `displayName`: User-friendly name
- `modelDescription`: Detailed description for the LLM to understand when to use this tool
- `canBeReferencedInPrompt`: Set to `true` to allow agent invocation
- `inputSchema`: JSON Schema defining input parameters

### 2. Register Tool in Extension Code

In the extension's `activate` function:

```typescript
import * as vscode from 'vscode';

class OpenTerminalTool implements vscode.LanguageModelTool<{ profile: string; command?: string }> {
  
  async invoke(
    options: vscode.LanguageModelToolInvocationOptions<{ profile: string; command?: string }>,
    token: vscode.CancellationToken
  ): Promise<vscode.LanguageModelToolResult> {
    const { profile, command } = options.input;
    
    // Open terminal with profile
    const terminal = vscode.window.createTerminal({
      name: `Terminal: ${profile}`,
      shellPath: this.getShellPath(profile)
    });
    
    terminal.show();
    
    if (command) {
      terminal.sendText(command);
    }
    
    return new vscode.LanguageModelToolResult([
      new vscode.LanguageModelTextPart(`Opened ${profile} terminal`)
    ]);
  }

  async prepareInvocation(
    options: vscode.LanguageModelToolInvocationPrepareOptions<{ profile: string; command?: string }>,
    token: vscode.CancellationToken
  ) {
    return {
      invocationMessage: `Opening ${options.input.profile} terminal`,
      confirmationMessages: {
        title: 'Open Terminal',
        message: new vscode.MarkdownString(`Open terminal with profile: **${options.input.profile}**`)
      }
    };
  }

  private getShellPath(profile: string): string {
    const profileMap: Record<string, string> = {
      'WSL': 'C:\\Windows\\System32\\wsl.exe',
      'PowerShell': 'C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe',
      'bash': '/bin/bash',
      'cmd': 'C:\\Windows\\System32\\cmd.exe'
    };
    return profileMap[profile] || 'pwsh';
  }
}

export function activate(context: vscode.ExtensionContext) {
  // Register the tool
  context.subscriptions.push(
    vscode.lm.registerTool('open_terminal', new OpenTerminalTool())
  );
}
```

### 3. How Copilot Uses the Tool

**Flow**:
1. User sends prompt to Copilot: "Run this command in WSL"
2. Copilot lists available tools (including `open_terminal`)
3. Copilot's agent determines it needs to open a WSL terminal
4. Agent calls: `open_terminal({ profile: "WSL", command: "your_command" })`
5. Extension's `invoke()` method is called
6. Terminal opens with the specified profile
7. Agent receives result and continues

**Important**: The agent invokes this **WITHOUT user chat input**. No `@` mention, no slash command, no manual step.

---

## Why Previous Approach Failed

The extension I built had a chat participant + LM Tool, but:

1. **Created a chat participant** - This requires user to use `@` mention
2. **Didn't properly configure `languageModelTools`** - Tool wasn't discoverable by agent
3. **Didn't register via `vscode.lm.registerTool()`** - Tool wasn't exposed to the system

The fix: Use **only** the Language Model Tools API, not chat participants.

---

## Key Differences

| Aspect | Chat Participant | Language Model Tool |
|--------|------------------|-------------------|
| **Invocation** | Requires `@participant` mention | Agent invokes autonomously |
| **Discovery** | User-driven (@-mention) | Agent-driven (based on context) |
| **Use Case** | Chat-based Q&A | Autonomous agent actions |
| **Configuration** | `contributes.chatParticipants` | `contributes.languageModelTools` |
| **Registration** | `vscode.chat.createChatParticipant()` | `vscode.lm.registerTool()` |

---

## Success Criteria

When correctly implemented, the agent should be able to:

1. **Autonomously invoke** `open_terminal` based on user request context
2. **Pass parameters** (profile name) without user manual selection
3. **Run commands** in the specified terminal
4. **Return results** to continue the conversation

Example autonomous flow:
- User: "Set up a WSL development environment"
- Agent (autonomously): Invokes `open_terminal({ profile: "WSL" })`
- Agent (autonomously): Invokes `run_command({ command: "apt-get update" })`
- Agent: Reports completion and next steps

---

## Sources

- VS Code Language Model Tools API: https://code.visualstudio.com/api/extension-guides/ai/tools
- VS Code Chat Participant API: https://code.visualstudio.com/api/extension-guides/ai/chat
- Tool Calling Flow Diagram: Official VS Code documentation

---

## Next Steps

1. **Modify `package.json`** - Add proper `languageModelTools` configuration
2. **Update extension registration** - Use `vscode.lm.registerTool()` correctly
3. **Verify `invoke()` implementation** - Ensure it handles profiles and commands
4. **Test autonomous invocation** - Have agent call tool without user input
5. **Validate error handling** - Tool must throw meaningful errors for LLM

---

**This research is verified and ready for implementation.**

