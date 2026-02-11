<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/INTELLIGENT_MEMORY_SPEC.md
PROCESSED: 2026-01-17T04:30:17.418879
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/implementation (1.00), logic_flows/requirements (0.80), tools/deployment (0.70)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Intelligent Memory Extraction Specification

## Problem Statement

Current AUTO_STORE implementation:
- Stores raw user messages: `"What is your name?"`
- Doesn't extract facts: Missing `"name: Echo"`
- Poor search recall: Queries don't match stored content
- Unnatural UX: Requires mnemonics or `/store` commands

**User Requirement**: Memory should work like human long-term memory - automatically determining what's important without manual intervention.

## Solution: Multi-Stage Memory Processing

### Stage 1: Conversation Analysis (Inlet)
**What to extract**:
- Facts and assertions ("My name is David", "I work at X")
- Preferences ("I prefer Python", "I like dark mode")
- Important events ("Started project Y today")
- Relationships ("Sarah is my manager")
- Goals and intentions ("Want to build X")

**What to ignore**:
- Greetings and pleasantries
- Generic questions without context
- Trivial chitchat
- Meta-conversation ("Can you help me?")

### Stage 2: Fact Extraction (Outlet)
**After model responds**, extract facts from:
- User message + Model response as a pair
- Look for Q&A patterns: "What is X?" → "X is Y" = Store "X: Y"
- Self-identification from model: "I am Echo" = Store "assistant_name: Echo"
- Confirmed information exchanges

### Stage 3: Importance Scoring
Score memories based on:
- **Specificity**: Names, numbers, dates (HIGH)
- **Repetition**: Mentioned multiple times (HIGH)
- **Emotional weight**: Strong language, emphasis (MEDIUM)
- **Temporal markers**: "always", "never", "remember" (HIGH)
- **Context clues**: "important", "critical", "don't forget" (HIGH)

### Stage 4: Memory Structure
Store as structured data:
```json
{
  "type": "fact|preference|event|relationship",
  "subject": "David",
  "predicate": "works_at",
  "object": "HaiberDyn",
  "confidence": 0.95,
  "context": "Mentioned during project discussion",
  "timestamp": "2025-12-15T19:30:00Z"
}
```

## Implementation Approaches

### Approach A: LLM-Based Extraction (Recommended)
Use a small, fast model to:
1. Analyze conversation turn
2. Extract factual statements
3. Rate importance (0-10)
4. Generate memory keys

**Prompt template**:
```
Analyze this conversation and extract important facts to remember:

User: "My name is David and I'm working on Echo Memory"
Assistant: "Nice to meet you David! Echo Memory sounds interesting."

Extract format:
- user_name: David
- current_project: Echo Memory
- importance: 8/10
```

### Approach B: Rule-Based Pattern Matching
Use regex/NLP patterns:
- `"My name is (.*)"` → Extract name
- `"I (like|prefer|want) (.*)"` → Extract preference
- `"Remember (.*)"` → High importance signal

### Approach C: Hybrid (Best)
- Pattern matching for common facts (fast)
- LLM for complex extraction (accurate)
- Importance scoring combines both

## Filter Modifications Needed

### Current AUTO_STORE
```python
async def inlet(self, body: dict, user: Optional[dict] = None) -> dict:
    # ... search memories ...
    
    # Simple store
    if self.valves.AUTO_STORE:
        self.store_memory(f"conversation_{timestamp}", user_message)
```

### Proposed INTELLIGENT_STORE
```python
async def outlet(self, body: dict, user: Optional[dict] = None) -> dict:
    """Process after model response to extract facts"""
    
    if not self.valves.ENABLE_INTELLIGENT_MEMORY:
        return body
    
    messages = body.get("messages", [])
    user_msg = get_last_user_message(messages)
    assistant_msg = get_last_assistant_message(messages)
    
    # Extract facts from conversation pair
    facts = self.extract_facts(user_msg, assistant_msg)
    
    for fact in facts:
        if fact["importance"] >= self.valves.MEMORY_THRESHOLD:
            key = self.generate_memory_key(fact)
            value = self.format_memory_value(fact)
            self.store_memory(key, value)
    
    return body

def extract_facts(self, user_msg: str, assistant_msg: str) -> List[dict]:
    """Extract factual information using patterns or LLM"""
    facts = []
    
    # Pattern-based extraction
    facts.extend(self.pattern_extract(user_msg))
    
    # Context-aware extraction
    if self.contains_memory_trigger(user_msg):
        facts.extend(self.llm_extract(user_msg, assistant_msg))
    
    return facts
```

## Configuration Valves

New valve settings:
```python
class Valves:
    # Existing...
    AUTO_STORE: bool = False  # Deprecated
    
    # New intelligent memory
    ENABLE_INTELLIGENT_MEMORY: bool = True
    MEMORY_THRESHOLD: int = 5  # Importance score 1-10
    EXTRACTION_MODE: str = "hybrid"  # "pattern|llm|hybrid"
    LLM_EXTRACTION_MODEL: str = "qwen2.5-coder:3b"
    
    # Fact type priorities
    STORE_NAMES: bool = True
    STORE_PREFERENCES: bool = True
    STORE_FACTS: bool = True
    STORE_QUESTIONS: bool = False  # Don't store bare questions
```

## Example Scenarios

### Scenario 1: Name Exchange
**User**: "My name is David"
**Assistant**: "Nice to meet you, David!"

**Extracted**:
- Key: `user_name`
- Value: `David`
- Type: `fact`
- Importance: `9/10`

### Scenario 2: Complex Information
**User**: "Remember that Echo is an Agent Orchestrator that manages subordinate agents"
**Assistant**: "Understood! I'll remember that about Echo."

**Extracted**:
- Key: `echo_role`
- Value: `Agent Orchestrator`
- Type: `definition`
- Importance: `10/10`

- Key: `echo_capability`
- Value: `manages subordinate agents`
- Type: `capability`
- Importance: `8/10`

### Scenario 3: Trivial (Ignored)
**User**: "What is your name?"
**Assistant**: "I'm an AI assistant."

**Extracted**: None (generic question, no new facts)

## Success Metrics

1. **Precision**: % of stored memories that are actually important
2. **Recall**: % of important facts successfully extracted
3. **Search Accuracy**: % of relevant memories found when needed
4. **User Satisfaction**: Reduced manual `/store` usage

## Migration Path

1. Keep AUTO_STORE for backward compatibility (default OFF)
2. Add ENABLE_INTELLIGENT_MEMORY (default ON)
3. Test extraction accuracy with sample conversations
4. Tune importance thresholds based on usage
5. Eventually deprecate simple AUTO_STORE

## Next Steps

1. Implement pattern-based extraction (quick win)
2. Add importance scoring
3. Test with real conversations
4. Add LLM-based extraction for complex cases
5. Iterate based on user feedback

