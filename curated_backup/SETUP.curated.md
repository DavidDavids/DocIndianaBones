<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/vscode-magic/docs/SETUP.md
PROCESSED: 2026-01-17T04:30:17.975230
NOTE: Original source file may no longer exist at this location.
-->

# Installation & Setup

> **TAGS**: logic_flows/implementation (1.00), memory/operations (0.70), security/implementation (0.30)

> **TYPE**: detail

# Installation & Setup

## Prerequisites

- Python 3.12+
- pip
- Docker & Docker Compose (for Substrate services)
- VS Code with Copilot or Claude Code extension

## Installation Steps

### 1. Clone/Navigate to vscode-magic

```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/vscode-magic
```

### 2. Create Virtual Environment

```bash
python3.12 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

```bash
cp .env.example .env
# Edit .env if needed (defaults should work for local dev)
```

### 5. Start Substrate Services

```bash
bash scripts/start_services.sh
```

Verify both services are running:
```bash
curl http://localhost:7701/health  # Substrate/Agent
curl http://localhost:7700/health  # Substrate/Memory
```

### 6. Index Repository (One-time)

```bash
source venv/bin/activate
python scripts/index_repo.py
```

This scans HaiberDyn and builds the semantic knowledge graph.

### 7. Register MCP in VS Code

Create or edit `~/.claude/settings.local.json`:

```json
{
  "mcpServers": {
    "project-magic": {
      "command": "python",
      "args": ["/path/to/vscode-magic/mcp_server.py"]
    }
  }
}
```

Replace `/path/to/vscode-magic` with actual path.

### 8. Restart VS Code

Restart VS Code or run Command Palette → "Developer: Reload Window"

## Verification

In VS Code Copilot, you should see PROJECT MAGIC tools available. Try:

```
"What do you know about MCP?"
```

It should return results from the knowledge graph.

## Troubleshooting Setup Issues

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common problems.

