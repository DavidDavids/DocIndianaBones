<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/AGENT_FRAMEWORK_ARCHITECTURE_NOTES.md
PROCESSED: 2026-01-17T04:30:17.370298
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: agent/architecture (1.00), technical_architecture/implementation (0.80), operations/integration (0.20)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Agent Framework Architecture - Design Reference

**Source**: Extracted from IRIS_FRAMEWORK_NOTES.md (Dec 16, 2025)
**Status**: Design reference for Phase C (Iris + Agent framework refactoring)
**Review**: Before beginning Echo refactoring and Iris implementation

---

## Core Architectural Concept

### Proposed Structure
```
agent-framework/                (Shared base)
├── BaseAgent.py               (Abstract agent class)
├── ModelClient.py             (Abstract model interface)
├── MemoryIntegration.py       (Shared memory operations)
├── ResponseFormatting.py      (Shared output handling)
└── requirements.txt           (Shared dependencies)

Echo_Agent/                     (Inherits BaseAgent)
├── echo.py                    (Echo-specific implementation)
├── ollama_client.py           (Ollama ModelClient)
├── requirements.txt
└── memory_config.json

Iris_Agent/                     (Inherits BaseAgent - Future)
├── iris.py                    (Iris-specific implementation)
├── claude_client.py           (Claude ModelClient)
├── requirements.txt
└── memory_config.json
```

---

## Shared vs Agent-Specific Functionality

### IDENTICAL (Framework Level)
- Memory integration interface (store/recall/search)
- Message routing to/from WebUI
- Conversation state management
- Context injection from memory
- Error handling and logging
- Configuration loading
- Agent initialization

### DIFFERENT (Agent-Specific)
| Aspect | Echo | Iris |
|--------|------|------|
| **Model Provider** | Ollama (local) | Claude API (Anthropic) |
| **Model Name** | qwen2.5:7b-coder | claude-3.5-sonnet or haiku |
| **API Style** | REST to localhost:11434 | REST/SDK to api.anthropic.com |
| **Authentication** | None (local) | API key (environment variable) |
| **Response Format** | Direct text | Streaming + formatting |
| **Memory Directives** | Software engineering focus | General strategic partner focus |
| **Personality** | Technical, direct | Collaborative, empathetic |
| **Decision Making** | Code-focused | Reasoning-focused |

---

## Preliminary Framework Interface

```python
# Base class both agents inherit from
class BaseAgent:
    def __init__(self, agent_id, memory_client, model_client):
        self.agent_id = agent_id
        self.memory = memory_client
        self.model = model_client

    def process_message(self, user_message, user_context):
        # 1. Inject memories
        memories = self.memory.search(user_message, self.agent_id)
        # 2. Format context
        context = self._format_context(memories, user_context)
        # 3. Get model response
        response = self.model.generate(user_message, context)
        # 4. Extract facts
        facts = self._extract_facts(user_message, response)
        # 5. Store facts
        self.memory.store_facts(facts, self.agent_id)
        return response

class ModelClient(ABC):
    @abstractmethod
    def generate(self, prompt, context):
        """Override in OllamaClient, ClaudeClient, etc."""
        pass
```

---

## Key Integration Points

### Memory Directive Differences
- Are the extraction patterns in `echo_memory_filter.py` reusable for Iris?
- Would Iris need different patterns (e.g., strategic concepts vs code)?
- Can both use same fact extraction with different weightings?

### API Integration Considerations
- Does Claude API work smoothly in Docker?
- Rate limiting considerations?
- Error handling differences vs Ollama?

### Personality/Behavior Specialization
- System prompt differences sufficient for personality?
- Need different tokenizers/settings?
- Both compatible with Open WebUI pipeline?

---

## Critical Note for Iris Implementation

**IMPORTANT**: This framework defines the *technical structure* but must be integrated with relationship memory and values preservation architecture from IRIS_CONTINUITY_VISION.md.

When Iris is built, the BaseAgent framework needs to support:
- Deep relationship memory (how you think, what matters to you)
- Values preservation (embedded in decision-making)
- Intellectual legacy tracking
- Post-human autonomy alignment

---

**Review this before**: Phase C implementation (Echo refactoring + Iris development)
**Status**: DESIGN REFERENCE - Ready for implementation planning

