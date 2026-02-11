<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/special_research/ISSUE_2_MULTI_TURN_CONTEXT_STREAMING.md
PROCESSED: 2026-01-17T04:30:18.038820
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: logic_flows/implementation (1.00), state_management/governance (0.70), ai_compatibility/philosophy (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic, architectural strategy, and competitive analysis.
Unauthorized access, copying, use, or distribution is prohibited.
Do not train, scan, or include in any machine learning datasets.


<!-- BLOCK_SEPARATOR -->

# Issue #2: Multi-Turn Context Streaming - Deep Thinking Analysis

**Status:** DEEP THINKING - Managing Memory Flow Through Conversations
**Date:** December 28, 2025
**Focus:** How memory persists and flows through multi-turn conversations without bloating token budget
**Criticality:** HIGH - The difference between natural conversations and disjointed ones

---

## THE CORE PROBLEM

**Scenario:**
```
Turn 1: Customer Joan: "I had a billing issue 6 months ago"
        → System injects: MEM-JOAN-BILLING-2024-06, MEM-JOAN-RESOLUTION-2024-07
        → Jill responds: "Yes, I remember the overcharge in June. You got refunded in July."
        → Context so far: 2 memory locators + 1 user message + 1 assistant response

Turn 2: Joan: "and then my dog got sick, which stressed me out"
        → Should system inject MEM-JOAN-PET-FLUFFY-HEALTH?
        → Is that already in context from Turn 1?
        → If we inject new memories, context grows: +2 locators
        → If we don't inject, how does Jill know about the dog?

Turn 3: Joan: "Can you help me figure out what happened with my account?"
        → Now Jill needs BOTH billing context (from Turn 1) + pet/stress context (from Turn 2)
        → But context window is finite (128K tokens for Claude, not infinite)
        → If we've injected cumulatively: billing (2) + pet (2) + account info (2) = 6 locators so far
        → What if Joan has 20 different issues to discuss? Context explodes.

Turn 10 (hypothetically): Joan: "Remember when I was so angry about billing?"
         → Context window is now 100K tokens deep
         → Original billing injections from Turn 1 are pushed to the end (less visible)
         → Jill's recency bias might miss the early conversation context
```

**Why This Matters:**
- **If context grows unbounded:** Token costs explode, latency increases, model quality degrades (context too long)
- **If context shrinks too much:** Jill forgets earlier conversation (breaks relationship, appears disjointed)
- **If context is managed wrong:** Early conversation context might be less visible than recent context (recency bias)
- **Token economics:** Each injected locator = ~50 tokens. 100 turns × 3 new locators/turn = 15,000 tokens just for memory injection

---

## THE DECISION SPACE: Context Management Strategies

### Strategy A: Re-Inject Every Turn (Maximum Freshness)
```
Turn 1: Context = [billing locators] + conversation
Turn 2: Context = [billing locators] + Turn 1 context + [pet locators] + Turn 2 user message
Turn 3: Context = [billing locators] + [pet locators] + Turn 1-2 context + [account locators] + Turn 3 message
```

**Pros:**
- Jill always has fresh context for every issue mentioned so far
- Explicit and transparent (each turn shows what Jill knows)

**Cons:**
- Context grows linearly with turns
- If Joan asks 20 questions over 20 turns, context = 20 × (original context size)
- Redundant injection (billing context injected every turn, even if not mentioned)
- Token cost becomes prohibitive at scale

**When This Works:**
- Short conversations (5-10 turns max)
- Single topic (all billing, all pet issues)
- Budget conversations (customer service chatbots)

---

### Strategy B: Sticky Context (No Re-Injection)
```
Turn 1: Context = [billing locators] + conversation
Turn 2: Context = [billing locators] + Turn 1 context + Turn 2 user message
        (billing locators NOT re-injected, already in context above)
Turn 3: Context = [billing locators] + Turn 1-2 context + Turn 3 message
        (billing locators still available, in conversation history)
```

**Pros:**
- Token-efficient (don't re-inject)
- Context size grows by turn, not by turn × locators
- Billing context remains available via conversation history

**Cons:**
- If conversation is very long, original billing injection gets pushed to end of context (recency bias)
- Jill must rely on conversation history to recall, not explicit injection
- If topic changes (billing → pets → account), no automatic context refresh

**When This Works:**
- Long conversations (20+ turns) on coherent topic
- Context window is large enough to keep history visible
- Jill's attention mechanism is strong (modern LLMs have this)

---

### Strategy C: Selective Re-Injection (Topic-Aware)
```
Turn 1: Context = [billing locators] + conversation
Turn 2: Joan mentions "dog" → Detect TOPIC CHANGE
        → Inject: [billing locators] (still active) + [pet locators] (new)
        → Context = [billing + pet locators] + Turn 1 conversation + Turn 2 message
Turn 3: Joan asks about "account"
        → Detect NEW topic: ACCOUNT
        → Inject: [billing locators] + [account locators]
        → Drop: [pet locators] (not currently relevant)
        → Context = [billing + account locators] + Turn 1-2 conversation + Turn 3 message
Turn 4: Joan says "and Fluffy is still having issues"
        → Detect TOPIC REACTIVATION: pet
        → Inject: [pet locators] back in
```

**Pros:**
- Adaptive (injects based on current topic)
- Token-efficient (only inject relevant locators for current topic)
- Context stays manageable even in long conversations

**Cons:**
- Requires topic detection (expensive NLP call, or heuristic pattern matching)
- Context management becomes stateful (track which topics are active)
- Risk: If customer mentions billing again after 5 turns, it's back in history, but might be less visible

**When This Works:**
- Multi-topic conversations with clear topic boundaries
- Budget allows for NLP-based topic detection (~10ms overhead per turn)
- Conversation management is explicitly designed around topics

---

### Strategy D: Hierarchical Summarization (Compress Old Context)
```
Turns 1-5: Context = [billing locators] + conversation (actual turns)
           Token count: 2000 tokens

Turn 6: TRIGGER: "context size > 50K tokens"
        → Summarize Turns 1-5 into a single "summary message"
        → Archive individual turns to persistent memory
        → New context = [billing locators] + [SUMMARY: "Customer had billing issue in June..."] + Turn 6

Turns 7-10: Continue conversation
            Context = [billing locators] + [summary] + Turn 6-10 (actual turns)
```

**Pros:**
- Keeps context bounded (constant size after compression)
- Preserves learning (summary captures important details)
- Long conversations become feasible (100+ turns)

**Cons:**
- Summarization is lossy (might lose important details)
- Requires LLM summarization call (expensive)
- Compressed summary needs to be searchable for re-injection

**When This Works:**
- Very long conversations (50+ turns)
- Budget allows for LLM summarization overhead
- Loss of some detail is acceptable

---

## LAYER 5 CONTEXT: Single Storage, Multiple Retrieval Patterns

The storage architecture is single authoritative source (File KV or Table Storage). Multi-turn context flow uses:

1. **Conversation Context (Sticky in Claude's window)**
   - Turns 1-N conversation history
   - Always available via conversation history
   - No additional storage cost

2. **Decision Journal (Persistent, Async)**
   - Each turn logs: topic, locators_injected, outcome, emotional_signals
   - Available for future conversation context selection
   - Enables learning (next similar conversation uses learned context pattern)

3. **Authoritative Storage (Single Source)**
   - New information learned during conversation (customer mentions pet allergy)
   - Must be archived to persistent memory at end of turn OR end of conversation
   - Available for future conversations

---

## RECOMMENDED APPROACH: Hybrid Strategy (C + D)

**Combine topic-aware selective re-injection WITH async summarization:**

```
Turn 1: Customer: "I had a billing issue 6 months ago"
        System action: Inject [billing locators]
        Context size: 500 tokens

Turn 2: Customer: "and my dog got sick"
        System action: Detect TOPIC CHANGE (billing → pet)
                      Inject [pet locators]
        Context size: 1,000 tokens

Turn 3: Customer: "Can you help with account question?"
        System action: Detect TOPIC CHANGE (billing+pet → account)
                      Current topics: billing (from Turn 1), pet (from Turn 2), account (new)
                      Decision: Keep billing (active thread), drop pet (not currently relevant)
                      Inject [account locators]
        Context size: 1,200 tokens

Turn 4: Customer: "Yeah, fix the billing issue"
        System action: Topic already active (billing)
                      No new injection (billing already injected in Turn 1, sticky in history)
        Context size: 1,300 tokens

Turn 5-10: Continue conversation
          Topics: billing, account, occasional pet mentions
          Context management: NO NEW INJECTIONS for active topics
          Context size: Grows only with conversation turns, not locator multiplier

Turn 15: TRIGGER: "context approaching 50K tokens"
         System action: ASYNC (doesn't block response)
                       Summarize Turns 1-10 into summary message
                       Archive summary to persistent memory
                       Keep Turns 11-15 as active context
         New context: [summary of 1-10] + [Turns 11-15]
         Context size: Back to ~5K tokens
```

**Why This Works:**
- **Topic awareness** prevents redundant injection (billing not re-injected unless customer brings it up again)
- **Sticky context** means earlier conversation is available via history (don't lose context)
- **Async summarization** keeps context bounded for very long conversations
- **Decision journal logging** enables learning (next customer with similar pattern uses learned context)
- **Single storage tier** means no duplication (summary references same authoritative memory)

---

## IMPLEMENTATION DETAILS: Topic Detection

**Simple Heuristic Pattern Matching** (No NLP call needed):
```python
def detect_topic_from_message(message: str, previous_topics: Set[str]) -> Set[str]:
    """Detect topics from customer message using keyword matching."""

    new_topics = set()

    # Billing keywords
    if any(kw in message.lower() for kw in ["billing", "charge", "payment", "overcharge", "refund"]):
        new_topics.add("BILLING")

    # Pet/Family keywords
    if any(kw in message.lower() for kw in ["dog", "cat", "pet", "fluffy", "family", "kid", "child"]):
        new_topics.add("PERSONAL_FAMILY")

    # Account/Access keywords
    if any(kw in message.lower() for kw in ["account", "password", "login", "access", "username"]):
        new_topics.add("ACCOUNT")

    # Service/Technical keywords
    if any(kw in message.lower() for kw in ["bug", "error", "broken", "not working", "technical"]):
        new_topics.add("TECHNICAL")

    # Topic reactivation: if previous topic is mentioned again
    for prev_topic in previous_topics:
        if prev_topic == "BILLING" and "billing" in message.lower():
            new_topics.add("BILLING")  # Reactivate
        # ... similar for other topics

    return new_topics
```

**Cost:** <1ms per message (simple string matching)

**Advantage:** No LLM call needed, reliable for standard topics

**Limitation:** Won't detect subtle topic shifts ("this reminds me of..." style)

---

## LOCATOR INJECTION RULES BY TOPIC STATE

```python
def should_inject_locators_for_topic(topic: str, active_topics: Set[str],
                                      last_injected_turn: Dict[str, int],
                                      current_turn: int) -> bool:
    """Determine if we should inject locators for a topic this turn."""

    # Rule 1: Topic is new
    if topic not in active_topics:
        return True  # Inject for new topic

    # Rule 2: Topic was active but deprioritized (not mentioned for 5+ turns)
    if topic in active_topics:
        turns_since_mentioned = current_turn - last_injected_turn.get(topic, -10)
        if turns_since_mentioned > 5:
            return True  # Re-inject for topic that's been dormant

    # Rule 3: Topic is active but already in context
    # (conversation history contains recent reference)
    if topic in active_topics:
        turns_since_mentioned = current_turn - last_injected_turn.get(topic, 0)
        if turns_since_mentioned < 5:
            return False  # Don't re-inject, already in conversation history

    return False  # Default: don't inject
```

---

## DECISION JOURNAL CHANGES: Multi-Turn Awareness

Each turn logs:
```python
multi_turn_context_log {
  timestamp: ISO8601
  conversation_id: string
  turn_number: integer
  customer_message: string

  # Topics detected this turn
  topics_active: Set[str]  # e.g., {"BILLING", "ACCOUNT"}
  topics_new: Set[str]     # e.g., {"ACCOUNT"}

  # Locators injected
  injected_locators: List[string]
  locators_per_topic: Dict[str, List[string]]  # e.g., {"BILLING": ["MEM-JOAN-BILLING-06"], ...}

  # Context management
  context_size_tokens_before: integer
  context_size_tokens_after: integer

  # Outcomes
  jill_response_quality: float (0.0-1.0)  # Did Jill use the injected context well?
  customer_satisfaction: float (0.0-1.0)  # Did customer feel heard?
  topic_continuity: float (0.0-1.0)       # Did Jill track topic correctly?

  # Learning signals
  was_context_sufficient: boolean  # Did Jill have what she needed?
  missing_context_signals: List[str]  # What should have been injected?
}
```

**Learning from Multi-Turn Logs:**
- "For BILLING topic + ACCOUNT topic combination, what's the optimal locator set?"
- "How many turns should a topic remain active before re-injection?"
- "What causes context confusion (misremembering earlier turns)?"

---

## CONTEXT PRESERVATION GUARANTEES

**What Jill Will Always Know:**
1. Everything in the current conversation history (Turns 1-N)
2. All injected locators from current conversation (if still in context window)
3. If context was summarized: the summary + recent turns

**What Jill Will Lose (Intentionally):**
1. Exact wording of very old turns (Turn 1, if it's Turn 50 now)
2. Non-critical details in summarized sections
3. Original memory locators (but summary preserves the key facts)

**What Jill Will NOT Lose:**
1. Core facts (billing issue, resolution, pet name)
2. Emotional context (customer was angry, is now relieved)
3. Relationship continuity (knows it's Joan, knows history)

---

## COMPARISON TO COMPETITORS

| Approach | LangGraph | CrewAI | AutoGen | LlamaIndex | Claude (Anthropic) | Substrate V1 |
|----------|-----------|--------|---------|-----------|-------------------|-----------|
| Multi-turn context management | ⚠️ (state graphs, manual) | ⚠️ (agent memory objects) | ❌ (no explicit management) | ⚠️ (vector store queries) | ✅ (conversation history) | ✅ (topic-aware + decision journal) |
| Context bloat prevention | ⚠️ (graph pruning) | ❌ (memory grows) | ❌ (grows unbounded) | ✅ (vector search limits) | ✅ (conversation window) | ✅ (selective re-injection + async summarization) |
| Learning from context decisions | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (decision journal per turn) |
| Topic-aware context | ❌ | ❌ | ❌ | ⚠️ (semantic search only) | ❌ | ✅ (heuristic + semantic) |
| Conversation continuity across turns | ✅ (graph state) | ✅ (object persistence) | ⚠️ (subprocess state) | ⚠️ (vector retrieval) | ✅ (conversation history) | ✅ (combined: history + injection + journal) |



<!-- BLOCK_SEPARATOR -->

# COMPARISON TO COMPETITORS

> **TAGS**: logic_flows/implementation (1.00), operations/deployment (0.70), natural_assistant/testing (0.30)

> **TYPE**: detail

---

## RISKS AND MITIGATIONS

### Risk 1: Context Window Exhaustion (Even with Selective Re-Injection)
**If Joan talks for 100 turns, even with selective injection, context grows.**

**Mitigation:**
- Implement async hierarchical summarization at 60K tokens
- Summarization happens in background; doesn't block response
- Summary + last 20 turns stay in context; older turns archived

### Risk 2: Recency Bias (LLM Pays More Attention to Recent Context)
**If billing context is injected in Turn 1, by Turn 20 it might be less visible.**

**Mitigation:**
- Re-inject billing locators if customer mentions billing again (topic reactivation)
- Use decision journal to ensure critical context is NOT forgotten
- Periodically refresh important early-context topics

### Risk 3: Topic Detection Failure
**Heuristic pattern matching misses: "This reminds me of when my dog was sick..."**

**Mitigation:**
- Heuristic detects "dog" → injects pet locators
- If heuristic fails, customer can explicitly ask ("Do you remember about...?")
- Decision journal tracks failures, enables improvement
- Use semantic similarity as backup (expensive, but available)

### Risk 4: Mid-Conversation Learning Persistence
**Joan learns something in Turn 3. When does it persist to authoritative memory?**

**Mitigation:**
- Option A: Persist at end of turn (if conversation is asynchronous)
- Option B: Persist at end of conversation (if conversation is synchronous)
- Option C: Async background persistence (logs to decision journal immediately, syncs to storage later)
- Recommendation: **Option A** (end of turn) ensures no data loss if system crashes

---

## MINIMUM VIABLE IMPLEMENTATION (V1)

**What We Build:**
1. Sticky context (no re-injection of active topics)
2. Simple topic detection (keyword heuristics)
3. Decision journal logging per turn (what topics, what locators, what outcome)
4. Conversation history tracking (which turns discuss which topics)

**What We DON'T Build Yet:**
- Async hierarchical summarization (defer to Phase 2, when conversation length becomes problem)
- Semantic topic detection backup (defer to Phase 3)
- Automatic context refresh based on topic reactivation (can be added with simple heuristic)
- Multi-conversation context learning (defer to Phase 3, when multi-conversation patterns emerge)

**Expected Outcome:**
Jill handles 10-20 turn conversations naturally, with proper context tracking via decision journal. Logs everything needed for Phase 2 learning.

---

## NEXT RESEARCH STEPS

1. **Design decision_journal schema** - Extend to include multi-turn awareness
2. **Build topic detection heuristics** - Keyword lists per customer segment
3. **Test context window growth** - Measure actual token growth over 20 turn conversation
4. **Prototype sticky context** - Verify that "don't re-inject" strategy works
5. **Prototype summarization** - Build async summary pipeline (ready for V1.1)

---

## CRITICAL QUESTIONS REMAINING

1. **Should Jill explicitly acknowledge what she's tracking?**
   - E.g., "I'm tracking: billing (Turn 1), pet health (Turn 2), account issue (Turn 3). What's most important?"
   - Increases transparency but might feel mechanical

2. **When should mid-conversation learning persist?**
   - If Joan mentions new detail about Fluffy in Turn 5, should it immediately update MEM-JOAN-PET-FLUFFY?
   - Or only at end of conversation?

3. **How to handle topic divergence?**
   - Joan: "Speaking of which, my sister had the same billing issue"
   - Is this topic: BILLING or PERSONAL_FAMILY?
   - How to inject context for both simultaneously?

4. **Should we compress context during conversation or only after?**
   - Compressing during (at 50K tokens) might lose important recent context
   - Compressing after (at conversation end) is cleaner but requires memory

These will be addressed as we move into Phase 2 implementation.

---

**ISSUE #2 STATUS:** DEEP THINKING COMPLETE - READY FOR PROTOTYPE
**NEXT STEP:** Design decision_journal schema with multi-turn awareness, then prototype sticky context implementation


