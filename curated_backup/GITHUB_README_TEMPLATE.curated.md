<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/pipes/GITHUB_README_TEMPLATE.md
PROCESSED: 2026-01-17T04:30:18.495039
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), memory/architecture (0.70), technical_architecture/integration (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo Memory for Open WebUI

> One-click memory integration for Open WebUI - store, search, and automatically inject relevant context into conversations.

[![Open WebUI Compatible](https://img.shields.io/badge/Open%20WebUI-Compatible-blue)](https://openwebui.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🚀 Quick Install

### Import from URL
```
1. Open Open WebUI
2. Settings → Functions → "+ New Function"
3. Click "Import from URL"
4. Paste: https://raw.githubusercontent.com/[YOUR_ORG]/[YOUR_REPO]/main/Pipes/echo_memory_function.py
5. Save and enable the toggle
```

That's it! Start using `/store`, `/search`, and `/recall` commands, or let automatic context injection do the work for you.

## ✨ Features

- **📝 Memory Commands**: Simple commands to store and retrieve information
- **🔍 Semantic Search**: Find relevant memories using natural language
- **🤖 Auto-Context**: Automatically inject relevant memories into conversations
- **⚙️ Configurable**: Adjust behavior through WebUI settings (no code changes)
- **🔒 Private**: Your memories stay in your self-hosted Echo Memory instance

## 💡 Usage Examples

### Store Information
```
/store my_profile I'm a Python developer who loves functional programming and pizza
```

### Search Your Memories
```
/search my_profile what do I like to eat?
```
Returns: Relevant memories with similarity scores

### Recall Recent Memories
```
/recall my_profile
```
Returns: Latest 10 memories from namespace

### Automatic Context
Just chat normally! When enabled, the function automatically:
1. Searches your memories based on the conversation
2. Injects relevant context before the LLM responds
3. Provides personalized, context-aware answers

## 🔧 Configuration

After installation, configure via Settings → Functions → Echo Memory → ⚙️:

| Setting | Default | Description |
|---------|---------|-------------|
| `ECHO_MEMORY_URL` | `http://localhost:9000` | Echo Memory API endpoint |
| `ENABLE_AUTO_MEMORY` | `true` | Automatically inject relevant memories |
| `SEARCH_LIMIT` | `5` | Maximum memories to inject per query |

## 📋 Prerequisites

### Echo Memory API
The function requires Echo Memory running on your system:

**Docker** (Recommended):
```bash
docker run -d \
  -p 9000:9000 \
  -v echo-memory-data:/app/data \
  --name echo-memory \
  ghcr.io/haiberdyn/echo-memory:latest
```

**From Source**:
```bash
cd Echo_Memory
pip install -r requirements.txt
uvicorn api_server:app --host 0.0.0.0 --port 9000
```

### Open WebUI
- Version 0.8.0 or later
- Settings → Functions enabled

## 🏗️ Architecture

```
┌─────────────────┐
│   Open WebUI    │
│   (Frontend)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌──────────────────┐
│ Echo Memory     │─────▶│  Echo Memory     │
│ Function        │      │  API Server      │
│ (This Repo)     │◀─────│  (Port 9000)     │
└─────────────────┘      └──────────────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │  Whoosh Index    │
                         │  + JSON Storage  │
                         └──────────────────┘
```

## 🛠️ Development

### Local Testing
```bash
cd Pipes
./deploy.sh
# Then manually import in Open WebUI for testing
```

### Contributing
1. Fork the repo
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📚 Documentation

- [Installation Guide](Pipes/COMMUNITY_SHARING.md) - Detailed setup instructions
- [Publishing Guide](Pipes/PUBLISHING_GUIDE.md) - How to share with the community
- [Echo Memory API](Echo_Memory/README.md) - Backend API documentation
- [Quick Reference](Pipes/QUICK_REFERENCE.md) - Command cheat sheet

## 🤝 Community

- [Open WebUI Discord](https://discord.gg/5rJgQTnV4s)
- [Open WebUI Docs](https://docs.openwebui.com/)
- [Report Issues](https://github.com/[YOUR_ORG]/[YOUR_REPO]/issues)

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

## 🙏 Acknowledgments

- Built for the [Open WebUI](https://github.com/open-webui/open-webui) community
- Inspired by the need for persistent, searchable context in LLM conversations
- Thanks to all contributors!

---

**Ready to remember everything?** [Install now](#-quick-install) and start building your knowledge base! 🧠✨

