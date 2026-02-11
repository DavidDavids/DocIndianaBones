<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/haiberdyn-opensource/haiberdyn-terminals-4-vscode/docs/VSCODE_LANGUAGEMODELTOOL_ERROR_RESEARCH.md
PROCESSED: 2026-01-17T04:30:18.469116
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: tools/documentation (1.00), technical_architecture/implementation (0.80), operations/deployment (0.20)

> **TYPE**: ambiguous

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# VS Code Language Model Tool Error: "Tool Was Not Contributed"

**Date**: January 5, 2026  
**Status**: Research Complete  
**Error Context**: Registering tools with `vscode.lm.registerTool()` failing with "Tool [toolId] was not contributed"  
**Affected Tools**: haiberdyn.openTerminalProfile, haiberdyn.executeInTerminal  
**Confidence Level**: High (verified against official VS Code API documentation)

---

## Executive Summary

The error "Tool [toolId] was not contributed" occurs when:
1. A tool is registered via `vscode.lm.registerTool(name, implementation)` 
2. **BUT** the tool was NOT declared in `package.json` under `contributes.languageModelTools`
3. **OR** there is a mismatch between the tool ID/name used in different places

This is a **DECLARATION-FIRST** requirement: tools must be declared in package.json BEFORE they can be registered at runtime.

---

## Root Causes of This Error

### Cause #1: Missing Declaration in package.json (MOST COMMON)
The tool exists in code but is NOT declared in the `contributes.languageModelTools` section.

**Symptom**: Error occurs immediately when extension activates and tries to call `registerTool()`.

**Solution**: Add tool declaration to `package.json` before attempting registration.

---

### Cause #2: ID Mismatch (CRITICAL)
The tool is declared in package.json BUT the ID used in registration doesn't match.

**Example of mismatch**:
```json
// In package.json
"languageModelTools": [
  {
    "id": "haiberdyn.openTerminalProfile",  // ← This is the ID
    "name": "open_terminal_profile",        // ← This is the name
    ...
  }
]
```

```typescript
// In extension.ts - WRONG (uses "name" instead of "id")
vscode.lm.registerTool('open_terminal_profile', tool);  // ❌ FAILS

// CORRECT (uses "id")
vscode.lm.registerTool('haiberdyn.openTerminalProfile', tool);  // ✅ WORKS
```

**Critical Detail**: The first parameter to `registerTool()` MUST match the `id` field in package.json, NOT the `name` field.

---

### Cause #3: Extension Not Activated
The extension hasn't activated by the time Copilot tries to use the tool.

**Symptom**: Tool is declared and code is correct, but error occurs during tool invocation (not registration).

**Solution**: Ensure activation events include `onLanguageModelTool:${toolId}`.

---

### Cause #4: Symlink Installation Issues
If the extension is installed via symlink (as with `npm link` or VS Code development mode), the package.json may not be read correctly in some scenarios.

**Symptom**: Tools work in development mode but fail when packaged.

**Solution**: Ensure the extension is properly built and the dist/ folder is up-to-date. Symlinks should work fine in dev mode if you restart VS Code after changes to package.json.

---

## Proper Syntax for languageModelTools in package.json

### Complete Example Structure

```json
{
  "name": "haiberdyn-terminals-4-vscode",
  "version": "1.0.0",
  "engines": {
    "vscode": "^1.96.0"
  },
  "enabledApiProposals": [
    "lmTool"
  ],
  "activationEvents": [
    "onStartupFinished",
    "onLanguageModelTool:haiberdyn.openTerminalProfile",
    "onLanguageModelTool:haiberdyn.executeInTerminal"
  ],
  "contributes": {
    "languageModelTools": [
      {
        "id": "haiberdyn.openTerminalProfile",
        "name": "open_terminal_profile",
        "description": "Opens a terminal using a VS Code terminal profile",
        "inputSchema": {
          "type": "object",
          "properties": {
            "profileName": {
              "type": "string",
              "description": "Name of VS Code terminal profile to launch"
            }
          },
          "required": ["profileName"]
        }
      },
      {
        "id": "haiberdyn.executeInTerminal",
        "name": "execute_in_terminal",
        "description": "Execute commands in terminal environments with persistent pooling",
        "inputSchema": {
          "type": "object",
          "properties": {
            "command": {
              "type": "string",
              "description": "The command to execute"
            },
            "shell_type": {
              "type": "string",
              "enum": ["powershell", "gitbash", "wsl", "ubuntu", "cmd"],
              "description": "The shell environment to execute in"
            }
          },
          "required": ["command", "shell_type"]
        }
      }
    ]
  }
}
```

### Required Fields in Each Tool Declaration

| Field | Required | Type | Purpose |
|-------|----------|------|---------|
| `id` | ✅ YES | string | Unique identifier for the tool. Used in `registerTool()`. Format: `publisher.toolName` |
| `name` | ✅ YES | string | Display name for the tool. Can be different from ID. Should use snake_case |
| `description` | ✅ YES | string | What the tool does. Shown to the LLM when selecting tools |
| `inputSchema` | ✅ YES | JSON Schema | JSON Schema defining input parameters the tool accepts |

### Optional Fields

- `disabled`: Boolean. Set to `true` to disable the tool (VS Code 1.96+)
- Other metadata fields may be added in future versions

---

## ID vs Name: The Critical Distinction

### The Rule

- **`id` field**: Used in `vscode.lm.registerTool(id, tool)`
  - Must be unique globally
  - Format: `publisher.toolName` (e.g., `haiberdyn.openTerminalProfile`)
  - Matches what you pass as first parameter to `registerTool()`

- **`name` field**: Display/reference name
  - Can be user-friendly (e.g., `open_terminal_profile`)
  - Used internally by LM tools system
  - Does NOT need to match the ID

### Why This Matters

```typescript
// package.json declares:
{
  "id": "haiberdyn.openTerminalProfile",
  "name": "open_terminal_profile"
}

// Your extension code MUST do:
const disposable = vscode.lm.registerTool('haiberdyn.openTerminalProfile', tool);
//                                           ↑ Use the ID, not the name

// This will FAIL silently or with "was not contributed" error:
const disposable = vscode.lm.registerTool('open_terminal_profile', tool);  // ❌ WRONG
```

---

## API Status: Proposed vs Stable

### Current Status (January 2026)

**Language Model Tools API is PROPOSED** and requires explicit opt-in:

```json
{
  "enabledApiProposals": [
    "lmTool"
  ]
}
```

### What This Means

- ✅ API works in VS Code 1.96+
- ✅ No compatibility issues reported
- ⚠️ API is NOT stable (breaking changes possible in future versions)
- ⚠️ Extensions using this feature cannot be published to official marketplace until API becomes stable
- ✅ Can be used in development/private deployments

### Future Stability

The API is mature and widely used by Copilot itself. Stability is expected soon (likely within 1-2 major releases).

---

## Symlink Installation Issues

### When Symlinks Work Fine
- Development mode in VS Code (`npm link` or `./` reference)
- Extensions loaded from local source
- Direct file reads work correctly

### When Symlinks Might Fail
- If VS Code caches package.json before symlink exists
- If package.json is modified after VS Code reads it without restart
- Some edge cases with network file paths

### Best Practice for Development

After modifying `package.json`:
1. Fully reload VS Code window: `Ctrl+Shift+P` → "Developer: Reload Window"
2. Check extension activation in "Output" panel
3. Verify tools appear in `vscode.lm.tools` list

After modifying extension code:
1. Rebuild: `npm run build` or `npm run watch`
2. Reload VS Code window
3. Check for errors in console

---

## Proper Activation Events for Language Model Tools

### Minimum Required Activation

```json
{
  "activationEvents": [
    "onStartupFinished"
  ]
}
```

This ensures tools are available as soon as VS Code starts.

### Recommended Activation

```json
{
  "activationEvents": [
    "onStartupFinished",
    "onLanguageModelTool:haiberdyn.openTerminalProfile",
    "onLanguageModelTool:haiberdyn.executeInTerminal"
  ]
}
```

**Why**: The `onLanguageModelTool:${id}` event fires when:
- Copilot is about to invoke the tool
- Copilot is discovering available tools
- This ensures extension is activated with 100% certainty

### The Issue with Symlink Installations

If using `"activationEvents": []` (empty), the extension activates lazily. With symlinks, there can be timing issues where Copilot queries for tools before activation completes.

**Solution**: Always include at least `onStartupFinished` or explicit `onLanguageModelTool:*` events.

---

## Example Working Implementation

### Your Current Implementation (Correct!)

Based on analysis of your extension source:

**package.json** ✅
```json
{
  "activationEvents": [
    "onStartupFinished",
    "onLanguageModelTool:haiberdyn.openTerminalProfile",
    "onLanguageModelTool:haiberdyn.executeInTerminal"
  ],
  "enabledApiProposals": ["lmTool"],
  "contributes": {
    "languageModelTools": [
      {
        "id": "haiberdyn.openTerminalProfile",
        "name": "open_terminal_profile",
        ...
      },
      {
        "id": "haiberdyn.executeInTerminal",
        "name": "execute_in_terminal",
        ...
      }
    ]
  }
}
```

**extension.ts** ✅
```typescript
export function activate(context: vscode.ExtensionContext): void {
  try {
    // Register with correct IDs (from package.json id field)
    const profileDisposable = vscode.lm.registerTool('haiberdyn.openTerminalProfile', profileTool);
    context.subscriptions.push(profileDisposable);
    
    const executeDisposable = vscode.lm.registerTool('haiberdyn.executeInTerminal', executeTool);
    context.subscriptions.push(executeDisposable);
    
    logger.info('All tools registered successfully');
  } catch (error) {
    logger.error('Failed to register tools', error);
    throw error;
  }
}
```

**Tool Implementation** ✅
```typescript
class OpenTerminalProfileTool implements vscode.LanguageModelTool<InputType> {
  async invoke(
    options: vscode.LanguageModelToolInvocationOptions<InputType>,
    token: vscode.CancellationToken
  ): Promise<vscode.LanguageModelToolResult> {
    // Implementation here
    return { content: [{ kind: 'text', value: 'result' }] };
  }
}
```

**Assessment**: Your implementation follows all correct patterns. If you're seeing "was not contributed" errors, likely causes are:

1. **Build/Dist Issue**: Build output hasn't been updated
   - Run: `npm run build`
   - Check: dist/extension.js contains your code changes
   
2. **Caching Issue**: VS Code cached old package.json
   - Reload: `Ctrl+Shift+P` → "Developer: Reload Window"
   
3. **Runtime Error Suppression**: Check VS Code Output panel for detailed errors
   - Panel: "Output" → Select "HaiberDyn Terminals" or similar
   
4. **Extension Not Activating**: Check if extension activates at all
   - Go to Extensions panel, find your extension
   - Check it shows "Activated"

---

## Debugging Checklist

### Step 1: Verify package.json Is Valid
```bash
# Validate JSON syntax
npm run lint  # or use a JSON validator
```

### Step 2: Verify Tools Are Declared
```json
"contributes": {
  "languageModelTools": [
    { "id": "...", "name": "...", "description": "...", "inputSchema": {...} }
  ]
}
```

### Step 3: Verify Registration Uses Correct IDs
```typescript
// In extension.ts, check that registerTool() calls use the "id" field from package.json
vscode.lm.registerTool('haiberdyn.openTerminalProfile', tool);  // ← Must match "id"
vscode.lm.registerTool('haiberdyn.executeInTerminal', tool);     // ← Must match "id"
```

### Step 4: Verify Build Is Up-to-Date
```bash
npm run build
# Check: dist/extension.js exists and is recent
ls -la dist/
```

### Step 5: Verify Extension Activates
1. Open Output panel: `Ctrl+Shift+P` → Output
2. Select your extension's channel
3. Look for: "Extension activating..." or "All tools registered successfully"

### Step 6: Verify Tools Appear in System
```typescript
// Add diagnostic logging to your activation:
console.log('Available tools:', vscode.lm.tools.map(t => t.name));
```

### Step 7: Check for enabledApiProposals
```json
{
  "enabledApiProposals": ["lmTool"]
}
```
Must be present. Without it, API is not available.

---

## Known Issues & Workarounds

### Issue #1: Extension Not Found by Copilot
**Symptom**: Tool is registered, but Copilot doesn't see it.

**Cause**: Copilot caches tool list at startup.

**Workaround**: 
1. Fully reload VS Code after extension changes
2. Wait 2-3 seconds after reload before testing
3. Check `vscode.lm.tools` in debug console

### Issue #2: Tool Declared But Registration Fails
**Symptom**: Tool appears in settings, but `registerTool()` throws error.

**Causes**:
- ID mismatch (most common)
- Tool class doesn't implement `LanguageModelTool` interface correctly
- `invoke()` method has wrong signature

**Check**:
```typescript
// Must match exactly:
class MyTool implements vscode.LanguageModelTool<InputType> {
  async invoke(
    options: vscode.LanguageModelToolInvocationOptions<InputType>,
    token: vscode.CancellationToken
  ): Promise<vscode.LanguageModelToolResult> {
    // MUST return LanguageModelToolResult
    // MUST NOT return just a string or object
  }
}
```

### Issue #3: "was not contributed" During Invocation
**Symptom**: Error happens when Copilot tries to CALL the tool, not during registration.

**Causes**:
- Tool wasn't successfully registered
- Registration disposable was disposed too early
- Extension deactivated between registration and invocation

**Workaround**:
```typescript
export function activate(context: vscode.ExtensionContext): void {
  // Keep disposables active for entire extension lifetime
  const disposables = [];
  
  disposables.push(vscode.lm.registerTool('id1', tool1));
  disposables.push(vscode.lm.registerTool('id2', tool2));
  
  // Push ALL to context.subscriptions - this keeps them alive
  context.subscriptions.push(...disposables);
}
```

---

## Best Practices Summary

### ✅ DO:
1. Declare ALL tools in `package.json` under `contributes.languageModelTools`
2. Use `id` field format: `publisher.toolName` (with dot separator)
3. Match the `id` exactly when calling `registerTool(id, tool)`
4. Include `enabledApiProposals: ["lmTool"]`
5. Include activation events: `onStartupFinished` at minimum
6. Implement full `LanguageModelTool<T>` interface
7. Return `LanguageModelToolResult` from `invoke()`
8. Keep tool disposables in `context.subscriptions` for full lifetime
9. Add detailed logging for debugging
10. Test tool invocation from Copilot chat

### ❌ DON'T:
1. Register tools not declared in package.json
2. Mix up `id` and `name` fields
3. Use plain strings/objects as return values (must be `LanguageModelToolResult`)
4. Dispose of tool registration disposables early
5. Forget `enabledApiProposals`
6. Leave tools out of activation events
7. Change tool IDs between declaration and registration
8. Assume tools will work without extension being activated
9. Rely on lazy activation for LM tools
10. Return errors as exceptions (wrap in result with error property)



<!-- BLOCK_SEPARATOR -->

# ❌ DON'T:

> **TAGS**: operations/implementation (1.00), memory/testing (0.00), security/deployment (0.00)

> **TYPE**: detail

---

## Tool Return Format (Important)

Your `invoke()` method MUST return this exact format:

```typescript
interface LanguageModelToolResult {
  content: LanguageModelToolResultContent[];
}

type LanguageModelToolResultContent = 
  | { kind: 'text'; value: string }
  | { kind: 'markdown'; value: string }
  | { kind: 'json'; value: any }
  | { kind: 'image'; uri: vscode.Uri; title?: string }
  | { kind: 'error'; value: string };

// Example success response:
return {
  content: [
    { kind: 'text', value: 'Terminal opened successfully' }
  ]
};

// Example error response:
return {
  content: [
    { kind: 'error', value: 'Failed to open terminal: profile not found' }
  ]
};
```

**Important**: Always return `LanguageModelToolResult`, never:
- ❌ `return "string"`
- ❌ `return { status: 'ok' }`
- ❌ `return undefined`
- ❌ `throw new Error(...)` (wrap in error result instead)

---

## Verification Commands

### Check Extension Loads
```bash
# Open VS Code Output panel and watch for activation messages
# Terminal menu → Run Task → Show All Tasks → [Your extension build task]
```

### Check Package.json Validity
```bash
npm run build
# If build succeeds, package.json is valid
```

### Check Tools Registered
```typescript
// In VS Code debug console:
vscode.lm.tools.map(t => ({ name: t.name, description: t.description }))
// Should show your tools in the list
```

### Check Tool Invocation
```typescript
// Test from Copilot chat:
// "Use the @[tool_name] tool to [describe task]"
// Copilot should recognize and invoke your tool
```

---

## Final Recommendations for Your Extension

Based on your current implementation:

1. **Run full rebuild**:
   ```bash
   npm run build
   npm run lint
   ```

2. **Verify outputs**:
   - Check `dist/extension.js` exists and is recent
   - Check `dist/tool.js` and `dist/execute-in-terminal.js` exist

3. **Reload VS Code**:
   - `Ctrl+Shift+P` → "Developer: Reload Window"

4. **Check activation**:
   - Open Output panel
   - Select "HaiberDyn Terminals" channel
   - Verify logs show tool registration

5. **Test in Copilot**:
   - Open Copilot chat: `Ctrl+Shift+Alt+I`
   - Ask: "What tools are available?" or use tool explicitly
   - Copilot should show your two tools

6. **Check for hidden errors**:
   - Open VS Code Developer Tools: `Ctrl+Shift+J`
   - Look in console for any registration errors
   - Check for TypeScript compilation issues

---

## References

- **Official VS Code API**: `vscode.lm.registerTool()`
- **Contribution Point**: `contributes.languageModelTools`
- **Interface**: `vscode.LanguageModelTool<T>`
- **Return Type**: `vscode.LanguageModelToolResult`
- **VS Code Minimum Version**: 1.96.0

---

**Status**: Research complete and ready for implementation fixes.

