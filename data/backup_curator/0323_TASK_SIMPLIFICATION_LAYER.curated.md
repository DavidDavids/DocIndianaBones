<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/TASK_SIMPLIFICATION_LAYER.md
PROCESSED: 2026-01-17T16:55:25.776718
NOTE: Original source file may no longer exist at this location.
-->

# Task Simplification Layer: Bridge Between Agent DNA & Human Intelligence

> **TAGS**: logic_flows/architecture (1.00), operations/implementation (0.30), agent/integration (0.20)

> **TYPE**: ambiguous

# Task Simplification Layer: Bridge Between Agent DNA & Human Intelligence

**Purpose:** Translate between Substrate agent's 9-layer architecture and human/LLM-friendly Tasker format.

---

## 1. The Problem

**Internal (Substrate agent sees):**
```json
{
  "id": "TASK-001",
  "execution": { "model": "gpt4o", "strategy": "sequential", ... },
  "budgets": { "tokens": 5000, "compute_seconds": 300, ... },
  "dependencies": { "blocks": ["TASK-002"], "blocked_by": ["TASK-003"], ... },
  "completion": { "criteria": [...], "validation": [...] },
  "observability": { "checkpoints": [...], "metrics": [...] },
  "swarm": { "requires_agents": 2, "coordination": [...] },
  "agent_state": { "learning": [...], "memory": [...] },
  "quality": { "validation_rules": [...] },
  "substrate_integration": { "signals": [...] }
}
```

**This is correct for HaiberDyn agents, but it looks like alien text to:**
- GPT-4o
- Claude (you)
- Humans
- Factory automation chain

**External (Human/LLM sees):**
```json
{
  "id": "TASK-001",
  "title": "Review codebase for secrets",
  "description": "Scan all Python files for API keys, credentials, etc.",
  "steps": [
    "Search for common credential patterns",
    "Check environment variable usage",
    "Review third-party integrations",
    "Generate report"
  ],
  "acceptance_criteria": [
    "All files scanned",
    "Report generated",
    "No false positives"
  ],
  "blocked_by": ["TASK-003"],
  "blocks": ["TASK-002"],
  "estimated_minutes": 45,
  "difficulty": "medium",
  "next_task": "TASK-002",
  "status": "in-progress"
}
```

This is familiar. It's like Tasker format.

---

## 2. Simplification Mapping

### Layer-to-Field Mapping

| 9-Layer Component | → | Simplified Field | Notes |
|---|---|---|---|
| `execution.strategy` | → | `steps[]` | "Sequential" becomes ordered list |
| `budgets.tokens` | → | `estimated_minutes` | Approximate time budget |
| `dependencies.blocked_by` | → | `blocked_by[]` | Direct pass-through |
| `dependencies.blocks` | → | `blocks[]` | Direct pass-through |
| `completion.criteria` | → | `acceptance_criteria[]` | Success rules (human readable) |
| `quality.validation_rules` | → | implied in criteria | Already in acceptance_criteria |
| `observability.checkpoints` | → | not visible to humans | Internal only |
| `swarm.*` | → | not visible | Internal only |
| `agent_state.*` | → | not visible | Internal only |
| `substrate_integration.*` | → | not visible | Internal only |

### What Stays Hidden

These layers are **internal-only** (not in simplified view):
- `observability` (checkpoints, metrics, learning)
- `swarm` (coordination signals)
- `agent_state` (agent memory/learning)
- `substrate_integration` (meta-optimization)

Why? Humans don't need to understand how agents learn or coordinate. We just need to know: "Do it, here's what success looks like."

---

## 3. Simplified Task Format (Locked)

```json
{
  "id": "string (TASK-001)",
  "title": "string (Human-readable title)",
  "description": "string (What needs to happen, why)",
  "steps": ["string", "string", ...],
  "acceptance_criteria": ["string", "string", ...],
  "blocked_by": ["TASK-003", "TASK-004"],
  "blocks": ["TASK-002"],
  "estimated_minutes": number,
  "difficulty": "easy|medium|hard",
  "status": "not-started|in-progress|completed|blocked",
  "parent_story": "STORY-001",
  "next_task": "TASK-002 or null",
  "tags": ["string", "string"]
}
```

### Field Requirements

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | YES | TASK-XXX format |
| `title` | string | YES | 5-15 words, actionable |
| `description` | string | YES | Why this matters |
| `steps` | array | YES | Ordered steps (at least 2) |
| `acceptance_criteria` | array | YES | How to know it's done |
| `blocked_by` | array | NO | Task IDs blocking this |
| `blocks` | array | NO | Task IDs this blocks |
| `estimated_minutes` | number | YES | Conservative estimate |
| `difficulty` | enum | YES | Scale task complexity |
| `status` | enum | YES | Current state |
| `parent_story` | string | NO | Story ID (if part of story) |
| `next_task` | string | NO | Next task after this (for sequencing) |
| `tags` | array | NO | Keywords for filtering |

---

## 4. Translation Layer (GPT-4o Implementation)

### Direction 1: Internal → Simplified (Query)

**When human/LLM asks:** `@Polaris show me my tasks`

```python
def simplify_task(internal_task: dict) -> dict:
    """Convert 9-layer internal to simplified format."""
    
    # Extract execution strategy into steps
    steps = []
    if internal_task.get('execution', {}).get('strategy') == 'sequential':
        steps = [
            f"Step {i+1}: {step}" 
            for i, step in enumerate(
                internal_task.get('execution', {}).get('substeps', [])
            )
        ]
    
    # Estimate time from token budget (rough: ~1 min per 500 tokens)
    tokens = internal_task.get('budgets', {}).get('tokens', 2500)
    estimated_minutes = max(15, int(tokens / 500))
    
    # Completion criteria (human readable)
    criteria = internal_task.get('completion', {}).get('criteria', [])
    if isinstance(criteria[0], dict):  # nested structure
        criteria = [c.get('description', str(c)) for c in criteria]
    
    return {
        "id": internal_task['id'],
        "title": internal_task.get('title', ''),
        "description": internal_task.get('description', ''),
        "steps": steps,
        "acceptance_criteria": criteria,
        "blocked_by": internal_task.get('dependencies', {}).get('blocked_by', []),
        "blocks": internal_task.get('dependencies', {}).get('blocks', []),
        "estimated_minutes": estimated_minutes,
        "difficulty": infer_difficulty(internal_task),
        "status": internal_task.get('status', 'not-started'),
        "parent_story": internal_task.get('parent_story', None),
        "next_task": internal_task.get('next_task', None),
        "tags": extract_tags(internal_task),
    }

def infer_difficulty(task: dict) -> str:
    """Infer difficulty from internal structure."""
    tokens = task.get('budgets', {}).get('tokens', 0)
    if tokens < 1000:
        return "easy"
    elif tokens < 3000:
        return "medium"
    else:
        return "hard"
```

### Direction 2: Simplified → Internal (Store)

**When human/LLM submits:** `@Polaris add task {...simplified format...}`

```python
def internalize_task(simplified_task: dict) -> dict:
    """Convert simplified format to 9-layer internal."""
    
    return {
        "id": simplified_task['id'],
        "title": simplified_task['title'],
        "description": simplified_task['description'],
        "status": simplified_task.get('status', 'not-started'),
        
        # Layer 1: Execution Model
        "execution": {
            "strategy": "sequential",
            "substeps": simplified_task.get('steps', []),
            "model": "gpt4o",  # Can be inferred or specified
        },
        
        # Layer 2: Resource Budgets
        "budgets": {
            "tokens": simplified_task.get('estimated_minutes', 30) * 500,
            "compute_seconds": simplified_task.get('estimated_minutes', 30) * 60,
            "cost_usd": None,  # Can be calculated
        },
        
        # Layer 3: Dependencies
        "dependencies": {
            "blocked_by": simplified_task.get('blocked_by', []),
            "blocks": simplified_task.get('blocks', []),
        },
        
        # Layer 4: Success Criteria
        "completion": {
            "criteria": [
                {"description": c, "type": "acceptance"} 
                for c in simplified_task.get('acceptance_criteria', [])
            ],
            "validation": "all_must_pass",
        },
        
        # Layer 5: Observability (Internal)
        "observability": {
            "trace_enabled": True,
            "checkpoint_interval": "5m",
            "metrics_to_collect": ["latency", "tokens_used"],
        },
        
        # Layer 6-9: Agent-specific (Internal)
        "swarm": {},
        "agent_state": {"memory": []},
        "quality": {},
        "substrate_integration": {},
    }
```

---

## 5. New MCP Tool: `get_simplified_tasks`

Add to Polaris MCP tools:

```python
@server.call_tool()
async def get_simplified_tasks(query: str = None, status: str = None):
    """
    Get tasks in human-readable simplified format.
    
    Args:
        query: Optional filter (e.g., "blocked", "my_tasks", "today")
        status: Optional status filter ("in-progress", "blocked", etc.)
    
    Returns:
        List of simplified task dicts (not 9-layer)
    
    Example:
        @Polaris get_simplified_tasks status=in-progress
        @Polaris get_simplified_tasks query=blocked
    """
    
    # Load internal format
    manager = MasterTodoManager()
    internal_tasks = manager.query_hierarchy(...)
    
    # Convert each to simplified format
    simplified = [simplify_task(t) for t in internal_tasks]
    
    # Filter if needed
    if status:
        simplified = [t for t in simplified if t['status'] == status]
    if query == 'blocked':
        simplified = [t for t in simplified if t['blocked_by']]
    
    return simplified
```

---

## 6. Bidirectional Flow Example

### Example: Human Creates Task

**You submit (Tasker format):**
```json
{
  "id": "TASK-123",
  "title": "Design Polaris simplification layer",
  "description": "Create bridge between agent architecture and human interface",
  "steps": [
    "Map 9-layer model to simplified fields",
    "Design translation functions",
    "Implement in Python",
    "Test round-trip (internal → simplified → internal)"
  ],
  "acceptance_criteria": [
    "Translation maintains 100% fidelity",
    "Humans can understand simplified format",
    "Can submit task in simplified, retrieve in simplified",
    "No data loss in round-trip"
  ],
  "estimated_minutes": 120,
  "difficulty": "hard",
  "parent_story": "STORY-001"
}
```

**Polaris stores (9-layer internal):**
```json
{
  "id": "TASK-123",
  "title": "Design Polaris simplification layer",
  "description": "Create bridge between agent architecture and human interface",
  "execution": {
    "strategy": "sequential",
    "substeps": [
      "Map 9-layer model to simplified fields",
      ...
    ]
  },
  "budgets": {
    "tokens": 60000,
    "compute_seconds": 7200
  },
  "completion": {
    "criteria": [
      {"description": "Translation maintains 100% fidelity", "type": "acceptance"},
      ...
    ]
  },
  ...9 layers total...
}
```

**You query (get simplified):**
```
@Polaris get_simplified_tasks status=in-progress
```

**Polaris returns (Tasker format):**
```json
{
  "id": "TASK-123",
  "title": "Design Polaris simplification layer",
  "description": "Create bridge between agent architecture and human interface",
  "steps": [
    "Step 1: Map 9-layer model to simplified fields",
    "Step 2: Design translation functions",
    ...
  ],
  "acceptance_criteria": [
    "Translation maintains 100% fidelity",
    ...
  ],
  "estimated_minutes": 120,
  "difficulty": "hard",
  "status": "in-progress",
  ...
}
```

---

## 7. Tasker → Polaris Migration Path

### Phase 1: Dual System (Week 1)
- Polaris exists alongside Tasker
- New tasks created in Polaris (simplified format)
- Tasker tasks stay in Tasker
- Both systems queryable

### Phase 2: Migration (Week 2)
- Script: `tasker_export.py` → exports all Tasker tasks
- Script: `tasker_import.py` → converts to simplified format
- Script: `polaris_ingest.py` → stores in 9-layer format
- Verify round-trip integrity

### Phase 3: Cutover (Week 3)
- Archive Tasker (keep for reference only)
- Point all queries to Polaris
- Update automation factory to use Polaris MCP
- Deprecate Tasker references

### Phase 4: Deprecation (Ongoing)
- Document migration for reference
- Remove Tasker from documentation
- Keep migration scripts for historical reference

---

## 8. Key Design Principles

1. **Simplification is ONE-WAY for display**: Internal always has 9 layers, simplified is view-only for humans
2. **Round-trip fidelity**: Convert internal → simplified → internal, should be 100% identical
3. **No information loss**: If task in 9-layer, something in simplified reflects it (even if hidden)
4. **Tasker compatibility**: Simplified format matches Tasker structure so migration is trivial
5. **Agent DNA preserved**: All 9 layers present internally, just hidden from humans
6. **Future-proof**: If Substrate agent needs layers, they're already there waiting

---

## 9. Implementation Checklist for GPT-4o

- [ ] Implement `simplify_task(internal_task)` function
- [ ] Implement `internalize_task(simplified_task)` function
- [ ] Implement `get_simplified_tasks()` MCP tool
- [ ] Test round-trip: internal → simplified → internal (100% fidelity)
- [ ] Test simplify on existing master_todo.json tasks
- [ ] Verify Tasker format compatibility
- [ ] Add to MCP tools documentation
- [ ] Create example: submit simplified, retrieve simplified
- [ ] Error handling: What if internal task missing fields?
- [ ] Performance: Can simplify 1000 tasks in < 1 second?

---

## 10. Why This Design Wins

| Stakeholder | Gets | Benefits |
|---|---|---|
| **HaiberDyn Agents** | Full 9-layer model | Agent DNA, swarm coordination, learning loops |
| **GPT-4o** | Simplified Tasker format | Familiar structure, no PhD required |
| **Claude (You)** | Tasker-style tasks | Can work on them directly |
| **Humans** | Clear steps + criteria | Understandable task format |
| **Factory Chain** | MCP tool interface | Queryable, automatable |
| **Future** | 9-layer foundation | Ready for any complexity |

One system. Two interfaces. Everyone wins.

