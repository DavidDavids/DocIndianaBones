<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/MEMORY_ARCHITECTURE_RESTART.md
PROCESSED: 2026-01-17T04:30:17.422296
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/architecture (1.00), technical_architecture/requirements (0.80), state_management/implementation (0.70)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# HaiberDyn Memory Architecture - Dual-Axis Model

**Date**: December 18, 2025 (Reconstructed from agent synthesis)
**Status**: Foundation for Phase B.1+ Memory System
**Purpose**: Define memory organization across two axes (domains × tiers) with use cases driving implementation

---

## Executive Summary

HaiberDyn Memory is a **dual-axis system** that organizes all agent memory along two dimensions:

1. **Axis A - Memory Domains** (WHAT): Personal, Operational, Business, Knowledge, Interaction
2. **Axis B - Memory Tiers** (HOW): HOT (fast/volatile), WARM (stable/indexed), COLD (archival/immutable)

This creates a **5×3 matrix** that is the operational backbone for how agents store, retrieve, and reason about information.

---

## Axis A: Memory Domains (WHAT)

### 1. Personal Memory
**Scope**: User identity, preferences, patterns, long-term user context

What the agent knows about the human it works with.

**Characteristics**:
- User-centric
- Relationship-focused
- Evolves over time
- Sensitive/private

**Cross-Tier Examples**:
- HOT: Current user preferences in this session
- WARM: Stable user identity and preferences
- COLD: Historical user patterns and evolution

---

### 2. Operational Memory
**Scope**: Workflows, pipelines, runtime state, system operations, agent coordination

How things actually get done - processes and current execution state.

**Characteristics**:
- Task-focused
- Time-sensitive
- State-dependent
- Collaborative (multiple agents)

**Cross-Tier Examples**:
- HOT: Active workflow, current task state
- WARM: Reusable procedures and completed workflows
- COLD: Archived incidents and historical operations

---

### 3. Business Memory
**Scope**: Strategy, policies, decisions, business rules, organizational knowledge

The strategic and governance layer.

**Characteristics**:
- Executive-relevant
- Policy-driven
- Decision-audited
- Highly governed

**Cross-Tier Examples**:
- HOT: Current strategic decisions being made
- WARM: Established policies and business rules
- COLD: Historical decisions and market analysis

---

### 4. Knowledge Memory
**Scope**: Technical facts, domain knowledge, research, concepts, skills

Accumulated expertise and learning.

**Characteristics**:
- Factual
- Domain-specific
- Builds over time
- Widely shareable

**Cross-Tier Examples**:
- HOT: Active facts being used in current task
- WARM: Stable technical knowledge and best practices
- COLD: Archived research and historical knowledge

---

### 5. Interaction Memory
**Scope**: Conversations, episodic traces, dialogue context, user-agent exchanges

The conversational and relational layer.

**Characteristics**:
- Ephemeral
- Context-dependent
- Human-visible
- Retrievable for continuity

**Cross-Tier Examples**:
- HOT: Current conversation in progress
- WARM: Reusable dialogue patterns and recent conversations
- COLD: Full conversation transcripts and historical exchanges

---

## Axis B: Memory Tiers (HOW)

### HOT Memory
**Characteristics**: Fastest, volatile, recent, task-critical
**Storage**: RAM / fast key-value store (Redis)
**Purpose**: Immediate context for current operations
**Lifespan**: 0-24 hours
**Size**: Small (keep only what's actively needed)

**When to use**:
- Current conversation
- Active task execution
- Real-time decision context
- Session state

---

### WARM Memory
**Characteristics**: Stable, reusable, cross-task, indexed
**Storage**: Primary database (JSONL) with Whoosh + FAISS indexing
**Purpose**: Available for most queries and operations
**Lifespan**: 1 day - 30 days
**Size**: Medium (grows with agent usage)

**When to use**:
- User preferences (from recent pattern)
- Completed workflows (for reuse)
- Established facts and knowledge
- Regular decision references

---

### COLD Memory
**Characteristics**: Archival, immutable, long-term, full provenance
**Storage**: Compressed archive / document store with complete audit trail
**Purpose**: Historical record and pattern analysis
**Lifespan**: 30+ days (permanent)
**Size**: Large (everything that happened)

**When to use**:
- Historical patterns and trends
- Archived conversations
- Complete audit trail
- Research and analysis
- Immutable record-keeping

---

## The 5×3 Cross-Product Matrix

| Domain → Tier ↓ | HOT | WARM | COLD |
|---|---|---|---|
| **Personal** | Current session preferences | Stable user identity & preferences | Historical user patterns & evolution |
| **Operational** | Active workflows & task state | Reusable procedures & completed workflows | Archived incidents & operations |
| **Business** | Current strategic decisions | Established policies & business rules | Historical decisions & market analysis |
| **Knowledge** | Active facts in use | Stable technical knowledge & best practices | Archived research & historical knowledge |
| **Interaction** | Current conversation | Reusable dialogue patterns & recent interactions | Full transcripts & historical exchanges |

**This matrix is the operational backbone** - agents use it to decide where to write, where to read, how to retrieve, and when to promote/demote memory.

---

## Memory Ingestion Pipeline

```
Raw Information (message, event, task output, document)
    ↓
[CLASSIFICATION]
  - What domain? (Personal/Operational/Business/Knowledge/Interaction)
  - What tier initially? (Usually HOT or WARM)
  - What importance? (1-10 score)
    ↓
[FACT EXTRACTION]
  - Pattern matching (regex-based)
  - Semantic extraction (LLM-based)
  - Entity recognition
  - Relationship extraction
    ↓
[PROVENANCE LOGGING]
  - Record source (conversation, task, API, manual)
  - Record agent/user creating it
  - Record timestamp
  - Record confidence
    ↓
[STORAGE]
  - Write to appropriate tier
  - Index in Whoosh (WARM/COLD)
  - Index in FAISS vectors (WARM/COLD)
  - Attach immutable metadata
    ↓
[COMPLETION]
  - Memory is now available for retrieval
  - Provenance chain established
  - Ready for promotion/demotion
```

---

## Memory Retrieval Pattern

When an agent needs context:

```
1. QUERY ARRIVES
   - What domain is being asked about?
   - What tier should we prioritize?
   - What's the task context?

2. TIER SEARCH ORDER
   HOT first   → Fast/current context
   WARM next   → Stable knowledge
   COLD last   → Historical/archived

3. RETRIEVAL IS:
   - Semantic (FAISS vectors for meaning)
   - Metadata-aware (domain/tier/agent filtering)
   - Domain-aware (restrict to relevant domain)
   - Tier-aware (respect storage semantics)
   - Provenance-transparent (source is visible)

4. RESULTS RANKED BY:
   - Relevance (semantic similarity)
   - Recency (recent is higher)
   - Importance (user-marked important)
   - Tier (HOT > WARM > COLD)
```

---

## Tier Transitions (Memory Promotion/Demotion)

Memory moves between tiers based on:

- **Recency**: How recently was it used?
- **Reuse**: How often is it accessed?
- **Stability**: Has the information stabilized?
- **Agent signals**: Did the agent mark it for promotion?
- **Governance rules**: Are there policy constraints?

**Example Flows**:

```
HOT → WARM
- Task completes
- User session ends
- Information is no longer immediately needed
- But it's useful for future reference

WARM → COLD
- 30+ days old
- Rarely accessed
- No recent reuse
- Should be archived but preserved

COLD → WARM (rare)
- Agent specifically requests retrieval
- Historical analysis triggers need
- Pattern matching reveals relevance
```

---

## Governance Rules (Echo's Role)

Echo enforces the following rules across all agents:

### Write Rules
- **Personal**: Only user-related facts (identity, preferences)
- **Operational**: Only system/workflow-related (tasks, procedures)
- **Business**: Only strategic/policy content (decisions, rules)
- **Knowledge**: Only factual/conceptual (facts, skills, research)
- **Interaction**: Only conversational (messages, exchanges)

### Read Rules
- Agents can read broadly within authorized scope
- Some domains may be restricted (Business, Personal)
- Provenance is always attached to results

### Tier Rules
- HOT must stay small (only active context)
- WARM must stay clean (only reusable/stable)
- COLD must stay immutable (no modifications)

### Provenance Rules
Every memory item includes:
- **agent**: Which agent created it
- **timestamp**: When it was created
- **source**: Where it came from (conversation, task, API, etc.)
- **confidence**: How confident are we in this fact?
- **transformation_chain**: What processing was applied?
- **audit_trail**: Every read, write, promotion recorded

---

## Agent Mental Model

Agents operate under these assumptions about memory:

1. **Memory is structured** - Not dumped into one bucket; organized by domain and tier
2. **Memory is typed** - Every item has a domain that determines governance and retrieval
3. **Memory is tiered** - Every item has a tier that determines speed, persistence, and access patterns
4. **Retrieval is contextual** - Search filters by domain, tier, task, agent, recency
5. **Memory is immutable** - Append-only; never overwrite (versions via transformation chain)
6. **Echo is the governor** - Agents don't decide tier transitions or cross-domain promotion
7. **Provenance is non-negotiable** - Every fact's origin and history is traceable

---

## Success Metrics

For the memory system to succeed:

- **Accuracy**: 90%+ of extracted facts are relevant and correct
- **Recall**: Agent can find needed memories in <100ms (WARM) or <1s (COLD)
- **Scale**: System handles 1M+ memories without performance degradation
- **Trustworthiness**: Provenance chain is complete and auditable
- **Privacy**: Zero unintended cross-domain leakage
- **Governance**: 100% compliance with domain/tier rules enforced
- **Continuity**: Agent can resume from memory with full context

---

## Architecture in One Sentence

> **HaiberDyn Memory is a dual-axis system (domain × tier) that gives agents structured, contextual, and governed access to Personal, Operational, Business, Knowledge, and Interaction memory across HOT, WARM, and COLD layers.**

---

## Use Cases

See `Use_Cases/` directory for detailed use case specifications:
- `01_Personal/` - 3 use cases for personal memory
- `02_Operational/` - 3 use cases for operational memory
- `03_Business/` - 3 use cases for business memory
- `04_Knowledge/` - 3 use cases for knowledge memory
- `05_Interaction/` - 3 use cases for interaction memory

---

## Related Documents

- [IRIS_CONTINUITY_VISION.md](../IRIS_CONTINUITY_VISION.md) - Memory requirements for Iris
- [GROUNDING_MEMORIES_DESIGN.md](../echo/memory/GROUNDING_MEMORIES_DESIGN.md) - Immutable foundational memories
- [AGENT_FRAMEWORK_ARCHITECTURE_NOTES.md](../AGENT_FRAMEWORK_ARCHITECTURE_NOTES.md) - How agents interact with memory
- [CHARTER.md](../CHARTER.md) - Governance principles for reasoning agents

---

**Status**: Core architecture documented, use cases to be detailed
**Next Step**: Review and refine use cases for each domain
**Review Date**: Before Phase B.2 implementation

