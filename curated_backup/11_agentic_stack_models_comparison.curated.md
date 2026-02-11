<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/special_research/11_agentic_stack_models_comparison.md
PROCESSED: 2026-01-17T04:30:18.029097
NOTE: Original source file may no longer exist at this location.
-->

# Agentic AI Stack Models Comparison & Integration Strategy

> **TAGS**: technical_architecture/implementation (1.00), operations/requirements (0.70), security/governance (0.30)

> **TYPE**: detail

# Agentic AI Stack Models Comparison & Integration Strategy

**Status:** Research documentation comparing multiple agentic AI stack models
**Created:** December 28, 2025
**Purpose:** Identify integration opportunities, compensations, and phased adoption strategy

---

## Executive Summary

Multiple stack models exist for agentic AI systems:
- **12-Layer Model** (infographic-based, technical focus)
- **7-Layer Model** (AI Multiple, value-accrual focused)
- **5-Layer Model** (Uber, enterprise production focus)
- **Emerging 2025 Components** (LlamaIndex, MCP, NIST governance)

HaiberDyn Substrate covers components across all models but with unique implementations. This document identifies where to integrate external solutions vs. enhance custom implementations.

---

## 1. STACK MODEL COMPARISON

### 12-Layer Model (Original Reference)

1. Foundation Models
2. Agent Frameworks
3. Planning & Reasoning
4. Tools & Actions
5. Memory Systems
6. Vector Databases & Knowledge Stores
7. Data Ingestion & Perception
8. Multi-Agent Coordination
9. Embeddings & Representation
10. Execution & Runtime
11. Evaluation, Safety & Observability
12. Guardrails & Governance

**Focus:** Technical completeness, exhaustive component enumeration

---

### 7-Layer Model (AI Multiple, 2025)

1. **Foundation Model Infrastructure** - Models, compute, data infrastructure
2. **Agent Runtime & Infrastructure** - Execution environments, memory, embedding stores
3. **Protocols & Interoperability** - Standards for agent coordination and communication
4. **Orchestration** - Frameworks managing prompt engineering and data flow
5. **Tooling & Enrichment** - External tools, APIs, knowledge retrieval
6. **Applications** - User-facing interfaces (copilots, agent teammates)
7. **Observability & Governance** - Monitoring, safety, deployment

**Focus:** Where value accrues, consolidating related capabilities

---

### 5-Layer Model (Uber, Enterprise 2025)

1. **Orchestration Layer** - Multi-agent orchestration, task sequencing, routing
2. **Human-in-the-Loop Governance** - Human validation, hybrid workflows
3. **Data & Evaluation Pipelines** - Multi-modal annotation, bias detection, validation
4. **Testing & Validation** - Model evaluation, robustness, red-teaming
5. **Infrastructure & Integration** - Cloud-native, API-first, enterprise connectivity

**Focus:** Production readiness, governance-first, human oversight

---

### Key Differences Across Models

| Component | 12-Layer | 7-Layer | 5-Layer | Substrate Status |
|-----------|----------|---------|---------|------------------|
| **Foundation Models** | Layer 1 | Layer 1 | Implicit | ✅ Ollama + Qwen |
| **Orchestration** | Layers 2, 8, 10 | Layer 4 | Layer 1 | ✅ Custom (Orchestrator Agent) |
| **Human Governance** | Layer 12 | Layer 7 | Layer 2 (Primary) | ⚠️ Psychologist/Consensus (governance agents only) |
| **Multi-Agent Coordination** | Layer 8 | Implicit | Layer 1 | ✅ Custom (queue-based) |
| **Tools & Actions** | Layer 4 | Layer 5 | Implicit | ✅ ToolShed (50+ tools) |
| **Memory Systems** | Layer 5 | Layer 2 | Implicit | ✅ 3-tier memory system |
| **Data & Evaluation** | Layer 7, 11 | Layer 7 | Layer 3 (Primary) | ⏳ SubstrateLoom exists; evaluation pipelines incomplete |
| **Observability** | Layer 11 | Layer 7 | Layer 4 | ⏳ Protocol designed, aggregation incomplete |
| **Protocols/Standards** | Not explicit | Layer 3 (Primary) | Implicit | ⏳ MessagePack designed; MCP integration pending |

---

## 2. SUBSTRATE COVERAGE ACROSS MODELS

### What Substrate Has (Mapped to All Models)

**Foundation & Runtime (12-L1, 7-L1, 7-L2):**
- ✅ Ollama local inference (Qwen 2.5:7b)
- ✅ Docker Compose orchestration (Traefik gateway)
- ✅ 3-tier memory system (working → persistent → archive)

**Agent Frameworks & Orchestration (12-L2/L8/L10, 7-L4, 5-L1):**
- ✅ 8 agent types (RESEARCHER, CODER, PLANNER, IRIS, TASK, PSYCHOLOGIST, CONSENSUS)
- ✅ Orchestrator Agent (Master Control Program pattern)
- ✅ Queue-based asynchronous task coordination
- ✅ Governance agents (Psychologist + Consensus) with variance detection
- ✅ Custom task system (lifecycle, dependencies, work-stealing queues)

**Tools & Enrichment (12-L4, 7-L5):**
- ✅ ToolShed (50+ tools with capability-based permissions)
- ✅ Polaris MCP (Claude Desktop integration, MCP-based)
- ✅ Searxng web search integration
- ✅ Custom tool permission framework

**Knowledge Systems (12-L5/L6, 7-L2/L5):**
- ✅ Vector database (nomic-embed-text via ollama-embeddings)
- ✅ Semantic search via embeddings
- ✅ SubstrateLoom (900+ files, 35K+ segments ingested)

**Data Processing (12-L7, 7-L5):**
- ✅ SubstrateLoom ingestion (markdown shards, full provenance)
- ✅ Semantic segmentation (DBSCAN clustering)
- ⏳ Continuous ingestion pipeline (not yet)

**Observability (12-L11, 7-L7, 5-L4):**
- ✅ Telemetry protocol designed (JSON event structure)
- ✅ MessagePack + Redis event bus (designed, not implemented)
- ✅ Observation points (multi-format converters designed)
- ✅ Event-sourced audit trail
- ⏳ Central aggregation service (not yet)
- ⏳ Dashboard visualization (not yet)

**Governance (12-L12, 7-L7, 5-L2):**
- ✅ Psychologist + Consensus agents (variance detection, drift correction)
- ✅ Vaultwarden (secrets management)
- ✅ Capability-based permission system (tools)
- ⏳ Human-in-the-loop approval workflows (governance layer only, not system-wide)

---

## 3. CRITICAL GAPS ACROSS ALL MODELS

### Gap 1: Human-in-the-Loop Governance (Emphasized in 5-Layer, Missing System-Wide)

**What 5-Layer Emphasizes:**
- Humans validate critical outputs before execution
- Hybrid workflows balancing autonomy with oversight
- Human approval gates in decision-critical paths

**Substrate Status:**
- ✅ Psychologist/Consensus agents can flag variance
- ❌ No human approval gates before orchestrator acts on flagged agents
- ❌ No human sign-off on Iris strategic decisions
- ⏳ System-wide human governance layer not implemented

**Gap Severity:** HIGH - Critical for trust, compliance, autonomy boundaries

---

### Gap 2: Data & Evaluation Pipelines (Emphasized in 5-Layer, Incomplete)

**What 5-Layer Emphasizes:**
- Multi-modal annotation (text, audio, video, sensor data)
- Bias detection and validation processes
- Quality labeled datasets as foundational

**Substrate Status:**
- ✅ DBSCAN semantic clustering (partial)
- ✅ SubstrateLoom provenance tracking
- ❌ Multi-modal annotation system (not implemented)
- ❌ Systematic bias detection (not implemented)
- ❌ Evaluation frameworks (RAGAS, TruLens, PromptFoo not integrated)

**Gap Severity:** MEDIUM - Affects model quality but can be compensated by governance agents

---

### Gap 3: Protocols & Interoperability (Emphasized in 7-Layer, Partially Done)

**What 7-Layer Emphasizes:**
- Standardized protocols for agent coordination
- Model Context Protocol (MCP) as emerging standard
- Vendor-agnostic interoperability

**Substrate Status:**
- ✅ MessagePack protocol designed (binary transport)
- ✅ Polaris MCP (Claude Desktop integration)
- ⏳ MCP adoption across worker agents (not yet)
- ❌ Standard agent-to-agent communication protocol (custom queue-based approach used instead)

**Gap Severity:** MEDIUM - Works for now; MCP adoption can happen in Phase 2

---

### Gap 4: Testing & Validation Framework (Emphasized in 5-Layer, Incomplete)

**What 5-Layer Emphasizes:**
- Model evaluation frameworks
- Robustness testing and red-teaming
- Continuous monitoring dashboards

**Substrate Status:**
- ✅ Event-sourced audit trail (manual review)
- ⏳ Systematic evaluation framework (not implemented)
- ⏳ Red-teaming capability (not implemented)
- ⏳ Continuous monitoring dashboards (Prometheus/Grafana noted but not deployed)

**Gap Severity:** MEDIUM - Can be addressed post-Jetson migration

---

## 4. UNIQUE SUBSTRATE IMPLEMENTATIONS

### Custom Implementations (Not in Standard Models)

**Queue-Based Asynchronous Coordination:**
- Problem: Standard models show orchestrator polling agents
- Substrate Solution: Queue-based pull model (workers self-pace)
- Benefit: Scales to distributed compute, no polling bottleneck
- Status: Designed, needs implementation

**Master Control Program Orchestrator:**
- Problem: Standard frameworks show task routing only
- Substrate Solution: Intelligent decomposition, learning, clarity demands
- Benefit: Adapts to worker capabilities, guards quality
- Status: Partially implemented (EnhancedAgentOrchestrator exists)

**Iris Singleton Partnership Model:**
- Problem: Standard models don't address human-AI partnership at scale
- Substrate Solution: Singleton Iris (strategic partner + perpetual steward)
- Benefit: Learns user deeply, plans succession, guards vision
- Status: Designed, core agent framework emerging

**Governance Correction Pattern:**
- Problem: Standard models don't show drift detection + correction
- Substrate Solution: Psychologist/Consensus → Orchestrator → Reinitialize → Re-enqueue
- Benefit: Prevents cascading failures, maintains system coherence
- Status: Conceptually clear, implementation incomplete

---

## 5. INTEGRATION OPPORTUNITIES (Phased Adoption)

### Phase 1 (Immediate - Next 4 Weeks)

**Priority: Complete Core Gaps**

1. **Telemetry Aggregation Service** (Design ready, needs implementation)
   - Tool: Redis consumer for MessagePack events
   - Effort: 2-3 days
   - Benefit: Observability pipeline closes
   - Source: Your Layer 11 design

2. **Dashboard Visualization** (Prometheus/Grafana)
   - Integration: Expose telemetry metrics to Prometheus
   - Effort: 1-2 days
   - Benefit: Real-time system visibility
   - Source: Uber 5-Layer (Layer 4 emphasis)

3. **Human-in-Loop Approval Gates** (Governance layer)
   - Pattern: Before orchestrator acts on governance flags
   - Effort: 1 week
   - Benefit: Compliance, trust, autonomy boundaries
   - Source: Uber 5-Layer (Layer 2 emphasis)

---

### Phase 2 (Post-Jetson - Weeks 5-8)

**Priority: Production Hardening**

1. **Evaluation Framework** (RAGAS or custom)
   - Decision: Custom using SubstrateLoom results vs. third-party
   - Effort: 2-3 weeks
   - Benefit: Systematic quality measurement
   - Source: Uber 5-Layer (Layer 4 emphasis)

2. **Testing & Red-Teaming** (Custom or CrewAI pattern)
   - Pattern: Automated adversarial task generation
   - Effort: 3-4 weeks
   - Benefit: Robustness validation
   - Source: Uber 5-Layer + AI Multiple research

3. **MCP Adoption** (Standard protocol)
   - Scope: Worker agent communication via MCP
   - Effort: 2-3 weeks (after Jetson stable)
   - Benefit: Vendor flexibility, cleaner integration points
   - Source: AI Multiple 7-Layer (Layer 3 emphasis)

---

### Phase 3 (Cloud Preparation - Weeks 9-12)

**Priority: Distributed System Readiness**

1. **Multi-Modal Data Pipeline** (LlamaIndex Agentic Document Workflows or custom)
   - Scope: Audio, video, sensor data ingestion
   - Effort: 4-6 weeks
   - Benefit: Richer context for agents
   - Source: LlamaIndex 2025 innovation

2. **NIST AI Risk Management Framework** (Governance backbone)
   - Scope: Formal risk assessment, compliance documentation
   - Effort: 2-3 weeks (mostly governance agent mapping)
   - Benefit: Enterprise readiness, regulatory positioning
   - Source: Emerging 2025 standard

---

## 6. COMPENSATIONS (Where You've Built Custom)

### Compensation 1: No Standard Orchestration Framework

**Gap:** LangGraph, CrewAI, AutoGen provide orchestration frameworks

**Substrate Approach:**
- Custom Orchestrator Agent (Master Control Program)
- Queue-based coordination (not polling-based)
- Governance agents as correction loop

**Effectiveness:** ✅ Addresses scaling concerns better than alternatives
**Risk:** ⚠️ Must maintain, no vendor support
**Migration Path:** Can integrate LangGraph patterns if needed; queue model is compatible

---

### Compensation 2: No Standard Evaluation Framework

**Gap:** RAGAS, TruLens, PromptFoo provide systematic evaluation

**Substrate Approach:**
- SubstrateLoom provenance tracking (source → decision traceability)
- Event-sourced audit trail (manual review of failures)
- Psychologist agent monitoring (heuristic variance detection)

**Effectiveness:** ⚠️ Manual and heuristic; works for now
**Risk:** Doesn't scale to hundreds of agents
**Migration Path:** Integrate RAGAS or custom evaluation layer post-Jetson

---

### Compensation 3: Queue-Based vs. Standard Polling

**Gap:** Standard frameworks assume orchestrator polls agents continuously

**Substrate Approach:**
- Worker queues (agents pull tasks)
- Team queues (swarm capability)
- Governance inbox queues (results flow back)

**Effectiveness:** ✅ Scales better, works across compute boundaries
**Risk:** ⏳ Not yet implemented; design exists
**Migration Path:** Implement queue infrastructure; can coexist with governance layer

---

## 7. DECISIONS NEEDED

### Decision 1: Evaluation Framework

**Options:**
1. Integrate RAGAS (battle-tested, vendor-backed)
2. Build custom using SubstrateLoom traceability
3. Hybrid (use SubstrateLoom for tracing, RAGAS for metrics)

**Recommendation:** Hybrid - SubstrateLoom gives you provenance other systems lack

---

### Decision 2: Protocol Strategy

**Options:**
1. Keep custom MessagePack protocol (works, no dependency)
2. Migrate to MCP (vendor standard, cleaner)
3. Support both (complexity, flexibility)

**Recommendation:** Keep MessagePack for inter-agent comms, adopt MCP for tool integration

---

### Decision 3: Human-in-Loop Implementation

**Options:**
1. Governance agents only (current, limited scope)
2. System-wide approval gates (high trust, slower)
3. Risk-based gates (approve high-impact decisions, auto-proceed low-risk)

**Recommendation:** Risk-based model - governance agents score decision risk, Iris decides approval threshold

---

## 8. SOURCES & REFERENCES

- [AI Multiple - 7 Layers of Agentic AI Stack](https://research.aimultiple.com/agentic-ai-stack/)
- [Netguru - AI Agent Tech Stack 2025](https://www.netguru.com/blog/ai-agent-tech-stack)
- [Uber - Agentic AI Tech Stack](https://www.uber.com/us/en/ai-solutions/the-agentic-ai-tech-stack/)
- [LlamaIndex - Agentic Document Workflows](https://docs.llamaindex.ai/en/stable/examples/agent/document_agent/)
- [NIST AI Risk Management Framework](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)

---

## END OF COMPARISON

**Status:** Research complete
**Next Action:** User review and decision on integration priorities


