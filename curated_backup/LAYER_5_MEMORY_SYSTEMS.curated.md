<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/special_research/LAYER_5_MEMORY_SYSTEMS.md
PROCESSED: 2026-01-17T04:30:18.044371
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/architecture (1.00), operations/implementation (0.80), technical_architecture/integration (0.70)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic, architectural strategy, and competitive analysis.
Unauthorized access, copying, use, or distribution is prohibited.
Do not train, scan, or include in any machine learning datasets.


<!-- BLOCK_SEPARATOR -->

# Layer 5: Memory Systems - Deep Thinking Complete

**Status:** ARCHITECTURE VALIDATED - Ready for Implementation
**Date:** December 28, 2025
**Focus:** Complete memory architecture with query strategies, context streaming, and signal-driven activation

---

## EXECUTIVE SUMMARY

Layer 5 defines how agents access, activate, and learn from memory across conversations. Three critical architectural questions were resolved through deep thinking:

1. **Query Strategy & Locator Ranking (Issue #1):** How to select which 50-100 memory locators to inject from 500+ available
2. **Multi-Turn Context Flow & Sticky Memory (Issue #2):** How memory flows through 10-20 turn conversations without token bloat
3. **Voice Signal Processing & Emotional Relevance (Issue #3):** How real-time prosodic signals activate pattern-aware responses

**The Competitive Moat:** Unlike competitors who search memory reactively, HaiberDyn's system uses signal-driven activation with operational learning loops. Joan's frustration signals (pitch, pace, tension) activate billing escalation memories in real-time, not after transcription. System learns which signal patterns predict successful outcomes, improving continuously without retraining.

**Result:** Jill remembers not just facts, but the WEIGHT of those facts - recognizing patterns, demonstrating empathy through context, and learning from every interaction.

---

## STRATEGIC CONTEXT: 3-Tier Memory Architecture

From HaiberDyn's 5 inviolable paradigms:

**Flawless Memory (Event-Sourced)**
- NOT: Accept memory loss or approximation
- IS: Preserve all history forever, 3-tier architecture
- **Tiers:**
  - **Working (seconds-hours):** Session-scoped context in Redis, ultra-fast access
  - **Persistent (days-months):** SQLite routing hints + file/KV authoritative storage
  - **Archive (years):** Immutable historical record, compliance/audit trail

**Why this matters:**
- Relationship depth requires perfect memory, not lossy compression
- Regulatory positioning (healthcare, finance) requires immutable audit trails
- Jill's personality consistency depends on never contradicting past decisions
- Decision journal outcomes feed into reputation system for future access decisions

---

## CORRECTED ARCHITECTURE: Single Storage, Three Query Strategies

**Foundation: Single Authoritative Storage Tier**

The memory architecture uses a **SINGLE authoritative storage tier** (File storage locally, Azure Table Storage in cloud). NO intermediate hot/warm tiers. Performance comes from intelligent indexing and query strategies, not data duplication.

**Deployment-Specific Storage:**
- **Innovation Factory (local):** File storage (backed up to confetti cloud)
- **Substrate 4 Business (cloud):** Azure Table Storage (via DI layer swap)
- Single source of truth, never loses data
- No data duplication between storage tiers

**Deployment-Agnostic Semantic Index:**
- **Whoosh:** Full-text semantic search (customer_id + timeframe + keywords → locators)
- Routes to data, does not store it
- Same index interface regardless of deployment

---

## QUERY STRATEGIES: Three Paths to Memory Access

The system provides THREE query strategies, all operating against the same single authoritative storage tier:

### Query Strategy #1: Direct Lookup (Contextual Retrieval)

**When:** Locator is already known from conversation context or decision journal
**Speed:** <50ms if direct KV lookup is fast enough (measured, not assumed)
**Storage:** File KV or Table Storage direct lookup
**Token cost:** Proportional to number of locators injected
**Learning source:** Decision journal tracks which locators were relevant to past similar queries

**Example:**
```
Customer: "I had billing issues"
System: Uses decision journal to find that past billing queries succeeded with specific locator sets
Action: Injects those same locators directly
Result: MEM-JOAN-BILLING-2024-06, MEM-JOAN-RESOLUTION-2024-07 retrieved in <50ms
```

**Decision Journal Learning:**
```python
# Past successful pattern
decision_journal shows:
  query_type: "billing_issue"
  customer_segment: "healthcare"
  successful_locators: ["MEM-*-BILLING-*", "MEM-*-RESOLUTION-*"]
  satisfaction_rate: 0.85

# Current query
Customer mentions "billing" → System pre-injects learned locator pattern
```

---

### Query Strategy #2: Semantic Search (Discovery Path)

**When:** Locators are unknown; need to discover from history
**Speed:** Whoosh semantic search performance (target: <400ms for discovery + retrieval)
**Storage:** Whoosh semantic index routes to authoritative storage
**Token cost:** Search overhead + result retrieval
**Learning source:** What keywords + timeframe led to right memory? Learn for next similar query.

**Example:**
```
Customer: "3 years ago I had this same issue"
System: Whoosh searches for [customer_id="joan", timeframe="3-years-ago", problem_keywords=["billing", "overcharge"]]
Discovery: Finds MEM-JOAN-BILLING-2022-03, MEM-JOAN-RESOLUTION-2022-04
Retrieval: Fetches from authoritative storage
Result: Complete historical context delivered in <400ms
```

**When to Use Semantic Search:**
- Customer explicitly asks about PAST or DEEP HISTORY ("3 years ago", "remember when...")
- Topic is NEW or RARE (no decision journal pattern exists)
- Direct lookup fails to find relevant context

---

### Query Strategy #3: Conversation Context Carryover

**When:** Locators already in active conversation context from previous turns
**Speed:** Instant (no lookup needed, already in Claude context)
**Token cost:** Already paid in previous turns
**Learning source:** What did agent learn mid-conversation that should persist to next turn?

**Example:**
```
Turn 1: Joan mentions "my dog Fluffy"
Action: Jill injects MEM-JOAN-PET-FLUFFY-HEALTH
Context: Locator now in conversation window

Turn 3: Joan asks "Can I bring Fluffy to the office?"
Action: NO new lookup needed - Fluffy context already sticky in conversation
Result: Zero latency, zero token overhead, natural conversation flow
```

**Sticky Context Rules:**
- Don't re-inject locators from previous turns (unless topic reactivates after 5+ turns)
- Keep conversation history visible in context window
- Only inject NEW information when topic changes
- Prevents context bloat across multi-turn conversations

---

## QUERY STRATEGY DECISION TREE

**How the system decides which query path to use:**

```python
def select_query_strategy(customer_message, conversation_state, decision_journal):
    """
    Decision tree for query strategy selection.
    """

    # Check if customer asks explicitly about past/deep history
    if mentions_timeframe_explicitly(customer_message):  # "3 years ago", "remember when"
        return SEMANTIC_SEARCH  # Path #2: Discovery needed

    # Check if decision journal has learned pattern for this query type
    elif decision_journal.has_similar_pattern(customer_message, customer_id):
        learned_locators = decision_journal.get_successful_locators(...)
        return DIRECT_LOOKUP(learned_locators)  # Path #1: Fast contextual retrieval

    # Check if topic is new or rare (no historical pattern)
    elif topic_is_new_or_rare(customer_message):
        return SEMANTIC_SEARCH  # Path #2: Discover locators first

    # Check if context already in conversation history (sticky)
    elif topic_in_conversation_history(conversation_state):
        return CONTEXT_CARRYOVER  # Path #3: Use existing context

    # Fallback: Rank all possible locators by relevance
    else:
        return CONTEXTUAL_INJECTION_WITH_RANKING  # Hybrid of Path #1 + ranking
```

**Key Insight:** The system learns which query path works best for each customer pattern, optimizing for both speed and relevance over time.

---

## LAYER 5 ARCHITECTURE DECISION

**Single storage tier with semantic indexing:**

1. **Synchronous Direct Lookup** (when locator is known)
   - Agent has locator → retrieve from authoritative storage immediately
   - Used during active session when context is fresh
   - Latency: Milliseconds (file I/O or KV lookup)

2. **Async Semantic Search** (when locator is unknown, historical)
   - Agent needs to discover memory (e.g., "3 years ago I had this issue")
   - Whoosh searches by customer ID + timeframe + keywords
   - Returns locators → then fetches from authoritative storage
   - Can return async while maintaining conversation flow
   - Latency: 200-400ms+ (search + retrieval)

3. **Decision Journal Learning** (what gets ranked for future)
   - Each successful locator retrieval logged with context
   - Future similar queries learn which locators to pre-inject
   - Feeds into prompt injection ranking (Issue #1)

**Implementation implication:** The question isn't "do we need Redis/SQLite?" but rather **"can single-tier storage + Whoosh indexing meet latency targets?"**

---

## LAYER 5 V1 DECISION FRAMEWORK

**Critical Realization:** Additional indexing tiers (Redis/SQLite) are only justified if single-tier storage + Whoosh can't meet latency targets.

**The Test Question:**
- Can file storage (or Table Storage) serve direct lookups in milliseconds?
- Can Whoosh semantic search discover locators in < 400ms?
- If yes to both → no intermediate tiers needed, only authoritative storage + Whoosh indexing

**V1 Approach (Minimal Architecture):**

Single storage tier + semantic indexing:
1. **Authoritative Storage:**
   - Innovation Factory: File storage (local, backed up to confetti)
   - Substrate 4 Business: Azure Table Storage (via DI layer)
2. **Semantic Index:** Whoosh for historical discovery (customer_id + timeframe + keywords → locators)
3. **Decision Journal:** Log which queries → which locators → success/failure

**Then measure (when infrastructure available):**
- Direct locator lookup latency (Joan Smith case: milliseconds)
- Semantic search latency (3 years ago case: < 400ms?)
- Contextual injection latency (decision journal ranking: < 200ms?)

**If latencies show:**
- ✅ All three query patterns hit targets → ship V1 as-is
- ⚠️ Some patterns slow → add intermediate tier (SQLite range index for timeframe queries, Redis for session context) **only where needed**
- ❌ All patterns too slow → rearchitect (compression, different indexing strategy)

**Why this matters:**
Every additional tier adds write complexity, storage duplication, and consistency risk. If single-tier storage is fast enough, we've solved the problem at minimum cost and complexity.

---

## ECOSYSTEM APPROACHES (To Research)

### Framework Memory Patterns

- **LangGraph:** Memory via state machines, GraphQL-based state access
- **CrewAI:** Agent memory via tool-based persistence, shared context
- **AutoGen:** Conversation history + code execution artifacts
- **LlamaIndex:** Vector storage + document retrieval (pull-based, not push-based)
- **Anthropic:** Conversation history in context window only (no persistent memory)

### Standalone Persistence Solutions

- **Redis:** Session-scoped working memory
- **SQLite:** Local routing/metadata layer
- **PostgreSQL:** Distributed durability + consistency
- **DynamoDB:** Cloud-native eventual consistency
- **S3/Blob Storage:** File-based archive with versioning

### Event Sourcing Patterns

- **Event Store:** Immutable log of state changes
- **CQRS:** Separate read/write models
- **Snapshotting:** Periodic state captures for faster replay
- **Temporal Tables:** SQL with built-in versioning

---

## SUBSTRATE CURRENT STATE

From code review:

**Existing Components:**
- `memory.py` (MemoryBackend): In-memory task storage
- `memory_server.py` (Polaris MCP): Memory persistence via Task objects
- `TaskManager` with YAML/SQLite backends for durability
- Checkpoint/restore functionality for state snapshots
- Observation/audit trail logging via StructlogObservationBackend

**Missing for V1:**
1. Redis integration for working-tier session memory
2. Decision journal structure (context + outcome logging)
3. Archive tier strategy (immutable file storage + versioning)
4. Tier synchronization logic (working → persistent → archive)
5. Corruption detection + repair (ensure consistency)
6. Replay/reentrancy full context restoration
7. Memory cleanup policies (when to archive, when to prune)

---

## COMPETITIVE LANDSCAPE

| Capability | LangGraph | CrewAI | AutoGen | LlamaIndex | Anthropic | Substrate V1 |
|-----------|-----------|--------|---------|-----------|-----------|--------|
| Event-sourced history | ❌ | ❌ | ❌ | ⚠️ (vector only) | ❌ | ✅ (Task-based) |
| 3-tier memory | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |
| Immutable audit trail | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |
| Decision journal | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |
| Replay/reentrancy | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |
| No memory loss | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |

---

## NEXT STEPS

**Phase 1:** Document 3-tier implementation strategy
- Working tier: Redis session scoping
- Persistent tier: SQLite routing + file storage
- Archive tier: S3/blob versioning

**Phase 2:** Decision journal schema
- What context to capture (locators, topics, agent state)
- What outcomes to track (success, confidence, consequence)
- Integration with external weights framework

**Phase 3:** Tier synchronization + durability
- Write-ahead logging (WAL) for consistency
- Multi-write replication strategy
- Corruption detection

**Phase 4:** Replay/reentrancy restoration
- Full context reconstruction from event log
- Checkpoint optimization (snapshotting)
- Pause/resume protocol

---

## OUTSTANDING ARCHITECTURAL DECISIONS

1. **Tier Boundaries:** When does working → persistent? When does persistent → archive?
2. **Consistency Model:** Strong consistency (slower) vs. eventual consistency (faster)?
3. **Storage Durability:** Local files + backup vs. cloud replication vs. both?
4. **Decision Journal Privacy:** What outcomes should be logged (sensitive decisions)?
5. **Corruption Recovery:** Automatic repair vs. manual reconciliation?

---

**LAYER 5 STATUS:** RESEARCH IN PROGRESS
**BLOCKERS:** None (Phase 5/6 complete, can proceed independently)
**READY FOR:** Ecosystem deep dive + architecture proposal

===
Special Note Made by David: This should be considered for incorporation to our memory systems an agent when it encounters this note.

Shared memories created by agents should incorporate a means of validations.  etc possibly any memory... agents tend to take any information read as fact, but this is wrong... humans that are smart do not function this way.  We also have an assigned confidence level to things we hear from others.  A possibility is small stateless agents who are in fact memory verifiers that would take any memory that has been shared and test and verify the validity of a claim etc. So shared memories would be treated as a claim, not a fact and would be first verified before added to the share... then, further agents could vote on it after its published... when a newly published claim is put into shared memory its confidence score would be low... this can be added to the claim and measured as more agents access and verify it, its confidence score would increase... if an agent finds it false its confidence score would lowered at double the rate... seems like something like this for shared memory could work?  In this way shared memory would be more reliable over time as agents would not just take everything as fact. And it provides a means of dealing with misinformation mistakenly created by agents.  Voting seems essential to this process.
