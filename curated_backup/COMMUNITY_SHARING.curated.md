<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/pipes/COMMUNITY_SHARING.md
PROCESSED: 2026-01-17T04:30:18.494455
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: logic_flows/architecture (1.00), operations/implementation (0.40), natural_assistant/philosophy (0.20)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo Memory Function for Open WebUI

A community-sharable Open WebUI Function that integrates Echo Memory for persistent context and memory management.

## 🚀 Quick Install

### Option 1: Direct from Echo Memory (Easiest!)

If you have Echo Memory running:

1. Open WebUI → Settings → Functions
2. Click **"+ New Function"**
3. Click **"Import from URL"**
4. Paste your Echo Memory connector URL:
   ```
   http://localhost:9000/api/v1/integrations/openwebui/connector
   ```
   (Replace `localhost:9000` with your Echo Memory host/port)
5. Click **Save**
6. Enable the function toggle

✨ **Auto-configured!** The connector automatically uses your Echo Memory instance's URL.

### Option 2: Install from GitHub

1. Open WebUI → Settings → Functions
2. Click **"+ New Function"**
3. Click **"Import from URL"**
4. Paste this URL:
   ```
   https://raw.githubusercontent.com/[your-org]/[your-repo]/main/Pipes/echo_memory_function.py
   ```
5. Click **Save**
6. Enable the function toggle
7. Configure ECHO_MEMORY_URL valve if needed

### Option 3: Manual Installation

1. Copy the contents of `echo_memory_function.py`
2. Open WebUI → Settings → Functions
3. Click **"+ New Function"**
4. Paste the code
5. Click **Save**
6. Enable the function toggle
7. Configure ECHO_MEMORY_URL valve to point to your instance

## 📋 Prerequisites

- Echo Memory API running (default: `http://localhost:9000`)
- Open WebUI v0.8.0 or later

## ⚙️ Configuration

After installation, configure the function via Settings → Functions → Echo Memory → Valves:

- **ECHO_MEMORY_URL**: Echo Memory API endpoint (default: `http://localhost:9000`)
- **ENABLE_AUTO_MEMORY**: Auto-inject relevant memories into chat context (default: `true`)
- **SEARCH_LIMIT**: Max memories to inject (default: `5`)

## 💡 Usage

### Memory Commands

Store a memory:
```
/store my_profile I love pizza and prefer Python over JavaScript
```

Search memories:
```
/search my_profile what do I like to eat?
```

Recall recent memories:
```
/recall my_profile
```

### Automatic Context Injection

When `ENABLE_AUTO_MEMORY` is enabled, the function automatically:
1. Searches for relevant memories based on your message
2. Injects top matches into the conversation context
3. Provides the LLM with your stored knowledge

## 🔧 Running Echo Memory

### Docker

```bash
docker run -d \
  -p 9000:9000 \
  -v echo-memory-data:/app/data \
  --name echo-memory \
  ghcr.io/haiberdyn/echo-memory:latest
```

### Local Development

```bash
cd Echo_Memory
pip install -r requirements.txt
uvicorn api_server:app --host 0.0.0.0 --port 9000
```

## 🤝 Contributing

Found a bug or want to add features? PRs welcome!

## 📄 License

MIT License - see LICENSE file for details

## 🔗 Links

- [Echo Memory Documentation](https://github.com/[your-org]/[your-repo]/tree/main/Echo_Memory)
- [Open WebUI Functions Guide](https://docs.openwebui.com/)
- [Report Issues](https://github.com/[your-org]/[your-repo]/issues)

