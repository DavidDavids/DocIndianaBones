<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/echo/README.md
PROCESSED: 2026-01-17T16:55:28.602563
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.70), security/governance (0.30)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# HaiberDyn

> Private monorepo for AI-first autonomous business infrastructure

**Development Model**: 1 Product Owner + AI Agent Developers  
**Strategy**: Build the infrastructure, not sell it

---

## 🏗️ System Architecture

### Core Components

**Echo_Memory** - Persistent memory system for agents
- JSON storage + Whoosh full-text search
- Natural language pattern matching
- REST API (OpenAPI 3.1.0)
- Admin + agent authentication
- Grounding memories (immutable agent rules)

**Features**:
- JSON-backed key-value persistent storage
- Full-text semantic search (Whoosh indexing)
- Natural language pattern matching (127+ patterns)
- File upload with hybrid storage
- REST API with OpenAPI 3.1.0 docs
- Docker & Kubernetes deployment ready
- Admin & agent authentication

**Echo_Admin** - Operations Center (Gunicorn + Flask)
- Agent dashboard with Ollama model selector
- Memory browser with agent/type/namespace filtering
- Backup/restore management
- Stack operations and monitoring
- User management and authentication

**Echo_Agent** - CLI agent implementation
- Ollama integration
- Memory-augmented conversations

**Autonomous** - Phase 8 autonomous loop system (742 lines)
- Controlled autonomous execution
- Decision functions with safety controls

**MCA** - Multi-Component Architecture
**Pipelines** - Pipeline orchestration  
**Pipes** - OpenWebUI integrations

---

## 🚀 Quick Start

```bash
# Production (ports 9000, 5000)
docker compose -f docker-compose.prod.yml up -d

# Development (ports 9001, 5001 - runs alongside prod)
docker compose -f docker-compose.prod.yml -f docker-compose.dev.yml up -d

# Access
curl http://localhost:9000/api/v1/health  # Memory API
open http://localhost:5000                # Admin UI
```

See [docs/DOCKER_DEPLOYMENT_STRATEGY.md](docs/DOCKER_DEPLOYMENT_STRATEGY.md) for details.

---

## 📚 Documentation

### User Guides
- [Main README](Echo_Memory/README.md)
- [Docker Deployment Strategy](docs/DOCKER_DEPLOYMENT_STRATEGY.md)
- [Docker Guide](docs/DOCKER_GUIDE.md)
- [Echo Quick Start](docs/ECHO_QUICK_START.md)
- [API Documentation](http://localhost:9000/docs)
- [Kubernetes Deployment](Echo_Memory/K8S_DEPLOYMENT.md)

### Internal Documentation
See [local_instructions/](local_instructions/) for:
- Feature status and execution plans
- UI improvements and implementation notes
- User management specifications
- Operations dashboard specs
- Publication readiness audits

---

### 🖥️ Echo_Admin (Operations Center)
> Production-ready web interface with gunicorn

**Status**: ✅ Full Implementation

**Features**:
- Session-based authentication with user management
- Dashboard with real-time statistics
- Agent management with Ollama model selector
- Memory browser with agent/type/namespace filtering
- Backup & restore management
- Stack operations and monitoring
- User profile and preferences (including theme toggle)
- Dark mode by default

---

### 🤖 Echo_Agent
> Sample agent implementation using Echo_Memory

**Status**: ✅ Functional

**Features**:
- CLI-based agent with memory persistence
- Ollama LLM integration
- Natural language memory commands

---

### 🚰 Pipes
> Open WebUI pipeline connectors for Echo_Memory

**Status**: ✅ Functional

**Features**:
- Self-serve connector endpoint
- Memory store/search/recall commands
- Auto-context injection

---

## 📚 Documentation Structure

```
echo_docs/
├── development/           # Development guides, copilot instructions
├── releases/              # Release notes archive
├── AGENT_AUTHENTICATION.md
├── FUTURE_ENHANCEMENTS.md
├── INTELLIGENT_MEMORY.md
├── NATURAL_LANGUAGE_GUIDE.md
├── Phase1_Refactor_Audit.md
└── spec_phase*.md         # Architecture specifications
```

---

## 🚀 Quick Start

### Start All Services

```bash
docker compose up -d
```

**Services**:
- Echo Memory API: http://localhost:9000
- Echo Admin: http://localhost:5000
- API Docs: http://localhost:9000/docs

### Test Memory Storage

```bash
# Store a memory
curl -X POST http://localhost:9000/api/v1/store \
  -H "Content-Type: application/json" \
  -d '{"key": "test", "value": "Hello, Echo Memory!"}'

# Search memories
curl -X POST http://localhost:9000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{"query": "hello"}'
```

---

## 🛠️ Development

### Prerequisites
- Python 3.12+
- Docker 24.0+
- Docker Compose

### Local Development (Echo_Memory)

```bash
cd Echo_Memory
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest tests/ -v
python api_server.py
```

---

## 📄 Documentation

- **[PUBLICATION_READINESS_AUDIT.md](PUBLICATION_READINESS_AUDIT.md)** - Comprehensive project audit for v1.0 release
- **[CHANGELOG.md](CHANGELOG.md)** - Version history and changes
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Contribution guidelines
- **[LICENSE](LICENSE)** - MIT License

---

## 🔬 Research Projects (Archived/Separate)

The following projects are in various stages of development and may be moved to separate repositories:

- **Get-AGX**: AI research and agent orchestration concepts
- **Project-Nexus**: MCP-based orchestration system
- **MCA**: Multi-component architecture framework
- **Pipelines**: Pipeline framework for data processing
- **Autonomous**: Autonomous agent implementations

---

## 📊 Project Status

| Project | Status | Version | Tests | Documentation |
|---------|--------|---------|-------|---------------|
| Echo_Memory | ✅ Production | v1.0.0 | 67+ passing | Excellent |
| Echo_Admin | 🟡 Partial | - | - | Basic |
| Echo_Agent | ✅ Functional | - | - | Basic |
| Pipes | ✅ Functional | - | - | Basic |

---

## 🎯 Primary Focus: Echo_Memory v1.0

Echo_Memory is the flagship project, ready for professional open-source publication. See [PUBLICATION_READINESS_AUDIT.md](PUBLICATION_READINESS_AUDIT.md) for comprehensive assessment.

**Publication Goals**:
- Establish credibility as AI Researcher & Software Architect
- Provide industrial-grade memory engine for agent systems
- Demonstrate world-class code quality and documentation
- Enable community-driven development

---

## 📞 Contact

**HaiberDyn Research Lab**  
**Lead Researcher**: [Your Name]  
**Email**: [your.email@domain.com]  
**GitHub**: [yourusername]

---

## 📜 License

All projects licensed under **MIT License** unless otherwise specified.

Copyright (c) 2025 HaiberDyn Research Lab

