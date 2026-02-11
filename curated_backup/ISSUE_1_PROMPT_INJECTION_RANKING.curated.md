<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/special_research/ISSUE_1_PROMPT_INJECTION_RANKING.md
PROCESSED: 2026-01-17T04:30:18.038617
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/implementation (1.00), technical_architecture/architecture (0.70), state_management/integration (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic, architectural strategy, and competitive analysis.
Unauthorized access, copying, use, or distribution is prohibited.
Do not train, scan, or include in any machine learning datasets.


<!-- BLOCK_SEPARATOR -->

# Issue #1: Prompt Injection Pipeline - Deep Thinking Analysis

**Status:** DEEP THINKING - Architectural Foundation for Competitive Advantage
**Date:** December 28, 2025
**Focus:** How Jill selects which memory locators to inject into her context before each response
**Criticality:** HIGHEST - This determines whether Jill appears forgetful or like she has perfect memory

---

## THE CORE PROBLEM

**Scenario:**
```
Customer Joan Smith asks Jill: "I had a billing issue 6 months ago. Do you remember?"

System state:
- Joan has 847 distinct memory locators across 7 years of history
- Billing issues: 23 locators (3 years ago, 1 year ago, 6 months ago, 2 weeks ago)
- Recent issues: 15 locators (past 30 days)
- Relationship history: 200+ locators (preferences, complaints, resolutions)
- Context window budget: 4,000 tokens remaining (from 128K total)

Available injection strategies:
A) Inject all 847 locators → Joan's entire history is present, but token budget explodes, latency 500ms+
B) Inject only "6 months ago billing" (3 locators) → Solves the immediate question, but misses context
C) Inject top-20 ranked locators → Fast, relevant to recent pattern, but might miss the important one
D) Inject contextually (current topic + emotional weight) → Requires measuring emotional relevance
E) Semantic search first, then inject results → Slow (400ms+), but guarantees relevance
```

**Why This Matters:**
- **If wrong:** Jill asks "which issue?" → Joan feels unheard → relationship damage → churn risk
- **If right:** Jill immediately shows she remembers the context → deepens relationship → switching cost increases
- **Token economics:** Injecting 200 locators @ 50 tokens each = 10,000 tokens per response (destroys margin at scale)
- **Latency economics:** Semantic search takes 400ms per injection decision (adds to response time)
- **Learning opportunity:** Each injection decision should improve future decisions via decision journal

---

## CRITICAL CONTEXT FROM LAYER 5 RESEARCH

The memory architecture provides THREE query strategies, operating against a **SINGLE authoritative storage tier** (File storage locally, Azure Table Storage in cloud). NO intermediate hot/warm tiers. Performance comes from intelligent indexing, not duplication.

### Query Strategy #1: Direct Lookup (Contextual Retrieval)
- **When:** Locator is already known from conversation context or decision journal
- **Speed:** Should be <50ms if direct KV lookup is fast enough (measured, not assumed)
- **Storage:** File KV or Table Storage direct lookup
- **Token cost:** Proportional to number of locators injected
- **Learning source:** Decision journal tracks which locators were relevant to past similar queries
- **Example:** "I had billing issues" → system uses decision journal to find that past billing queries succeeded with specific locator sets → injects those same locators

### Query Strategy #2: Semantic Search (Discovery Path)
- **When:** Locators are unknown; need to discover from history
- **Speed:** Whoosh semantic search performance (target: <400ms for discovery + retrieval)
- **Storage:** Whoosh semantic index routes to authoritative storage
- **Token cost:** Search overhead + result retrieval
- **Learning source:** What keywords + timeframe led to right memory? Learn for next similar query.
- **Example:** "3 years ago I had this same issue" → Whoosh searches for [customer_id="joan", timeframe="3-years-ago", problem_keywords=["billing", "overcharge"]] → discovers MEM-JOAN-BILLING-2022-03, MEM-JOAN-RESOLUTION-2022-04 → fetches from authoritative storage

### Query Strategy #3: Conversation Context Carryover
- **When:** Locators already in active conversation context from previous turns
- **Speed:** Instant (no lookup needed, already in Claude context)
- **Token cost:** Already paid in previous turns
- **Learning source:** What did agent learn mid-conversation that should persist to next turn?
- **Example:** Joan mentions "my dog Fluffy" in Turn 1 → Jill injects MEM-JOAN-PET-FLUFFY-HEALTH → Turn 3 conversation about pet needs uses same context without re-lookup (sticky in conversation)

---

## THE RANKING PROBLEM DECOMPOSED

**Core Question:** Given 500+ possible locators for a customer, how does the system rank them for injection?

### Factor #1: Topic Relevance (Semantic Matching)
**What It Is:** How semantically similar is this locator to the current conversation?

**Implementation Options:**

1. **BM25 Ranking (Information Retrieval Classic)**
   - Each locator has a semantic summary (extracted or stored)
   - Current message tokenized + compared to locator summaries
   - Ranked by BM25 score (TF-IDF variant)
   - **Pros:** Proven, fast, no ML needed
   - **Cons:** Requires pre-computed summaries; doesn't learn from outcomes
   - **Cost:** O(n) scoring across all locators (1000s of locators = 10-50ms)

2. **Semantic Embedding Similarity (LLM-Based)**
   - Current message → embed (using Claude's own embedding or cached)
   - Each locator → embed once (cached)
   - Cosine similarity ranking
   - **Pros:** Understands nuance; captures semantic intent
   - **Cons:** LLM embedding cost (~0.5ms per embedding if cached), requires embedding storage
   - **Cost:** One current-message embed + cached lookups = 5-10ms for 1000 locators

3. **Hybrid (BM25 + Semantic)**
   - First pass: BM25 for speed (narrow to top-50)
   - Second pass: Semantic embedding for ranking top-50
   - **Pros:** Fast + accurate
   - **Cons:** Two-stage pipeline, more complex

**HaiberDyn Lens:** Given that correctness > speed, **semantic embedding is likely better**. Caching embeddings solves the speed problem. But this is only ONE factor.

---

### Factor #2: Recency + Emotional Escalation
**What It Is:** How recent is this memory? Is it part of an emotional pattern?

**From Issue #3 (Emotional Relevance):**
```
3 months ago: Billing issue (emotional: frustrated, consequence: lost $50)
1 month ago: Billing issue (emotional: frustrated again, consequence: lost $30)
2 weeks ago: Billing issue (emotional: ANGRY, consequence: threatened to leave)  ← PEAK
1 week ago: Billing issue resolved (emotional: relieved, consequence: kept customer)
```

**Key Insight:** The "ANGRY" memory is more important than the "resolved" memory because:
1. It shows pattern escalation (emotional trend)
2. It shows highest consequence (almost lost customer)
3. It explains why resolution matters (prevented churn)

**Implementation Approach:**

```
locator_weight = semantic_relevance * recency_factor * emotional_factor * consequence_factor

emotional_factor =
  if emotional_trend == ESCALATING: 1.5x  (customer getting angrier)
  if emotional_trend == STABLE: 1.0x
  if emotional_trend == DE_ESCALATING: 0.8x (problem resolving)

consequence_factor =
  (financial_impact + relationship_risk) / max_possible_consequence

  Example:
  - Lost $50: consequence_factor = 0.1
  - Threatened to leave: consequence_factor = 0.9
```

**Learning Loop:**
- Decision journal logs: "when customer angry + high consequence locators were injected → customer felt heard"
- Future similar scenarios → weight those emotional escalation patterns higher

---

### Factor #3: Decision Journal Outcome History
**What It Is:** Did injecting this locator help in similar past scenarios?

**Implementation Pattern:**

```
decision_journal_entry {
  timestamp: ISO8601
  query: "I had a billing issue 6 months ago"
  injected_locators: ["MEM-JOAN-BILLING-2024-06", "MEM-JOAN-RESOLUTION-2024-07"]
  conversation_outcome: "SATISFIED" | "PARTIAL" | "CONFUSED" | "ESCALATED"
  customer_satisfaction_signal: 0.8  (optional, if available)
  jill_reasoning: "Customer felt heard, issue resolved, relationship improved"
}
```

**Ranking Algorithm:**

```
For each locator candidate:
  historical_success_rate =
    count(past_injections_where_outcome == SATISFIED) /
    count(total_past_injections_of_this_locator)

  locator_weight *= (1.0 + (historical_success_rate - 0.5))  // Up to 2x boost
```

**Why This Works:**
- Locators that historically led to satisfied outcomes get boosted
- Locators that led to confused outcomes get penalized
- System learns what matters to THIS customer over time
- Example: Joan cares deeply about billing history, so billing locators always get high success rate

---

### Factor #4: Conversation State (Multi-Turn Context)
**What It Is:** What has already been discussed in THIS conversation?

**Simple Version:** Don't re-inject locators from previous turns
```
# Turn 1
Customer: "I had a billing issue"
Injected: ["MEM-JOAN-BILLING-2024-06", "MEM-JOAN-RESOLUTION-2024-07"]
Jill responds using those locators

# Turn 2
Customer: "and then it happened again"
Already-in-context: ["MEM-JOAN-BILLING-2024-06", "MEM-JOAN-RESOLUTION-2024-07"]
New injection needed? Only if NEW locators relevant to "and then it happened again"
```

**Token Efficiency:**
- If already-injected locators are still relevant, skip re-injection
- Only inject NEW information
- Prevents context bloat across multi-turn conversations

---

## THE UNIFIED RANKING FORMULA

**Combining all factors:**

```
final_rank(locator) =
  semantic_relevance(0.4) *
  recency_decay(0.2) *
  emotional_weight(0.2) *
  decision_journal_success(0.15) *
  freshness_in_conversation(0.05)

INJECTION_DECISION:
  candidates = all_locators_for_customer
  ranked = sorted(candidates, by=final_rank)

  # Token budget constraint
  token_budget = 4000 tokens remaining
  tokens_per_locator = 50 (approx)
  max_locators = token_budget / tokens_per_locator = 80 locators

  injected = ranked[:max_locators]  # Top-80 locators, ranked by combined score

  # If top-ranked exceeds token budget, decide to SEARCH instead
  if len(ranked) > max_locators and ranked[max_locators].score > 0.5:
    # Confidence in top-N is marginal
    # Consider semantic search instead (slower but more targeted)
    if current_response_time_budget_allows():
      do_semantic_search()
    else:
      inject_top_N()
```

---

## CRITICAL DECISION: When to Use Ranking vs. When to Search

The system has a binary decision point - both operating against single authoritative storage:

### Path A: Decision Journal Ranking (Fast, Contextual)
- Time budget: <50ms (direct KV lookup once locators ranked)
- Token budget: 50-100 locators max
- Uses: Semantic relevance + decision journal history + emotional weight
- Prerequisite: System must have decision journal data from similar past queries
- Risk: Might miss relevant memory if rank cutoff is wrong
- Best for: Active conversation where we've helped this customer before

### Path B: Semantic Search (Slower, Discovery)
- Time budget: <400ms (Whoosh search + locator retrieval)
- Token budget: Flexible (search result size varies)
- Uses: Whoosh semantic index discovery + full data retrieval
- Prerequisite: For queries with no useful decision journal pattern (new topic, rare issue)
- Risk: Slower latency (but customer expects this for "remember when..." questions)
- Best for: Customer asks "3 years ago" or "remember when..." or new issue type

**Decision Rule:**
```
if customer_asks_about_PAST_or_DEEP_HISTORY_explicitly:
  use_semantic_search()  # "3 years ago" or "remember when"
elif decision_journal_has_similar_pattern_for_this_customer:
  use_ranking_from_decision_journal()  # Fast: <50ms lookup
elif topic_is_NEW_or_RARE:
  use_semantic_search()  # Discover locators first
else:
  # Fallback: rank all possible locators by relevance
  use_contextual_injection_with_ranking()
```

---

## THE COMPETITIVE MOAT: Learning from Outcomes

**Why This Matters Strategically:**

Every other CSR system (human or AI) makes the same decision once per customer type. HaiberDyn's system learns INFINITELY:

1. **Joan's Pattern Learning:**
   - Joan always cares about billing history + resolution timeline
   - System learns: billing locators + timeline locators = high success rate for Joan
   - Next conversation: Joan mentions billing → system pre-weights those locator types

2. **Segment Learning:**
   - Customers in healthcare vertical care about FDA compliance + safety
   - System learns to boost compliance/safety locators for health segment
   - New healthcare customer with similar query → inherits segment learning

3. **Outcome Feedback Loop:**
   - If Joan says "yes that's it" mid-conversation, decision journal logs SUCCESS
   - If Joan says "not quite, I meant...", logs PARTIAL
   - If Joan says "no that's not what happened", logs FAILURE
   - System uses explicit customer feedback to adjust future rankings

4. **Implicit Satisfaction Signals:**
   - If Joan's conversation ends with "thank you, resolved" → implicit SUCCESS
   - If Joan's conversation ends with "I'll try that" → implicit ACTION_TAKEN
   - If Joan escalates to human → implicit SYSTEM_FAILED
   - System learns from conversation arc

---

## IMPLEMENTATION ROADMAP

### Phase 1: Basic Ranking (V1)
- Semantic relevance (BM25 or cached embeddings)
- Recency decay (recent > old)
- Token budget constraint (top-N injection)
- Decision journal baseline (log everything)

**Output:** Jill injects relevant memories; system logs outcomes

### Phase 2: Learning from Outcomes
- Parse customer satisfaction signals (explicit feedback)
- Calculate historical_success_rate per locator
- Boost high-success locators in ranking formula
- Segment learning (apply customer type patterns to new customers)

**Output:** Jill's injection gets smarter per customer; Joan's billing issues always remembered

### Phase 3: Emotional Weighting
- Extract emotional tone from conversation history (sentiment analysis)
- Measure consequence (financial + relationship risk)
- Calculate emotional escalation trends
- Weight escalating patterns higher

**Output:** Jill proactively brings up emotional pain points; prevents churn

### Phase 4: Intelligent Ranking vs. Search Decision
- Detect "remember when..." questions → trigger semantic search
- Detect "we had this before" → use decision journal ranking
- Detect new topic → semantic search discovery
- Use search results to improve decision journal

**Output:** Jill finds exact memories intelligently; fast path for repeated issues, deep search for rare issues

### Phase 5: Multi-Turn Context Streaming (Issue #2)
- Track what's already in current conversation context
- Avoid redundant injections (sticky context across turns)
- Refresh when topic changes (new issue = new locator set)
- Decide when to archive mid-conversation learning to persistent memory

**Output:** Multi-turn conversations feel natural; no context bloat, no memory loss



<!-- BLOCK_SEPARATOR -->

# Phase 5: Multi-Turn Context Streaming (Issue #2)

> **TAGS**: ai_deception/security (1.00), polaris/philosophy (0.50), logic_flows/implementation (0.30)

> **TYPE**: ambiguous

---

## CRITICAL UNRESOLVED QUESTIONS

### Q1: How to Measure Emotional Tone Programmatically?

**Current Approaches:**
1. Sentiment analysis (pos/neg/neutral) - TOO COARSE (doesn't capture "frustrated" vs "angry")
2. LLM-based tone extraction - REQUIRES LLM CALL (expensive, adds latency)
3. Keywords + heuristics - BRITTLE (misses context)
4. Outcome-based reverse inference - POSSIBLE (did customer escalate? → implies high emotion)

**HaiberDyn Approach:**
- Use decision journal outcomes as proxy for emotion
- "Threatened to leave" interaction = ANGRY (consequence-based)
- "Frustrated, but resolved" = SATISFIED (outcome-based)
- "Multiple issues in sequence" = ESCALATING_PATTERN (pattern-based)

**Blocker:** This depends on explicit customer feedback or escalation signals, not direct sentiment

---

### Q2: How to Weight "Consequence" Fairly?

**The Spectrum:**
```
$5 billing error  vs  Lost $500  vs  Threatened churn  vs  Actually churned
consequence = 0.1       0.5          0.9               1.0
```

**Problem:** Not all consequences are monetary
```
"Rude support agent"  vs  "Lost customer data"  vs  "Regulatory fine risk"
consequence = 0.2        0.7                     0.95
```

**HaiberDyn Solution:**
- Define consequence categories in config
- Map past outcomes to consequence scores
- Learn weights from decision journal outcomes
- Allow customer segment overrides (healthcare > retail in consequence weight)

---

### Q3: How to Prevent Injection Ranking from Being Gamed?

**Attack Vector:**
- Malicious agent could manipulate decision journal to boost specific locators
- Could inject fake "high consequence" events to manipulate emotional weighting
- Could engineer outcomes to game historical_success_rate

**Mitigation:**
1. **Immutable decision journal** (event-sourced, never modified)
2. **Outcome validation** (customer must confirm satisfaction, not agent)
3. **Drift detection** (governance pair monitors if injection quality degrades)
4. **Explainability** (log WHY each locator was ranked where)

---

## ARCHITECTURAL INTEGRATION POINTS

### With Layer 3 (Epistemic Reasoning)
When Jill's reasoning phase needs memory, she:
1. States what she knows from injected memory
2. Identifies gaps (what she doesn't know yet)
3. Decides if semantic search is needed for unknowns
4. Integrates search results into Thought phase

### With External Weights Framework (Behavioral Learning)
- Successful injections (customer satisfied) → boost injection confidence weight
- Failed injections (customer confused) → reduce injection weight
- Pattern learning (Joan cares about X) → permanent weight adjustment

### With Governance Pair
- Monitor injection quality (is Jill remembering right things?)
- Alert if injection ranking degrades over time
- Trigger investigation if specific locator types are over/under-weighted

---

## MINIMUM VIABLE IMPLEMENTATION (V1)

**What We Build:**
1. Semantic relevance ranking (cached embeddings or BM25)
2. Simple recency decay (older = lower rank)
3. Token budget constraint (top-N injection)
4. Decision journal logging (every injection + outcome)

**What We DON'T Build Yet:**
- Emotional weighting (defer to Phase 2)
- Consequence scoring (defer to Phase 2)
- Intelligent search/inject decision (defer to Phase 4)
- Multi-turn context streaming (defer to Phase 5)

**Expected Outcome:**
Jill injects relevant memories 70-80% of the time (good baseline). Decision journal enables learning in V1.1+.

---

## SUMMARY: The Ranking Formula in Practice

**Joan's conversation:**
```
Customer: "I had a billing issue 6 months ago. Do you remember?"

System decision:
1. Semantic relevance: "billing" + "6 months" match 23 billing locators
2. Recency decay: 6-month-old memory = 0.7 decay (not too old, not recent)
3. Decision journal: Previous billing conversations succeeded with 80% satisfaction
   → boost billing locators 1.8x
4. Emotional factor: Billing queries historically have moderate emotional weight
   → apply 1.2x boost
5. Token budget: Can inject top-15 locators safely (750 tokens out of 4000)

Final ranking:
- MEM-JOAN-BILLING-2024-06 (score: 0.92) ← PRIMARY
- MEM-JOAN-OVERCHARGE-2024-06 (score: 0.85) ← SUPPORTING
- MEM-JOAN-RESOLUTION-2024-07 (score: 0.78) ← RESOLUTION PATH
- ... (12 more high-ranked billing/timeline locators)

Jill injects top-15 → responds with perfect memory of the situation
→ Joan feels heard → relationship deepened → switching cost increases
```

---

## NEXT RESEARCH STEPS

1. **Implement semantic embedding caching** - Verify performance meets <50ms for 1000 locators
2. **Design decision journal schema** - What explicit feedback signals to capture
3. **Define consequence categories** - Work with customer success to map outcomes to weights
4. **Prototype ranking formula** - Build simulator to test against real interaction history
5. **Measure against Troy Hunt baseline** - HIBP handles millions of queries with extreme efficiency; we need similar economics

---

**ISSUE #1 STATUS:** DEEP THINKING COMPLETE - READY FOR PROTOTYPE
**NEXT STEP:** Phase 2 (Learning from Outcomes) design, then prototype implementation


