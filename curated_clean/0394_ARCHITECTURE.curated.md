<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/vscode-magic/docs/ARCHITECTURE.md
PROCESSED: 2026-01-17T16:55:26.480690
NOTE: Original source file may no longer exist at this location.
-->

# Architecture Deep Dive

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.50), ai_compatibility/requirements (0.30)

> **TYPE**: ambiguous

# Architecture Deep Dive

## System Overview

PROJECT MAGIC is a bridge between VS Code Copilot and the HaiberDyn codebase via the Model Context Protocol (MCP).

```
┌─────────────────────────────────────────────────────────────────┐
│                       VS Code Copilot                           │
│                                                                 │
│  User: "What do we know about MCP?"                            │
└────────────────────────┬────────────────────────────────────────┘
                         │ MCP Protocol (stdio)
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                   PROJECT MAGIC MCP Server                      │
│                    (mcp_server.py)                              │
│                                                                 │
│  Tools: query_substrate, index_repo_files, store_finding, ...  │
└────────┬─────────────────────────┬──────────────────┬───────────┘
         │                         │                  │
    HTTP │                     HTTP │              HTTP│
         │                         │                  │
         ▼                         ▼                  ▼
    ┌──────────┐          ┌──────────────┐   ┌─────────────┐
    │Substrate/│          │Substrate/    │   │Substrate/   │
    │Agent     │          │Memory        │   │Admin        │
    │(7701)    │          │(7700)        │   │(optional)   │
    └──────────┘          └──────────────┘   └─────────────┘
         ▲                      ▲
         │                      │
         └──────────────────────┘
           Substrate Services
         (HaiberDyn/Substrate/)
```

## Component Responsibilities

### 1. MCP Server (mcp_server.py)

**Purpose**: Expose tools to VS Code via MCP protocol

**Key Features**:
- Receives requests from Copilot via stdio
- Routes to appropriate handlers
- Returns JSON responses
- Handles errors gracefully

**MCP Protocol**: Binary protocol for tool definitions and calls
- Copilot sends: `{"jsonrpc": "2.0", "method": "tools/call", ...}`
- MCP Server responds: Tool results as JSON

**Tools Exposed**:
1. `query_substrate` - Search knowledge graph
2. `index_repo_files` - Trigger re-indexing
3. `store_finding` - Save to memory
4. `get_status` - Health check

### 2. Substrate Client (substrate_client.py)

**Purpose**: HTTP bridge to Substrate services

**Responsibilities**:
- Talk to Substrate/Agent (port 7701) for queries
- Talk to Substrate/Memory (port 7700) for persistence
- Handle retries and timeouts
- Health checks

**Error Handling**:
- Graceful degradation if Substrate down
- Exponential backoff on failures
- Request timeouts (30s default)

### 3. Knowledge Indexer (knowledge_indexer.py)

**Purpose**: Scan HaiberDyn repo and build semantic knowledge graph

**Process**:

```
1. Scan Repository
   └─ Walk /HaiberDyn directory tree
   └─ Collect all files matching scope (all|code|docs)
   └─ Extract: path, type, size, modification time

2. Extract Metadata (Per File)
   └─ Parse file header/structure
   └─ Identify: imports, dependencies, domain
   └─ Generate: tokens, tags, concepts
   
3. Build Knowledge Graph
   └─ Create concept-to-file mappings
   └─ Link dependencies bidirectionally
   └─ Add metadata: owner, status, related_projects
   
4. Publish to Substrate/Memory
   └─ Send entire graph to Memory service
   └─ Memory persists as indexed JSON + Whoosh indexes
```

**Tagging Strategy** (Phase 3, configurable):
- **Automatic**: Extract from folder structure, filenames
  - `/HaiberDyn/tools/mcp_servers/polaris/` → [mcp, polaris, tool, integration]
- **Semantic**: Analyze content
  - File with "AES" + "RSA" imports → [cryptography, encryption]
- **Manual**: `.graphmeta.yaml` overrides (optional)

### 4. Configuration (config/settings.py)

**Sourced From**:
- Environment variables (loaded via .env)
- Defaults if not specified

**Key Settings**:
- Substrate URLs (agent, memory)
- Repository root path
- Index scope (all/code/docs)
- Tagging strategy
- Retry/timeout limits

## Data Flow Diagram

### Query Flow

```
Copilot User Input
    │
    ▼
MCP Server receives query_substrate("what about MCP?")
    │
    ▼
SubstrateClient.query("what about MCP?")
    │
    ├─► HTTP POST to http://localhost:7701/query
    │   (Substrate/Agent endpoint)
    │
    ▼
Agent processes query against Memory
    │
    ├─► Looks up semantic similarity in Memory
    ├─► Searches knowledge graph
    ├─► Returns: relevant files, paths, summaries
    │
    ▼
SubstrateClient receives response
    │
    ▼
MCP Server formats as tool result
    │
    ▼
Copilot displays to user
```

### Indexing Flow

```
User calls: index_repo_files() or startup indexing
    │
    ▼
KnowledgeIndexer.scan_repository()
    │
    ├─► Walk HaiberDyn folder tree
    ├─► Collect file paths (respecting scope)
    │
    ▼
For each file: extract_metadata()
    │
    ├─► Parse file content
    ├─► Identify imports, concepts, domain
    ├─► Generate semantic tags
    │
    ▼
KnowledgeIndexer.build_semantic_graph()
    │
    ├─► Build concept → [files] mappings
    ├─► Build file → [dependencies] mappings
    ├─► Add metadata (project, owner, etc.)
    │
    ▼
SubstrateClient.store(knowledge_graph)
    │
    ├─► HTTP POST to http://localhost:7700/index
    │   (Substrate/Memory endpoint)
    │
    ▼
Memory persists graph
    │
    ├─► Stores as JSON
    ├─► Builds Whoosh indexes for full-text search
    │
    ▼
Indexing complete
```

## Integration Points

### With VS Code

1. **Discovery**: VS Code reads `~/.claude/settings.local.json`
2. **Launch**: Spawns `python /path/to/mcp_server.py` as subprocess
3. **Communication**: Pipes stdin/stdout for MCP protocol
4. **Tool Registration**: MCP server declares tools, VS Code lists them

### With Substrate/Agent

1. **Query Interface**: HTTP POST to `/query` endpoint
2. **Request Format**: JSON with query string and context
3. **Response Format**: JSON with results and metadata

### With Substrate/Memory

1. **Storage Interface**: HTTP POST to `/index` endpoint
2. **Index Format**: Knowledge graph dict with concepts, files, relationships
3. **Persistence**: Memory stores as JSON + Whoosh indexes

## Design Decisions

### Why MCP?
- Official standard for LLM tool integration
- Native support in VS Code Copilot
- Stdio transport (lightweight, no network overhead)
- Tool discovery and parameter validation built-in

### Why Substrate Client (not direct HTTP)?
- Single point of error handling
- Configurable retries and timeouts
- Simplified testing (can mock SubstrateClient)
- Separation of concerns

### Why Separate Indexer Class?
- Repository scanning can be expensive
- Decoupled from MCP server (can run standalone)
- Reusable for batch jobs, incremental updates
- Clear interface for Phase 4+ optimizations

### Why Knowledge Graph (not raw search)?
- Semantic search vs. keyword matching
- Relationships preserved (files know their dependencies)
- Human-friendly (fuzzy matching supported)
- Scalable (graph structure optimized for traversal)

## Performance Characteristics

| Operation | Expected Time | Bottleneck |
|-----------|---------------|-----------|
| Query Substrate | <1s | Network to 7701 |
| Full Repo Index | 5-15s (2K files) | Disk I/O + parsing |
| Incremental Index | <1s | Only changed files |
| Health Check | <100ms | Network round-trip |

## Future Enhancements (Beyond Phase 5)

1. **Incremental Indexing**: Watch files, re-index on change
2. **Caching Layer**: Cache frequent queries
3. **Semantic Embeddings**: Use LLM embeddings for smarter search
4. **Audit Logging**: Track what was queried, by whom
5. **Multi-Repo**: Index multiple codebases
6. **Plugin System**: Custom taggers, analyzers

## See Also

- [SETUP.md](SETUP.md) - Installation
- [USAGE.md](USAGE.md) - How to use
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - Common issues
- [IMPLEMENTATION_PLAN.md](../../IMPLEMENTATION_PLAN.md) - Full roadmap

