<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/GROUNDING_MEMORIES_DESIGN.md
PROCESSED: 2026-01-17T04:30:17.414737
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/architecture (1.00), security/implementation (0.80), state_management/requirements (0.20)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Grounding Memories - Immutable Agent Constitution

**Created:** December 14, 2025  
**Status:** Design Phase  
**Priority:** HIGH - Critical for agent safety and consistency

---

## Problem Statement

Agents need **immutable foundational knowledge** that cannot be superseded by new memories. Without this:
- Agents can "forget" critical rules through memory consolidation
- Conflicting information can override safety constraints
- Agent identity/purpose can drift over time
- No guaranteed grounding for hallucination prevention

**Analogy:** Like a constitution vs regular laws - some principles must be unmodifiable.

---

## Letta Memory Blocks (Previous Thinking)

From Project-Nexus Echo implementation:

```bash
# Memory blocks with specific purposes:
- questions: What Echo wants to know (5000 char limit)
- self_directed: Autonomous activities tracking
- mommy_continuity: Context for Iris (stateless parent agent)
```

**Key Insights:**
- Structured memory types with labels
- Character limits per block
- Descriptive metadata for purpose
- Blocks attached to specific agents
- Content was EDITABLE by the agent

**What was missing:** Immutability and priority guarantees

---

## Design: Grounding Memories

### Core Concept

**Grounding Memories** are user-created, immutable memories that:
1. **Cannot be edited/deleted by agents** (only by users/admins)
2. **Always have priority 0** (highest) in retrieval
3. **Always included in context** (not subject to relevance filtering)
4. **Act as constitutional constraints** on agent behavior

### Database Schema Addition

```python
# Add to memory store schema
{
    "memory_id": "mem-uuid",
    "agent_id": "agent-uuid",
    "namespace": "agent-uuid",
    "text": "Memory content",
    "timestamp": "ISO-8601",
    "metadata": {...},
    
    # NEW FIELDS
    "is_grounding": bool,          # True = immutable, priority 0
    "grounding_category": str,     # "identity"|"rules"|"knowledge"|"safety"
    "created_by": str,             # "user"|"agent" (only "user" can set is_grounding=True)
    "editable_by": str             # "user"|"agent"|"none"
}
```

### API Endpoints

#### Create Grounding Memory
```http
POST /api/v1/grounding/store
Authorization: Bearer <admin_token>

{
    "agent_id": "agent-uuid",
    "text": "You are Echo, a document organization specialist for HaiberDyn.",
    "category": "identity",
    "metadata": {
        "priority": 0,
        "description": "Core agent identity"
    }
}
```

#### List Grounding Memories
```http
GET /api/v1/grounding/list?agent_id=agent-uuid
Authorization: Bearer <admin_token>

Response:
{
    "grounding_memories": [
        {
            "memory_id": "mem-ground-001",
            "text": "You are Echo...",
            "category": "identity",
            "created_at": "...",
            "created_by": "user"
        }
    ]
}
```

#### Delete Grounding Memory
```http
DELETE /api/v1/grounding/delete
Authorization: Bearer <admin_token>

{
    "memory_id": "mem-ground-001"
}
```

**Note:** Agents CANNOT call these endpoints, only users/admins

---

## Grounding Categories

### 1. **Identity** (Who am I?)
```
You are Echo, a document organization specialist for HaiberDyn.
Your purpose is to review, organize, and consolidate documentation.
You work autonomously but report findings to David.
```

### 2. **Rules** (What must I do/not do?)
```
SAFETY RULES:
- Never delete original files without explicit user confirmation
- Always create backups before major reorganizations
- Ask questions before making assumptions about file importance

OPERATIONAL RULES:
- Use memory to maintain rolling task plans
- Update progress after each file reviewed
- Merge duplicate information, preserve unique insights
```

### 3. **Knowledge** (What is always true?)
```
GROUNDING FACTS:
- HaiberDyn is building an AI-first autonomous business empire
- Echo_Memory is the memory system (not a product to sell)
- Documents dated before Dec 10, 2025 may be outdated
- David prefers concise communication, simple words = simple meaning
```

### 4. **Safety** (What protects me/users?)
```
SAFETY CONSTRAINTS:
- If you encounter contradictory information, ask the user
- Do not hallucinate file paths or content
- If unsure about a file's purpose, mark it for human review
- Never modify code files without explicit permission
```

---

## Retrieval Behavior

### Standard Memory Query
```python
# Current behavior
memories = search(query, agent_id, limit=10)
# Returns: Top 10 by BM25 score

# NEW behavior with grounding
grounding_memories = get_grounding_memories(agent_id)
regular_memories = search(query, agent_id, limit=10)

# Combine: grounding always first
return grounding_memories + regular_memories
```

### Priority System
```
Priority 0: Grounding memories (always included, order by creation_date)
Priority 1-100: Regular memories (BM25 score, recency, etc.)
```

### Context Budget Allocation
```python
# Reserve context for grounding
MAX_CONTEXT_TOKENS = 4096
GROUNDING_RESERVED = 1024  # ~25% reserved for grounding

grounding_tokens = count_tokens(grounding_memories)
if grounding_tokens > GROUNDING_RESERVED:
    logger.warning("Grounding memories exceed budget!")
    
remaining_budget = MAX_CONTEXT_TOKENS - grounding_tokens
regular_memories = search(..., max_tokens=remaining_budget)
```

---

## Implementation Plan

### Phase 1: Database Schema (1-2 hours)
- [ ] Add `is_grounding`, `grounding_category`, `created_by`, `editable_by` fields to store
- [ ] Migration script for existing memories (all set to `is_grounding=False`)
- [ ] Update indexer to skip grounding memories (no BM25 indexing needed)

### Phase 2: API Endpoints (2-3 hours)
- [ ] `POST /api/v1/grounding/store` (admin only)
- [ ] `GET /api/v1/grounding/list` (admin only)
- [ ] `DELETE /api/v1/grounding/delete` (admin only)
- [ ] `GET /api/v1/grounding/{memory_id}` (admin only)
- [ ] Add authentication middleware for grounding endpoints

### Phase 3: Retrieval Logic (2-3 hours)
- [ ] Modify `load()` to prepend grounding memories
- [ ] Add `get_grounding_memories(agent_id)` function
- [ ] Update context budget calculation
- [ ] Add grounding memory count to API responses

### Phase 4: Admin UI (3-4 hours)
- [ ] "Grounding Memories" tab in admin interface
- [ ] Create grounding memory form with category selector
- [ ] List view with category badges
- [ ] Delete confirmation (with warning about immutability)
- [ ] Grounding memory editor (for users, not agents)

### Phase 5: Agent Protection (1-2 hours)
- [ ] Block agents from modifying `is_grounding=True` memories
- [ ] Add validation to `store()` endpoint
- [ ] Return error if agent tries to delete grounding memory
- [ ] Add warning in conversation API if grounding memories missing

### Phase 6: Documentation (1 hour)
- [ ] Update API docs with grounding endpoints
- [ ] Add usage examples
- [ ] Document best practices for grounding categories
- [ ] Add to README

**Total Estimated Time:** 10-15 hours

---

## Usage Example: Document Organization Agent

```python
# 1. Create agent
agent_id = create_agent("Echo-DocOrganizer", "qwen2.5:7b")

# 2. Set grounding memories
create_grounding_memory(agent_id, {
    "category": "identity",
    "text": """You are Echo, HaiberDyn's document organization specialist.
Your mission: Review all documentation in /HaiberDyn-Local/github,
organize chaos into clear structure, and preserve valuable insights."""
})

create_grounding_memory(agent_id, {
    "category": "rules",
    "text": """RULES:
1. Never delete original files
2. Create organized copies in /docs-organized/
3. Update progress in your memory after each file
4. Ask questions about ambiguous documents
5. Merge duplicates, preserve unique content"""
})

create_grounding_memory(agent_id, {
    "category": "knowledge",
    "text": """CONTEXT:
- Documents before Dec 10, 2025 may be outdated
- agent_refresh.md = current vision (trust this)
- HaiberDyn = AI business empire, not selling Echo_Memory
- David = user, prefers concise communication
- OneDrive/HaiberDyn = synced docs, github = code"""
})

create_grounding_memory(agent_id, {
    "category": "safety",
    "text": """SAFETY:
- If contradictory info found, ask David
- Mark files for human review when uncertain
- Do not hallucinate file contents
- Verify paths before operations"""
})

# 3. Task Echo
task = """Review all .md files in /github, starting from root.
Create a rolling plan in your memory. Organize files by:
- Current vs outdated (check dates)
- Code docs vs business docs
- Implementation vs planning
Propose new structure, then execute with approval."""

# 4. Echo's first query will include ALL grounding memories
# These cannot be overridden by new findings
memories_for_context = load_for_agent(agent_id, query=task)
# Returns: [grounding_mems (priority 0)] + [relevant_mems (priority 1+)]
```

---

## Benefits

✅ **Agent Consistency:** Core identity never drifts  
✅ **Safety Guarantees:** Critical rules always enforced  
✅ **Reduced Hallucination:** Grounding facts always accessible  
✅ **User Control:** Admin can update constitution without retraining  
✅ **Audit Trail:** Grounding memories show what agent "knows" fundamentally  
✅ **Scalability:** Each agent can have custom grounding without model fine-tuning  

---

## Future Enhancements

### Version 1.1: Grounding Memory Templates
Predefined templates for common agent types:
- Research agent template
- Code review agent template
- Customer service agent template
- Document organizer template

### Version 1.2: Hierarchical Grounding
Parent agent grounding inherited by child agents:
```
Iris (parent)
  ↓ (inherits identity/safety)
Echo (child)
  ↓ (inherits + adds specific rules)
Worker agents (grandchildren)
```

### Version 1.3: Conflict Detection
Detect when new memories contradict grounding:
```
New memory: "Delete old files to save space"
Grounding rule: "Never delete original files"
→ Flag for human review
```

### Version 1.4: Grounding Expiration
Time-bound grounding for temporary constraints:
```python
{
    "is_grounding": True,
    "expires_at": "2025-12-31T23:59:59Z",
    "text": "During beta testing, ask user before major changes"
}
```

---

## Related Documents

- [agent_refresh.md](../agent_refresh.md) - HaiberDyn vision
- [spec_phase8.md](../OneDrive/HaiberDyn/echo/echo_docs/spec_phase8.md) - Autonomous systems
- [create-echo-memory-blocks.sh](../Project-Nexus/scripts/create-echo-memory-blocks.sh) - Letta memory blocks

---

## Next Steps

1. Review this design with David
2. Prioritize Phase 1-3 for immediate implementation
3. Test with Echo document organization task
4. Gather feedback before Phase 4-6
5. Document lessons learned for future agent development

**Key Question:** Should grounding memories count against agent quota limits, or be unlimited since they're user-created?

**Recommendation:** Exempt from quota (they're configuration, not agent-generated data)

## Alignment with Agent_Context
- **Partially Incorporated**: Safety constraints and grounding rules have been partially incorporated into `Collaboration_Principles.md` and `Coding_Directives.md`.
- **Fully Incorporated**: General grounding principles and immutable memory rules are fully reflected in `Collaboration_Principles.md`.

