<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/ARCHITECTURE_NOTES.md
PROCESSED: 2026-01-17T04:30:18.484449
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), ai_compatibility/integration (0.20)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# HaiberDyn Architecture Notes

## Unified Entity Resolution & Cross-Domain Search

**Status**: Planned (not yet implemented)
**Priority**: Medium-term (after core agent functionality stabilizes)
**Owner**: Planning phase

### Problem Statement

As the system grows with multiple businesses (Auxilium, Discord Bot, Billing/CSR, etc.), each with their own domain data:
- A human researcher (you, Iris) shouldn't need to know domain-specific schemas or databases
- Searching for "David Davids" should surface all contexts where this entity exists
- Pattern recognition across domains requires aggregated visibility without cognitive overhead
- Exception handling and research become blocked by needing deep domain knowledge

### Solution Architecture

**Component 1: Unified Search Tool (Tool in Shed)**

```
Tool: search_all_contexts
├─ Input: Free-text query (name, ID, email, phone, username)
├─ Parallel Execution:
│  ├─ search_customers(query) → [customer records, orders, interactions]
│  ├─ search_players(query) → [player records, game state, history]
│  ├─ search_discord_users(query) → [Discord profile, server membership]
│  ├─ search_rag_memories(query) → [Agent conversations, learnings]
│  └─ search_support_tickets(query) → [CSR interactions, history]
├─ Entity Resolution: Deduplicate/correlate across results
└─ Output: Aggregated context with cross-references
```

**Component 2: Admin UI Integration**

- New "Unified Search" page in admin UI
- Single search box that routes to the tool
- Results grouped by entity type
- Cross-linking between related entities (Customer → Orders, Player → Guild, etc)
- Drill-down capability for detailed exploration

**Component 3: Backend Router**

- `/api/v1/search/unified` endpoint
- Registers available search tools from Tool Shed
- Executes parallel searches
- Aggregates and deduplicates results
- Returns structured response with correlation confidence

### Key Design Decisions

1. **Tool-based approach** (not a separate hardcoded search)
   - Extensible: New domain = new tool
   - Reusable: Same tools agents use for their work
   - Discoverable: Listed in Tool Shed with documentation
   - Composable: Can chain with other tools

2. **Domain-specific search tools remain separate**
   - CSR Agent has `search_customers`, `search_orders`
   - Auxilium Agent has `search_players`, `search_guilds`
   - Only the unified aggregator is new
   - Domain experts still use their native tools directly

3. **Entity correlation** (not entity merge)
   - Don't assume "David Davids" is the same person across domains
   - Return confidence scores
   - Let human verify relationships
   - Store correlations for learning

### Implementation Phases

**Phase 1: Foundation**
- Define entity resolution rules per domain
- Build aggregator logic
- Create /api/v1/search/unified endpoint
- Basic deduplication by email/phone/handle

**Phase 2: Tooling**
- Wrap as Tool in Shed
- Add to agent capabilities
- Version management for tool schema

**Phase 3: Admin UI**
- Search interface
- Results grouping
- Cross-linking
- Drill-down exploration

**Phase 4: Intelligence**
- Learn entity correlations over time
- Suggest matches based on patterns
- Cross-marketing queries ("all customers who are also players")
- Pattern analysis across contexts

### Dependencies

- All domain-specific search tools must exist
- Consistent entity identification schemes per domain
- Database access patterns established
- Tool Shed infrastructure mature

### Success Metrics

- Human can research "Person X" without knowing which databases to query
- Can identify patterns across domains (cross-marketing, exception patterns)
- Agents use same tool for their domain work
- System scales to 10+ business domains without cognitive overload

### Risks & Mitigation

| Risk | Mitigation |
|------|-----------|
| Entity resolution errors (wrong person found) | Confidence scoring + human verification |
| Performance (parallel searches slow) | Async execution + timeout fallbacks |
| Schema evolution (domains change fields) | Tool versioning + adapter patterns |
| Correlation false positives | Learn from corrections, require high confidence for suggestions |

---

**Next Steps When Ready:**
1. Enumerate all entity types across planned businesses
2. Design entity identification scheme per type
3. Prototype correlation algorithm
4. Define Tool specification for search tools
5. Build proof-of-concept with 2-3 domains

