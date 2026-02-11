<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/special_research/02_agentic_ai_stack_mapping.md
PROCESSED: 2026-01-17T16:55:27.698186
NOTE: Original source file may no longer exist at this location.
-->

# Agentic AI Developer Stack Mapping to HaiberDyn Substrate

> **TAGS**: technical_architecture/implementation (1.00), ai_compatibility/architecture (0.70), innovation_engine/philosophy (0.20)

> **TYPE**: detail

# Agentic AI Developer Stack Mapping to HaiberDyn Substrate

**Date:** December 27, 2025
**Status:** Reference Document for Substrate Architecture Planning
**Purpose:** Map 12-layer Agentic AI ecosystem to current Docker containers and identify gaps

---

## Overview: The 12-Layer Stack

The Agentic AI Developer Stack (per Brij Kishore Pandey infographic) consists of:

1. **Foundation Models** - LLM reasoning core
2. **Agent Frameworks** - Orchestration & control flow
3. **Planning & Reasoning** - ReAct, ToT, OODA, etc.
4. **Tools & Actions** - APIs, browsers, SQL, code execution
5. **Memory Systems** - Short-term, episodic, long-term persistence
6. **Vector Databases & Knowledge Stores** - Semantic search, knowledge grounding
7. **Data Ingestion & Perception** - Web scraping, document parsing, event streams
8. **Multi-Agent Coordination** - Hierarchical, swarm, A2A protocols
9. **Embeddings & Representation** - Semantic understanding, dimensionality reduction
10. **Execution & Runtime** - Orchestration, containerization, scaling
11. **Evaluation, Safety & Observability** - Quality metrics, trust, audit trails
12. **Guardrails & Governance** - Safety policies, cost controls, compliance

---

## Current State: Docker Containers Running

Based on docker ps output, you have:

| Container | Layer(s) | Status | Role |
|---|---|---|---|
| **ollama-orchestrator** | Layer 1 (Foundation Models) | ✅ Running | Qwen 2.5:7b - LLM inference for classification |
| **ollama-embeddings** | Layer 9 (Embeddings) | ✅ Running | nomic-embed-text - semantic embeddings |
| **substrate-memory** | Layer 5 (Memory Systems) | ✅ Running | 3-tier memory (Working → Persistent → Archive) |
| **agent-task-router** | Layer 2 & 8 (Frameworks & Coordination) | ⚠️ Failing | Task routing, agent assignment |
| **polaris-mcp** | Layer 4 (Tools & Actions) | ✅ Running | MCP server, Claude Desktop integration |
| **vaultwarden** | Layer 12 (Governance) | ✅ Running | Secrets management, credentials |
| **searxng** | Layer 7 (Data Ingestion) | ✅ Running | Web search, information retrieval |
| **traefik** | Layer 10 (Execution & Runtime) | ✅ Running | API gateway, service discovery |

---

## Layer-by-Layer Mapping

### Layer 1: Foundation Models
**What you have:**
- ✅ Ollama + Qwen 2.5:7b (local inference)
- ✅ nomic-embed-text for embeddings
- ✅ Fine-tuning capable (QLoRA on Jetson)

**What you need:**
- ⏳ Domain-adapted models (EVE medical knowledge)
- ⏳ Constitutional self-training setup (Weeks 3-4, requires partner)
- 📋 See [01_foundation_models_research.md](01_foundation_models_research.md) for partnership options

**Build vs. Buy:** Integrate Ai2 / Anthropic research partnership

---

### Layer 2: Agent Frameworks
**What you have:**
- ✅ 8 agent types (RESEARCHER, CODER, PLANNER, IRIS, ECHO, TASK, PSYCHOLOGIST, CONSENSUS)
- ✅ ToolShed (50+ tools with capability-based permissions)
- ✅ **Sophisticated Task System** (designed by Haiku in "superintelligent mode" for autonomous agents)
  - Task lifecycle: creation → ready → pinned/blocked → in_progress → complete/failed/skipped
  - Rich contracts: Success criteria, constraints, metadata for agent learning
  - Dependency tracking: DFS-based cycle detection prevents deadlocks
  - Queue management: Personal (high-priority) + team shared (work-stealing) queues
  - Agent routing: TaskType → AgentRole mapping with dynamic assignment
  - Progress continuity: Pause/resume with full context preservation
- ✅ **EnhancedAgentOrchestrator** (working code: `enhanced_orchestrator.py`)
  - Coordinates multiple agent executors (coder-1, writer-1, etc.)
  - Routes tasks by type (code → DeepSeek, docs → Qwen)
  - Parallel execution (configurable concurrency)
  - Per-executor metrics (success rate, active tasks, tokens used)
  - Execution history tracking
- ✅ **MessagePack + Redis Network Protocol** (designed, needs implementation)
  - Fast binary transport (msgpack over Redis event bus)
  - YAML converters for human-readable audit logs
  - JSON converters for telemetry events
  - Trace IDs for distributed tracing
- ✅ **Admin UI & Operations Console** (designed, needs Phase 4.5+ implementation)
  - Centralized control plane: Manages Substrate health, product development triggers, module deployments
  - Real-time monitoring: Agent status, task queues, execution metrics, resource utilization
  - Transaction logging: Rollback mechanisms for data integrity (addresses multi-cloud streaming paradox)
  - Product management: NaturalAssistant, Auxilium, Persona Agents lifecycle control
  - Observability integration: Admin UI is WHERE you see orchestrator metrics, telemetry events, traces
  - Design principle: "Operations center" not dashboard (2095 vision: AI-aware context nav, natural language commands)
  - Current status: Flask-based UI exists (login, memory operations, agent management) but NOT connected to orchestrator telemetry yet
- ⚠️ agent-task-router (dead code - will rebuild after Loom completes)

**What you need (Enhancement, Not Foundational):**
- ⏳ Better observability/tracing (debug complex workflows) ← Telemetry protocol designed, needs aggregation service
- ⏳ Error recovery patterns (retry, compensation) ← Study LangGraph patterns
- ⏳ Distributed coordination (v2: multi-machine agent communication) ← MessagePack protocol ready
- ⏳ Integration patterns (how Loom knowledge feeds task assignments)

**Design Paradigms (Substrate-Specific):**
1. Push-based context injection (NOT query-based RAG)
2. Reentrant execution (pause/resume with checkpoints) ← Already have in task system
3. Flawless memory (preserve all history)
4. Governance as structure (permissions built-in)
5. Stability over speed

**Build vs. Buy Decision:**
- **KEEP CUSTOM:** Your task system + orchestrator already more sophisticated than ecosystem options
- **STUDY:** Error recovery patterns (LangGraph, CrewAI) → enhance existing system
- **IMPLEMENT:** Telemetry aggregation service (Redis consumer for msgpack events)
- **PLAN:** Distributed patterns (v2) → multi-machine coordination (protocol ready)

**Critical Clarification:** Router is dead code. v1 rebuild enhances existing orchestrator + task system (not greenfield development).

---

### Layer 3: Planning & Reasoning
**What you have:**
- ✅ Basic LLM prompting for classification
- ✅ Qwen 2.5 deterministic reasoning (temperature 0.1)

**What you need:**
- ❌ ReAct pattern (Reasoning + Acting with tool execution)
- ❌ Tree of Thought (explore multiple paths simultaneously)
- ❌ RP-ReAct (Reason-Plan-ReAct for complex tasks)
- ❌ OODA loops (Observe-Orient-Decide-Act)

**Build vs. Buy:** Implement ReAct as agent behavior pattern (NOT external tool)

---

### Layer 4: Tools & Actions
**What you have:**
- ✅ Polaris MCP (Claude Desktop integration)
- ✅ 50+ tools in ToolShed (APIs, code execution, file ops, web access)
- ✅ Capability-based permission system
- ✅ Searxng web search integration

**What you need:**
- ⏳ Browser automation (Playwright, Selenium)
- ⏳ SQL database tools (direct query, schema inspection)
- ⏳ Cloud SDK integrations (AWS, GCP)
- ⏳ Code interpreter sandboxing

**Build vs. Buy:** Integrate where possible (browser tools), build permission wrapper layer

---

### Layer 5: Memory Systems
**What you have:**
- ✅ 3-tier memory system:
  - Working memory (fast, seconds-hours)
  - Persistent memory (durable, days-months)
  - Archive memory (long-term, months-years)
- ✅ FastAPI memory service running
- ✅ Event-sourced audit trail

**What you need:**
- ⏳ Automatic tiering (promote/demote based on usage)
- ⏳ Priority scoring (important memories stay accessible)
- ⏳ Memory decay/refreshing (old memories become less prominent)
- ⏳ Cross-session memory learning (Mem0-style)
- ⏳ S3 archive backend

**Build vs. Buy:**
- **INTEGRATE:** Mem0 concepts (priority, decay, cross-session)
- **KEEP CUSTOM:** Your 3-tier architecture is more sophisticated
- **Do NOT:** Rip out and replace with Mem0; adapt their patterns

---

### Layer 6: Vector Databases & Knowledge Stores
**Critical Gap:**
- ❌ No vector database
- ❌ Embeddings computed but NOT indexed
- ❌ Can't do semantic search across substrate knowledge
- ❌ No retrieval interface for agents

**Current Situation:**
- SubstrateLoom generates embeddings (nomic-embed-text) but writes them to Markdown shards
- Knowledge is organized but not searchable
- Agents can't query "what does Memory subsystem say about state management?"

**What you need:**
- ✅ Qdrant instance (open-source, self-hosted, performance)
- ✅ Vector upsert when SubstrateLoom writes shards
- ✅ Semantic search API for agents
- ✅ Metadata filtering (by subsystem, category, source)

**Build vs. Buy:** INTEGRATE Qdrant (critical blocker)

---

### Layer 7: Data Ingestion & Perception
**What you have:**
- ✅ SubstrateLoom (Scissors V4 semantic segmentation)
  - 4KB stream chunks with 512B overlap
  - DBSCAN clustering for semantic boundaries
  - LLM classification into 12 subsystems × 13 categories
  - Markdown shard storage with full provenance
- ✅ Searxng web scraping capability
- ✅ 900 files processed, 35,289 segments ingested

**What you need:**
- ⏳ Continuous ingestion pipeline (watch directories for changes)
- ⏳ Multi-format parsing (PDFs, Office docs, images)
- ⏳ Event-driven processing (webhooks, message queues)
- ⏳ Incremental updates (delta processing, not full re-runs)

**Build vs. Buy:**
- **KEEP CUSTOM:** SubstrateLoom is your competitive advantage
- **INTEGRATE:** Docling/MegaParse for document parsing
- **Add:** Kafka/Redis for event-driven triggering

---

### Layer 8: Multi-Agent Coordination
**What you have:**
- ✅ 8 agent types with role specialization
- ✅ Task routing system (assigns work to appropriate agent)
- ✅ Basic sequential execution

**What you need:**
- ❌ Hierarchical orchestration (Router → Subsystem Specialists → Task Agents)
- ❌ Swarm patterns (peer-to-peer agent collaboration)
- ❌ A2A protocol (agent-to-agent communication)
- ❌ Workflow branching & loops
- ❌ Consensus-building for ambiguous decisions

**Design Vision:**
```
ROUTING AGENT (determines which path)
├─ MEMORY SPECIALIST (handles memory subsystem questions)
├─ SECURITY SPECIALIST (handles security subsystem)
├─ OPERATIONS SPECIALIST (handles ops subsystem)
└─ [9 more specialists, one per subsystem]
    └─ CATEGORY AGENTS (classify within subsystem)
        └─ TASK AGENTS (execute actual work)
```

**Build vs. Buy:** Adapt CrewAI hierarchical pattern, implement A2A protocol

---

### Layer 9: Embeddings & Representation
**What you have:**
- ✅ nomic-embed-text (running in ollama-embeddings)
- ✅ Semantic segmentation using embeddings (DBSCAN clustering)

**What you need:**
- ⏳ Dimensionality reduction visualization (t-SNE, UMAP)
- ⏳ Embedding quality metrics
- ⏳ Multi-modal embeddings (for future image/video content)

**Build vs. Buy:** Current setup is solid; optimize if needed

---

### Layer 10: Execution & Runtime
**What you have:**
- ✅ Docker Compose orchestration
- ✅ Traefik API gateway
- ✅ Local development (laptop WSL)
- ✅ Jetson migration path (hardware arriving)

**What you need:**
- ⏳ Kubernetes for cloud scaling (future)
- ⏳ Ray for distributed compute (future)
- ⏳ Temporal for long-running workflows (future)
- ⏳ Health checks & auto-restart (currently manual)
- ⏳ Resource limits & monitoring

**8-Week Priority:**
- Week 1-2: Get Jetson operational with Docker Compose
- Week 3-4: Add health checks + auto-restart
- Week 5-6: Stable local-to-Jetson deployment
- Week 7-8: Cloud deployment story (minimal)

**Build vs. Buy:**
- **USE:** Docker Compose for Agents (simplifies deployment)
- **MONITOR:** Prometheus/Grafana for observability
- **FUTURE:** Migrate to K8s when scaling to cloud

---

### Layer 11: Evaluation, Safety & Observability
**What you have:**
- ✅ Event-sourced audit trail
- ✅ Manual error review (SUBSTRATE_CLASSIFICATION_ERRORS.jsonl)
- ✅ Retention tracking (108-114% accuracy)
- ✅ **Telemetry Protocol** (JSON event structure designed)
  - Event types: TASK_BLOCKER, TASK_START, TASK_END, etc.
  - Structured logging with `logger.msg` (JSON-serializable)
  - Execution metrics: success/failure counts, duration, tokens used
  - Per-executor statistics tracking
- ✅ **Observation Points** (multi-format converters designed)
  - MessagePack → YAML (audit logs)
  - MessagePack → JSON (telemetry events)
  - Trace ID tagging for distributed tracing

**What you need (Implementation, Not Design):**
- ⏳ Central telemetry aggregation service (Redis consumer)
- ⏳ Storage backend for YAML/JSON logs
- ⏳ Query API for debugging workflows
- ⏳ Dashboard visualization (Prometheus/Grafana)
- ❌ RAGAS evaluation (RAG quality metrics)
- ❌ TruLens feedback functions (transparency)
- ❌ PromptFoo testing (prompt A/B testing)
- ❌ Systematic quality measurement
- ❌ Regression detection

**Critical Gap:** Observability infrastructure designed but not implemented:
- Telemetry events generated but not aggregated centrally
- No dashboard for visualizing execution patterns
- No alerting on failure rate thresholds
- Evaluation frameworks (RAGAS/TruLens) not integrated

**Build vs. Buy:**
- **IMPLEMENT:** Telemetry aggregation service (protocol ready)
- **INTEGRATE:** RAGAS + TruLens (quality assurance)
- **INTEGRATE:** Prometheus/Grafana (metrics visualization)

---

### Layer 12: Guardrails & Governance
**What you have:**
- ✅ Vaultwarden (secrets management)
- ✅ ToolShed capability-based permissions
- ✅ Event audit trail
- ✅ Design spec for policy system

**What you need:**
- ❌ Policy enforcement engine
- ❌ Cost controls (token/resource budgets)
- ❌ Rate limiting & backpressure
- ❌ Compliance audit logging
- ❌ Data retention policies

**Build vs. Buy:**
- **INTEGRATE:** NeMo Guardrails (NVIDIA) for safety
- **BUILD:** Custom governance (your 5 paradigms require it)
- **DESIGN:** Output validation, fact-checking, safety scoring

---

## Comparative Stack Analysis: Beyond the Infographic

**Research Finding:** The 12-layer infographic is useful but incomplete. We analyzed three major stack models to understand where Substrate stands:

### Multi-Model Comparison (12-Layer vs. 7-Layer vs. 5-Layer)

**Three Industry Models:**
1. **12-Layer Model** (Infographic) - Technical focus, exhaustive component enumeration
2. **7-Layer Model** (AI Multiple 2025) - Value-accrual focused, consolidates related capabilities
3. **5-Layer Model** (Uber 2025) - Production readiness & enterprise focus, governance-first

**Substrate's Position:**
- ✅ Covers components across ALL three models with unique implementations
- ✅ NOT missing fundamental capabilities (just implementation details)
- ⚠️ Critical gaps are NOT architectural (they're implementation tasks)
- ⚠️ Some gaps are strategic (human governance timeline) not technical



<!-- BLOCK_SEPARATOR -->

# Where Substrate Stands Against All Models

> **TAGS**: innovation_engine/architecture (1.00), ai_deception/philosophy (0.20), security/governance (0.80)

> **TYPE**: ambiguous

### Where Substrate Stands Against All Models

| Capability | 12-Layer | 7-Layer | 5-Layer | Substrate Status |
|-----------|----------|---------|---------|------------------|
| Foundation Models | Layer 1 | L1 | Implicit | ✅ Ready (Qwen + partnership path) |
| Orchestration | L2/L8/L10 | L4 | L1 | ✅ Custom (more sophisticated than alternatives) |
| Human Governance | L12 | L7 | L2 (Primary) | ⚠️ Designed, needs human approval workflow |
| Multi-Agent Coordination | L8 | Implicit | L1 | ✅ Custom queue-based (scales better than polling) |
| Tools & Actions | L4 | L5 | Implicit | ✅ ToolShed (50+ tools, permissions-aware) |
| Memory Systems | L5 | L2 | Implicit | ✅ 3-tier (more sophisticated than standard) |
| Data & Evaluation | L7/L11 | L7 | L3 | ⏳ SubstrateLoom exists; evaluation frameworks incomplete |
| Observability | L11 | L7 | L4 | ⏳ Protocol designed, aggregation service not implemented |
| Protocols/Standards | Not explicit | L3 | Implicit | ⏳ MessagePack designed; MCP adoption pending |

### Unique Substrate Implementations (Competitive Advantage)

1. **Queue-Based Async Coordination** - Workers pull tasks (not orchestrator polling) = scales to distributed compute
2. **Master Control Program Orchestrator** - Intelligent decomposition + learning loop + clarity demands
3. **Iris Singleton Partnership Model** - Strategic partner with perpetual stewardship (unique to this architecture)
4. **Governance Correction Pattern** - Variance detection → immediate intercept → human escalation

### Critical Gaps Analysis

**Gap 1: Human-in-Loop Governance Workflows**
- **5-Layer Emphasis:** Humans validate critical outputs before execution
- **Substrate Status:** Designed for governance layer but approval workflows not implemented
- **Timeline:** Can defer post-v1 (human present during execution phase)
- **Impact:** HIGH for compliance/trust; doesn't block revenue launch

**Gap 2: Evaluation & Quality Frameworks**
- **5-Layer Emphasis:** Multi-modal annotation, bias detection, systematic quality measurement
- **Substrate Status:** Event-sourced audit trail + manual review; RAGAS not integrated
- **Timeline:** Phase 1 (Week 2, critical for knowledge quality)
- **Impact:** MEDIUM - can compensate with governance agents temporarily

**Gap 3: Testing & Validation Framework**
- **5-Layer Emphasis:** Model evaluation, robustness testing, red-teaming
- **Substrate Status:** Manual error review; no systematic testing framework
- **Timeline:** Phase 2 (post-Jetson migration)
- **Impact:** MEDIUM - affects production confidence but not launch blocker

### Phased Integration Strategy

**Phase 1 (Immediate - Next 4 Weeks): V1 Revenue Launch**
- ✅ Qdrant vector database integration (critical blocker)
- ✅ Telemetry aggregation service (protocol ready, needs implementation)
- ✅ RAGAS evaluation framework (quality measurement)
- ✅ Orchestrator + queue system production hardening
- ⏳ Human governance workflows (defer to Phase 2 if timeline tight)

**Phase 2 (Post-Jetson - Weeks 5-8): Production Hardening**
- ⏳ Human-in-loop approval gates (before orchestrator acts on governance flags)
- ⏳ Automated testing framework (robustness validation)
- ⏳ Admin UI telemetry integration (real-time monitoring)

**Phase 3 (Cloud Preparation - Weeks 9-12): Distributed System Readiness**
- ⏳ Multi-modal data pipeline (LlamaIndex patterns)
- ⏳ NIST AI Risk Management Framework (governance backbone)
- ⏳ MCP adoption for standard protocol compliance

### Build vs. Buy Decisions (From Stack Comparison)

| Gap | Build Custom | Buy Standard | Decision | Rationale |
|-----|--------------|--------------|----------|-----------|
| Evaluation | Custom (SubstrateLoom) | RAGAS/TruLens | BUY RAGAS | You have provenance others lack; use both |
| Protocols | MessagePack (custom) | MCP (standard) | KEEP MessagePack + ADOPT MCP | Internal vs. external communication |
| Testing | Custom framework | CrewAI/LangGraph | BORROW PATTERNS | Don't abandon existing; study error recovery |
| Human Governance | Custom escalation | NEMO Guardrails | BUILD CUSTOM | 5 paradigms require structural governance |

**Reference:** See [11_agentic_stack_models_comparison.md](11_agentic_stack_models_comparison.md) for full analysis

---

## Gap Analysis: What's Actually Missing

**Note:** Task system is already sophisticated. These gaps are enhancements/integrations, not foundational.

### Critical Blockers (Must Have for v1)
1. **Vector Database (Qdrant)** - Can't query knowledge substrate without it
2. **Observability/Tracing** - Need to debug complex task workflows
3. **Evaluation framework (RAGAS)** - No way to measure knowledge quality
4. **Error Recovery Patterns** - Enhance existing task system with retry/compensation

### Important but Deferrable (v1.1)
5. Memory tiering automation
6. Continuous ingestion pipeline
7. Browser automation tools
8. Cloud deployment (Kubernetes)
9. Prometheus/Grafana monitoring

### Long-Term (v2+)
10. Constitutional self-training setup
11. Distributed compute (Ray)
12. Workflow orchestration (Temporal)

---

## Build vs. Buy Decision Matrix

| Layer | Component | Status | Decision | Reason | Timeline |
|---|---|---|---|---|---|
| 1 | Foundation Models | Partial | BUY + BUILD | Ai2 partnership + local fine-tuning | Weeks 1-4 |
| 2 | Agent Frameworks | Excellent | KEEP + ENHANCE | Task system already sophisticated; enhance with observability/error recovery | Week 2-4 (enhancements) |
| 3 | Planning & Reasoning | Missing | BUILD | ReAct pattern as behavior | Week 3 |
| 4 | Tools & Actions | Good | INTEGRATE | Add browser + SQL tools | Week 2 |
| 5 | Memory Systems | Good | KEEP + ENHANCE | Adopt Mem0 patterns | Week 4 |
| 6 | Vector Database | CRITICAL | INTEGRATE Qdrant | Can't function without it | Week 1 |
| 7 | Data Ingestion | Excellent | KEEP CUSTOM | SubstrateLoom is your moat | Ongoing |
| 8 | Multi-Agent Coord | Missing | BUILD | Hierarchical pattern | Week 2-3 |
| 9 | Embeddings | Good | USE AS-IS | nomic-embed-text sufficient | No change |
| 10 | Execution & Runtime | Good | ENHANCE | Add health checks, monitoring | Week 2-3 |
| 11 | Evaluation | CRITICAL | INTEGRATE RAGAS | Measure quality systematically | Week 2 |
| 12 | Governance | Partial | BUILD CUSTOM | Policy engine + permissions | Week 3-4 |

---

## 8-Week Implementation Roadmap

### Week 1: Foundation & Critical Integration
- [ ] Integrate Qdrant instance
- [ ] Connect SubstrateLoom → Qdrant upsert
- [ ] Implement basic semantic search endpoint
- [ ] Add RAGAS evaluation framework for knowledge quality

### Week 2: Task System Enhancements & Observability
- [ ] Add error recovery patterns to task execution (retry, compensation)
- [ ] Set up Prometheus + Grafana for workflow tracing
- [ ] Implement observability in task lifecycle
- [ ] Add health checks to all containers
- [ ] Study LangGraph/CrewAI error handling patterns

### Week 3: Integration & Coordination
- [ ] Integrate Loom knowledge into task routing (context injection)
- [ ] Study distributed coordination patterns (for v2 planning)
- [ ] Test semantic search with task assignments
- [ ] Document task system architecture

### Week 4: Memory & Research Partnership
- [ ] Integrate Mem0 concepts (priority, decay)
- [ ] Set up continuous ingestion pipeline
- [ ] Reach out to Ai2/Anthropic (partnership proposal)
- [ ] Document first domain fine-tuning results

### Week 5: Jetson Migration (Hardware)
- [ ] Set up Jetson with Docker Compose
- [ ] Port all services to Jetson
- [ ] Test single-machine deployment (laptop + Jetson distributed)
- [ ] Performance profiling

### Week 6: Model Fine-Tuning
- [ ] Start Path A (Domain Fine-Tuning) on Jetson
- [ ] Create EVE medical knowledge dataset
- [ ] Fine-tune OLMo-7B or Phi-3 with QLoRA
- [ ] Evaluate domain-adapted model

### Week 7: Production Hardening
- [ ] End-to-end system testing
- [ ] Performance optimization
- [ ] Backup & recovery procedures
- [ ] Documentation completion

### Week 8: Launch Readiness
- [ ] Final quality assurance
- [ ] NaturalAssistant MVP ready for cloud deployment
- [ ] EVE Auxilium model selected & tested
- [ ] Ready for revenue-generating product launch

---

## Key Questions for Planning Mode

1. **Priority:** Which critical blocker should we tackle first - agent-task-router debug or Qdrant integration?

2. **Architecture:** Should hierarchical orchestration use CrewAI's pattern or build custom supervisor?

3. **Foundation Models:** Start reaching out to Ai2 this week, or wait until Path A (local fine-tuning) is complete?

4. **Evaluation:** What quality threshold do we need for classification accuracy before considering it "good enough"?

5. **Timeline:** Are the 8-week milestones realistic given the other work (Jetson setup, knowledge ingestion)?

---

## References

- Brij Kishore Pandey - Agentic AI Developer Stack (infographic, 12-layer)
- [AI Multiple - 7 Layers of Agentic AI Stack](https://research.aimultiple.com/agentic-ai-stack/) (2025)
- [Uber - Agentic AI Tech Stack](https://www.uber.com/us/en/ai-solutions/the-agentic-ai-tech-stack/) (2025)
- Docker containers: ollama, substrate-memory, polaris-mcp, traefik
- SubstrateLoom: Scissors V4 semantic segmentation protocol
- Foundation Models: [01_foundation_models_research.md](01_foundation_models_research.md)
- Stack Comparison: [11_agentic_stack_models_comparison.md](11_agentic_stack_models_comparison.md)
- Strategic Vision: [07_strategic_vision_summary.md](07_strategic_vision_summary.md) (includes Iris + Orchestrator architecture)

---

**Created:** December 27, 2025
**Last Updated:** December 28, 2025 (added stack models research)
**Next Review:** After Week 1 critical fixes complete

