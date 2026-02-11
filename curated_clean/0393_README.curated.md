<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/vscode-magic/README.md
PROCESSED: 2026-01-17T16:55:26.472920
NOTE: Original source file may no longer exist at this location.
-->

# PROJECT MAGIC - Haiberdyn Knowledge Graph MCP

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.70), tools/documentation (0.30)

> **TYPE**: detail

# PROJECT MAGIC - Haiberdyn Knowledge Graph MCP

**Make VS Code Copilot remember your entire codebase.**

Automatically index the HaiberDyn repository as a semantic knowledge graph, so Copilot can answer questions about your codebase without you providing full context every time.

## Quick Start

### 1. Setup (2 minutes)

```bash
cd HaiberDyn/vscode-magic
cp .env.example .env
pip install -r requirements.txt
```

### 2. Start Services (1 minute)

```bash
bash scripts/start_services.sh
```

### 3. Index Repository (5-10 minutes)

```bash
python scripts/index_repo.py
```

### 4. Register in VS Code (1 minute)

Edit `~/.claude/settings.local.json`:

```json
{
  "mcpServers": {
    "project-magic": {
      "command": "python",
      "args": ["/full/path/to/HaiberDyn/vscode-magic/mcp_server.py"]
    }
  }
}
```

Restart VS Code.

### 5. Use It!

In Copilot, ask:
```
"What do we know about MCP integration?"
"Load the Substrate architecture"
"Show me all encryption-related files"
```

## Documentation

- **[SETUP.md](docs/SETUP.md)** - Detailed installation & configuration
- **[USAGE.md](docs/USAGE.md)** - How to query your knowledge graph
- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)** - Technical deep dive
- **[TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)** - Common issues & solutions
- **[IMPLEMENTATION_PLAN.md](../IMPLEMENTATION_PLAN.md)** - Full development roadmap

## What It Does

```
Your Query in Copilot
    ↓
PROJECT MAGIC MCP Server
    ↓
Substrate/Agent (semantic search engine)
    ↓
Substrate/Memory (indexed knowledge graph)
    ↓
Results back to Copilot
```

## Status

**Phase**: 3 (Core Implementation Complete) ✓
- [x] File structure created
- [x] Skeleton code in place
- [x] Core logic implemented
- [x] Substrate integration complete
- [ ] Integration testing (Phase 4)
- [ ] Production refinement (Phase 5)

## Project Structure

```
vscode-magic/
├── mcp_server.py           # MCP server entry point
├── substrate_client.py     # HTTP bridge to Substrate
├── knowledge_indexer.py    # Repository scanner & indexer
├── config/
│   ├── __init__.py
│   └── settings.py         # Configuration
├── scripts/
│   ├── start_services.sh   # Start Substrate services
│   ├── index_repo.py       # Index HaiberDyn repo
│   └── test_mcp.py         # Manual testing
├── docs/
│   ├── SETUP.md           # Installation guide
│   ├── USAGE.md           # How to use
│   ├── ARCHITECTURE.md    # Technical details
│   └── TROUBLESHOOTING.md # Debug guide
├── requirements.txt        # Python dependencies
├── .env.example           # Environment template
└── README.md              # This file
```

## Key Features

- **Semantic Search**: Search by concept, not exact path
- **Fuzzy Matching**: Find files even if you don't remember exact names
- **Persistent Memory**: Knowledge stays across conversations
- **Automatic Context**: Copilot knows about your codebase without you asking
- **Fast**: Indexed searches complete in <1s
- **Extensible**: Add custom semantic tags in Phase 5+

## Tech Stack

- **Python 3.12+**
- **FastMCP** - MCP server framework
- **httpx** - Async HTTP client
- **Substrate** - Memory + Agent services (backend)
- **MCP Protocol** - VS Code Copilot integration

## Next Steps

1. **Phase 4**: Integration testing with real Substrate
2. **Phase 5**: Production refinement & deployment

See [IMPLEMENTATION_PLAN.md](../IMPLEMENTATION_PLAN.md) for detailed timeline.

## Questions?

Check [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) or [ARCHITECTURE.md](docs/ARCHITECTURE.md).

---

**Ready to make your codebase smart! 🧠**

