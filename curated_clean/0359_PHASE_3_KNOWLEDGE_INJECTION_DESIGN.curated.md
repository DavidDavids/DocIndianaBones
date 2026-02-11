<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/v3/PHASE_3_KNOWLEDGE_INJECTION_DESIGN.md
PROCESSED: 2026-01-17T16:55:26.130655
NOTE: Original source file may no longer exist at this location.
-->

# SUBSTRATE PHASE 3 EVOLUTION: Knowledge Injection & Agent Reasoning

> **TAGS**: state_management/architecture (1.00), memory/integration (0.70), ai_compatibility/testing (0.30)

> **TYPE**: ambiguous

# SUBSTRATE PHASE 3 EVOLUTION: Knowledge Injection & Agent Reasoning

**Status**: Design Phase (Post Phases 1-2 consolidation)  
**Date**: 2025-12-23  
**Context**: Based on memory architecture + prompt injection template + 27,635 consolidated knowledge chunks

---

## DESIGN REQUIREMENTS

From Phase 3 specification, Substrate must:
1. **Implement push-based context injection** - Knowledge automatically flows into prompts
2. **Support reentrance patterns** - Agent work remains consistent across invocations
3. **Prioritize cognitive stability** - Constraints enforced, lossless, auditable
4. **Prevent drift** - Agents can't forget decisions or diverge from constraints
5. **Manage context budgets** - Respect token limits, no overflow

From our knowledge consolidation work:
- 1,228 files chunked into 27,635 chunks
- 7 categories with semantic relationships
- Security content scattered across 5 categories (blocking dependency on tagging strategy)
- Need machine-readable knowledge graph for agent traversal

---

## ARCHITECTURE: THREE-LAYER KNOWLEDGE SYSTEM

### Layer 1: PERSISTENT MEMORY (What We Have)
```
┌─────────────────────────────────────────────────────┐
│ Substrate Memory Service (Container)                │
│                                                      │
│ FastAPI endpoints:                                   │
│ ├─ /api/v1/upload    → Store consolidated docs     │
│ ├─ /api/v1/search    → Full-text search (Whoosh)   │
│ ├─ /api/v1/load      → Retrieve by key             │
│ └─ /api/v1/delete    → Remove entry                │
│                                                      │
└──────────────────┬───────────────────────────────────┘
                   │
         ┌─────────▼──────────┐
         │ Persistent Volume  │
         │                    │
         │ memory.json        │ ← Key-value store
         │ index/             │ ← Whoosh full-text index
         │ data/uploads/      │ ← Original files
         └────────────────────┘
```

**Current capability**: Upload docs, search by keyword, retrieve by key

**Missing**: Semantic tagging, knowledge graph, agent-driven traversal, context-aware injection

---

### Layer 2: SEMANTIC KNOWLEDGE GRAPH (What We Need to Design)

Instead of just keywords, we need **machine-readable relationships** that agents can traverse during reasoning.

#### Core Design: TAG + METADATA Framework

**Every consolidated knowledge chunk needs:**

```markdown
## CHUNK_001: THREAT MODEL

**Metadata**:
- **ID**: SECURITY-001-THREAT-MODEL (unique, immutable)
- **Category**: SECURITY (5/7)
- **Source**: SECURITY_ARCHITECTURE.md, lines 1-200
- **Type**: ARCHITECTURAL (vs. OPERATIONAL, COMPLIANCE, EDUCATIONAL)
- **Criticality**: BLOCKING (vs. HIGH, MEDIUM, LOW)
- **Topics**: [threat-model, adversaries, attack-vectors, asset-classification]
- **Dependencies**: [PERMISSION-ARCH, ENCRYPTION-STANDARDS, INCIDENT-RESPONSE]
- **Referenced-by**: [PHILOSOPHY:compartmentalization, OPERATIONS:access-procedures]

**Content**:
[actual chunk content here]
```

#### Why This Metadata?

1. **ID** - Agents can reference exact chunks without ambiguity
2. **Category** - Understand what domain this belongs to
3. **Type** - Distinguish architecture from operations from compliance
4. **Criticality** - Know what's blocking vs. nice-to-have
5. **Topics** - Semantic tags for free-form matching
6. **Dependencies** - What else must be read to understand this
7. **Referenced-by** - Which other domains use this knowledge
8. **Source** - Agents can validate against original files

#### Storage in Memory Layer

```json
{
  "key": "knowledge:chunk:SECURITY-001-THREAT-MODEL",
  "value": {
    "id": "SECURITY-001-THREAT-MODEL",
    "category": "SECURITY",
    "type": "ARCHITECTURAL",
    "criticality": "BLOCKING",
    "topics": ["threat-model", "adversaries", "attack-vectors"],
    "dependencies": ["PERMISSION-ARCH", "ENCRYPTION-STANDARDS"],
    "referenced_by": ["PHILOSOPHY:compartmentalization"],
    "source": "SECURITY_ARCHITECTURE.md:1-200",
    "content": "Full markdown content here...",
    "chunk_number": 1,
    "total_chunks": 9,
    "created_date": "2025-12-23",
    "content_hash": "abc123def456"
  }
}
```

---

### Layer 3: CONTEXT INJECTION ENGINE (What We Build)

**Problem**: When an agent is running an OPERATIONS task (e.g., "Execute this workflow"), how does it get relevant SECURITY constraints automatically?

**Solution**: Context injection engine with three strategies:

#### Strategy 1: Category-Based Injection

When task is marked `category: OPERATIONS`:
1. Auto-inject all `OPERATIONS` chunks (4,990 chunks)
2. Check dependencies in those chunks
3. Auto-inject referenced chunks from other categories
4. Example: If OPERATIONS chunk references "SECURITY:access-control", pull that too

**Pseudocode**:
```python
def inject_context_for_task(task):
    # Start with primary category
    context = memory.search(
        category=task.category,
        criticality__in=["BLOCKING", "HIGH"]
    )
    
    # Add referenced dependencies
    for chunk in context:
        for dep in chunk.dependencies:
            context.add(memory.load(dep))
    
    # Add relevant cross-references
    for chunk in context:
        for ref in chunk.referenced_by:
            if should_include(ref, task):  # Smart filtering
                context.add(memory.load(ref))
    
    return context
```

#### Strategy 2: Topic-Based Injection

When task mentions "security" or "compliance" or "encryption":
1. Search metadata topics for keywords
2. Pull all chunks tagged with matching topics
3. Sort by criticality
4. Respect context budget

**Example**: OPERATIONS task that mentions "encryption":
- Agent context automatically includes all chunks tagged `encryption`
- From SECURITY, GOVERNANCE, ARCHITECTURE
- Respecting token budget

**Pseudocode**:
```python
def inject_by_topic(task_text, task_budget_tokens):
    topics = extract_topics(task_text)  # NLP on task description
    
    context = []
    for topic in topics:
        chunks = memory.search(topics__contains=topic)
        for chunk in sorted(chunks, key=criticality):
            if context_tokens + chunk_tokens < task_budget_tokens:
                context.add(chunk)
    
    return context
```

#### Strategy 3: Dependency-Chain Injection

When a chunk is pulled, automatically include its entire dependency chain (up to depth limit).

**Example**: Pull PERMISSION-ARCH chunk → automatically include THREAT-MODEL (dependency) → automatically include ENCRYPTION-STANDARDS (shared dependency)

**Pseudocode**:
```python
def inject_with_dependencies(chunk_id, depth=2):
    context = [memory.load(chunk_id)]
    
    def add_deps(chunk, current_depth):
        if current_depth >= depth:
            return
        for dep in chunk.dependencies:
            dep_chunk = memory.load(dep)
            context.add(dep_chunk)
            add_deps(dep_chunk, current_depth + 1)
    
    add_deps(context[0], 0)
    return context
```

---

## IMPLEMENTATION: Three Phases

### Phase 3.1: Metadata Enrichment

**What**: Add metadata layer to all 27,635 consolidated chunks

**How**:
1. For each consolidated category file (7 files total)
2. Parse chunks and extract existing metadata (source, lines)
3. Add:
   - Unique immutable IDs (CATEGORY-###-DESCRIPTIVE-NAME)
   - Type classification (ARCHITECTURAL, OPERATIONAL, COMPLIANCE, etc.)
   - Criticality assessment (BLOCKING, HIGH, MEDIUM, LOW)
   - Topic tags (semantic keywords for free-form matching)
   - Dependency references (what else must be read)
   - Cross-references (what other chunks reference this)

**Effort**: ~4-6 hours to enrich all 27,635 chunks with structured metadata

**Deliverable**: 7 metadata-enriched category files + data structure schema

### Phase 3.2: Memory System Extension

**What**: Extend Substrate memory API to understand metadata

**How**:
1. Modify upload endpoint to accept/store metadata
2. Add metadata to JSON storage structure
3. Extend search endpoint to filter by:
   - Criticality
   - Type
   - Topic (using semantic matching)
   - Category
   - Dependencies
4. Create new endpoints:
   - `/api/v1/dependencies/{chunk_id}` - Get all deps recursively
   - `/api/v1/graph/{chunk_id}` - Get full knowledge graph around chunk
   - `/api/v1/related/{topic}` - Get all chunks with topic

**Effort**: ~3-4 hours implementation + testing

**Deliverable**: Extended memory API with knowledge graph support

### Phase 3.3: Context Injection Engine

**What**: Build the injection logic that automatically flows knowledge into agent prompts

**How**:
1. Implement three injection strategies (category-based, topic-based, dependency-chain)
2. Build context budget awareness (respect token limits)
3. Create injection hooks in Polaris:
   - Before task execution: `inject_context_for_task(task)`
   - Before prompt sending: `enrich_prompt_with_context(prompt, context)`
4. Create reentry/state management:
   - Which chunks were injected? (track in memory)
   - Which decisions were made? (track in ACTIVE_WORK_TODO.md)
   - Can agent resume from same injection? (stateful)

**Effort**: ~6-8 hours implementation + integration testing

**Deliverable**: Context injection engine integrated with Polaris

### Phase 3.4: Agent Reasoning with Knowledge Graph

**What**: Enable agents to actively traverse knowledge graph during reasoning

**How**:
1. Provide agents with graph traversal tools:
   - `memory_find_dependencies(chunk_id)` - What must I read?
   - `memory_find_related(topic)` - What else is related?
   - `memory_find_cross_references(chunk_id)` - Who references this?
   - `memory_context_budget()` - How many tokens left?
2. Agents can request context during execution
3. Track all context requests in audit log

**Effort**: ~4-5 hours implementation

**Deliverable**: Agent-accessible knowledge graph traversal API

---

## SECURITY CONSOLIDATION INTEGRATION

**Blocking dependency resolved**: Now we can finalize the tagging strategy.

### For Security Content:

Instead of simple anchor references, we now have:

```markdown
## Breadcrumb in OPERATIONS:

When accessing workflow execution procedures, system injects:
- All OPERATIONS chunks (category-based)
- All chunks tagged [security] (topic-based)  
- All chunks in SECURITY:access-control dependencies (dependency-chain)

This means ANY OPERATIONS task automatically gets relevant SECURITY context:
- Threat model (why these constraints exist)
- Permission architecture (who can do what)
- Encryption policies (how to protect data)
- Incident response (what to do if something breaks)

Agent can then traverse: OPERATIONS → (sees dependency on SECURITY:permission-arch) → loads it → sees dependencies on SECURITY:threat-model → loads it → full context available
```

### Implementation for Consolidation:

1. When extracting security chunks from PHILOSOPHY/OPERATIONS/ARCHITECTURE/GOVERNANCE
2. Assign them metadata:
   - **ID**: SECURITY-###-[domain]-[specific-topic]
   - **Dependencies**: What they depend on
   - **Referenced-by**: Which other domains reference them
   - **Topics**: [security, threat-model, permission, encryption, compliance, etc.]

3. In source categories, replace extracted content with:
   - Brief summary (1-2 sentences)
   - Reference: "Full details in SECURITY-###-[ID] (see also: SECURITY-### for context)"
   - Auto-inject note: "When agents work on OPERATIONS tasks, this SECURITY context is automatically injected"

This way:
- Single source of truth (SECURITY)
- Breadcrumbs for humans (who removed this content)
- Automatic injection for agents (no manual context gathering)

---

## IMPLEMENTATION ROADMAP

**Current**: You're here (designing the evolution)

**Next** (Session order):
1. Finalize tagging strategy (20 min) - Use metadata framework above
2. Return to doc processing (2 hours) - Implement aggressive security consolidation with proper IDs
3. Enrich all chunks with metadata (4-6 hours) - Phase 3.1
4. Extend memory system (3-4 hours) - Phase 3.2
5. Build injection engine (6-8 hours) - Phase 3.3
6. Agent traversal API (4-5 hours) - Phase 3.4

**Total remaining**: ~20-30 hours of work

---

## STORAGE STRATEGY FOR PHASE 3 STATE

**New file**: `HaiberDyn/Substrate/docs/v3/PHASE_3_METADATA_ENRICHMENT.md`
- Track which chunks are enriched
- Store metadata schema version
- Record dependencies discovered
- Track cross-references identified

**New file**: `HaiberDyn/Substrate/docs/v3/CONTEXT_INJECTION_DESIGN.md`
- Three strategies documented
- Budget awareness rules
- Integration points with Polaris
- Reentry/state management design

**Update**: `ACTIVE_WORK_TODO.md`
- Move from "waiting for Substrate design" to "implementing Phase 3"
- Break into 4 sub-phases with specific deliverables

---

## CRITICAL DESIGN DECISIONS

### Decision 1: Metadata Storage Location

**Option A**: Store metadata IN memory.json alongside content (this design)
- Pros: Single source of truth, easy to load together
- Cons: JSON bloat, harder to update

**Option B**: Store metadata separately, content indexed by ID
- Pros: Decouple structure from content
- Cons: Two systems to keep in sync

**Recommendation**: Option A (this design). Metadata is small relative to content.

### Decision 2: Topic Tagging Vocabulary

**Needed**: Standardized vocabulary for semantic topics

**Current vocabulary from consolidation**:
- Security domain: threat, vulnerability, attack, breach, permission, authentication, authorization, encryption, compliance, audit, incident, risk
- Operations domain: workflow, procedure, task, execution, scheduling, monitoring, logging, deployment
- Architecture domain: design, pattern, system, component, interface, integration, scalability
- Economics domain: cost, value, pricing, roi, effort, timeline, resource
- Governance domain: policy, rule, decision, authority, approval, exception, tracking
- Philosophy domain: principle, vision, goal, constraint, trade-off, rationale
- Temporal domain: schedule, timeline, roadmap, dependency, critical-path

**Deliverable**: TOPIC_VOCABULARY.md - Standardized semantic tags for all chunks

### Decision 3: Dependency Depth Limit

**Question**: When pulling a chunk, how deep should we recursively pull dependencies?

**Options**:
- Depth 0: Just the chunk (not useful)
- Depth 1: Chunk + immediate dependencies
- Depth 2: Chunk + deps + deps of deps (recommended)
- Depth unlimited: Everything (kills context budget)

**Recommendation**: Depth 2 with context budget override (stop if approaching token limit)



<!-- BLOCK_SEPARATOR -->

# Decision 3: Dependency Depth Limit

> **TAGS**: security/implementation (1.00), technical_architecture/architecture (0.30), state_management/implementation (0.20)

> **TYPE**: detail

---

## NEXT STEP: YOUR DECISION

This design answers:
1. ✅ How will agents automatically get relevant SECURITY context? (Category + Topic + Dependency injection)
2. ✅ What tag format will agents understand? (Metadata framework with ID/Type/Criticality/Topics)
3. ✅ How does this support knowledge graph traversal? (Three injection strategies + graph API)
4. ✅ How do we solve the security scatter problem? (Consolidate with metadata, auto-inject)

**Ready to**:
- [ ] Approve this design?
- [ ] Request changes?
- [ ] Return to doc processing to implement consolidation?

**OR** if you see gaps/want refinements, tell me which section needs rework.

