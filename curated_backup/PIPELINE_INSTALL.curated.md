<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/PIPELINE_INSTALL.md
PROCESSED: 2026-01-17T04:30:17.436923
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/implementation (1.00), operations/deployment (0.70), security/governance (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo Memory Pipeline - Quick Install Guide

## Install via URL (Recommended)

The Echo Memory pipeline can now be installed directly from the admin service:

### Step 1: Access Open WebUI
Open http://localhost:3000 in your browser

### Step 2: Install Pipeline from URL
1. Click your profile icon (top right)
2. Go to **Settings**
3. Click **Pipelines** in the sidebar
4. Click the **"+"** button (Add Pipeline)
5. Select **"Install from URL"**
6. Enter the URL:
   ```
   http://echo-admin:5000/pipeline
   ```
   Or from outside Docker network:
   ```
   http://localhost:5000/pipeline
   ```

### Step 3: Configure Pipeline Valves

After installation, click on "Echo Memory" pipeline and configure:

| Valve | Value | Description |
|-------|-------|-------------|
| **ECHO_MEMORY_URL** | `http://echo-memory:9000` | Echo Memory API endpoint |
| **AGENT_API_KEY** | `ema_YWdlbnQtZGUyNTUxZTB8ZGYxM2VhNjQ1ZGRkNDExM3xaemhrK01PMXZiK0pDSU1WSE1nb2dRPT0=` | EchoOne agent API key (optional) |
| **ENABLE_AUTO_MEMORY** | `true` | Auto-inject relevant memories |
| **SEARCH_LIMIT** | `3` | Max memories to retrieve |
| **AUTO_STORE** | `false` | Auto-store all conversations |

> **Note**: The AGENT_API_KEY associates memories with the EchoOne agent. Leave empty for shared memory namespace.

### Step 4: Test the Pipeline

1. Select **qwen2.5-coder** from the model dropdown
2. Start a conversation:
   ```
   Remember that I'm testing the HaiberDyn memory system
   ```
3. Ask a follow-up:
   ```
   What am I testing?
   ```
4. Verify memory was stored by visiting:
   http://localhost:5000/memories

## Available Commands

Once installed, you can use these commands in chat:

- `/store <key> <value>` - Store a specific memory
  ```
  /store project_name HaiberDyn
  ```

- `/search <query>` - Search memories semantically
  ```
  /search testing memory
  ```

- `/recall <key>` - Retrieve a specific memory
  ```
  /recall project_name
  ```

## Features

### Version 1.2.0 Updates
- ✅ Agent API key support for isolated memories
- ✅ Auto-store conversation option
- ✅ Field descriptions and validation
- ✅ Improved error handling
- ✅ URL-based installation

### Memory Features
- **Auto-Memory Injection**: Relevant memories automatically added to context
- **Semantic Search**: Find memories by meaning, not just keywords
- **Agent Isolation**: Separate memory namespaces per agent
- **Manual Commands**: Explicit memory operations via chat commands

## Troubleshooting

### Pipeline not loading?
Check that Open WebUI can reach the admin service:
```bash
docker exec open-webui curl http://echo-admin:5000/pipeline
```

### Memories not showing?
1. Verify Echo Memory is running:
   ```bash
   docker ps | grep echo-memory
   ```
2. Check pipeline configuration has correct URL
3. Look for errors in logs:
   ```bash
   docker logs echo-memory --tail 50
   ```

### Agent memories not isolated?
Make sure the **AGENT_API_KEY** valve is set to your agent's API key.

## Architecture

```
User → Open WebUI → Echo Memory Pipeline → Echo Memory API
                                              ↓
                                         Whoosh Index
                                              ↓
                                         memory.json
```

The pipeline acts as a bridge between Open WebUI and Echo Memory, enriching conversations with relevant memories and storing new information automatically.

## Next Steps

After successful installation:
1. Test basic memory operations
2. Try multi-turn conversations to see auto-injection
3. Monitor memories in Admin UI
4. Adjust SEARCH_LIMIT based on model context window
5. Enable AUTO_STORE if you want all conversations saved

## Support

- Admin UI: http://localhost:5000
- Echo Memory API: http://localhost:9000
- Open WebUI: http://localhost:3000

View memories: http://localhost:5000/memories
View agents: http://localhost:5000/agents

