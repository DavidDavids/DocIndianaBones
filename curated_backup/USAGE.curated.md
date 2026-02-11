<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/USAGE.md
PROCESSED: 2026-01-17T04:30:17.457192
NOTE: Original source file may no longer exist at this location.
-->

# How to Use PROJECT MAGIC in VS Code Copilot

> **TAGS**: tools/implementation (1.00), logic_flows/architecture (0.80), natural_assistant/documentation (0.20)

> **TYPE**: detail

# How to Use PROJECT MAGIC in VS Code Copilot

## Basic Usage

PROJECT MAGIC exposes 4 tools to VS Code Copilot:

### 1. `query_substrate`
Ask Copilot about your codebase. It will search the knowledge graph.

**Example**:
```
"What do we know about MCP integration?"
```

Copilot will search the semantic knowledge graph and return relevant files, documentation, and relationships.

### 2. `index_repo_files`
Trigger indexing of specific files or directories.

**Example**:
```
"Index the Substrate/Agent folder"
```

Updates knowledge graph with latest code changes.

### 3. `store_finding`
Save your observations to Substrate memory for future reference.

**Example**:
```
"Store this finding: MCP requires Python 3.12+ and FastMCP library"
```

### 4. `get_status`
Check if PROJECT MAGIC and Substrate are healthy.

**Example**:
```
"Get PROJECT MAGIC status"
```

Returns health of MCP server, Agent, and Memory services.

## Real-World Examples

### Load a Project
```
"Load the vscode-magic project structure"
```
Returns: Directory structure, file purposes, key components

### Find Related Code
```
"Show me all encryption-related files"
```
Returns: `ConfettiEncryption/`, imports, related docs

### Understand a Concept
```
"Explain the Task system in Substrate"
```
Returns: Task model, usage examples, integration points

### Get Dependencies
```
"What files import from Substrate/Memory?"
```
Returns: All importers, dependency graph

### Fuzzy Path Matching (Key Feature)
```
"Show me the MCP guide" 
```
Returns: Even if you don't know exact path, finds `HaiberDyn/tools/mcp_servers/polaris/MCP_INTEGRATION_GUIDE.md`

## Tips

1. **Be natural**: "Load X" works like human memory recall
2. **Use concepts**: "encryption", "MCP", "substrate" instead of exact paths
3. **Cross-domain**: Combine ideas: "MCP + Substrate + async"
4. **Incremental**: Narrow searches with follow-ups

## Limitations

- Indexed on startup; file changes need `index_repo_files` call
- Searches are semantic, not full-text (by design)
- Complex queries may need refinement

## See Also

- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - Common issues
- [ARCHITECTURE.md](ARCHITECTURE.md) - How it works under the hood

