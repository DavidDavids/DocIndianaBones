<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/README.md
PROCESSED: 2026-01-17T16:55:26.403765
NOTE: Original source file may no longer exist at this location.
-->

# Polaris: Hierarchical Work Tracking Control Center

> **TAGS**: operations/implementation (1.00), memory/architecture (0.70), security/governance (0.30)

> **TYPE**: detail

# Polaris: Hierarchical Work Tracking Control Center
**Status:** Specification Phase  
**Location:** `/HaiberDyn/tools/mcp_servers/polaris/`  
**Type:** Internal MCP Server (not a product, not for distribution)  
**Purpose:** Command center visibility + control while delegating software creation to AI

## Overview

Polaris is your **operational control center** for managing hierarchical work across autonomous AI execution. While GPT-4o and agents execute flat task queues, Polaris maintains YOUR visibility into the bigger picture:

- What's the overall goal? (Portfolio → Program → Epic)
- Where are we in the plan? (Which Story is active?)
- What's already done? (Completed tasks archived, parents stay visible)
- What's blocked? (Dependencies, waiting on external input)
- Why are we doing this task? (Full context chain to root goal)

**Not a product.** It's infrastructure—like a server monitoring dashboard. Without it, autonomous operations spiral into chaos.

## The Problem We're Solving

Current systems lose context:
- Ephemeral task lists disappear after sessions
- No hierarchy → can't see big picture vs. current tactical work
- Completed tasks are forgotten, big goals fade
- When you finish a task, you lose the context of where you are in the larger plan

## Polaris's Approach: Hierarchical Persistence

### The Hierarchy

```
PORTFOLIO (Top-level business initiative)
  └─ PROGRAM (Strategic umbrella)
      └─ EPIC (Release/Phase milestone)
          ├─ STORY (Tactical goal)
          │   ├─ TASK (Operational - day to day)
          │   ├─ TASK (Operational)
          │   └─ TASK (Operational)
          └─ STORY (Tactical goal)
              ├─ TASK (Operational)
              └─ TASK (Operational)
```

### Key Principles

1. **Visibility Rules**
   - PORTFOLIO always visible (never get lost from big picture)
   - PROGRAM always visible (shows current initiative)
   - EPIC always visible (shows current phase)
   - STORY stays visible (shows tactical goals)
   - TASK hides when completed (clutter reduction)

2. **Context Preservation**
   - Complete an OPERATIONAL task → it's archived but STORY parent remains
   - When you finish STORY → you bubble back up to see next STORY in same EPIC
   - When you finish EPIC → you see next EPIC in same PROGRAM
   - You never lose sight of the big picture

3. **Persistent Across Sessions**
   - Stored as file-based JSON (survives session gaps)
   - Loadable on demand via MCP
   - Can ask: "What am I working on?" and get full context chain
   - Can ask: "Show me everything in Auxilium Program" and get full tree

## Work Item Structure

Each item has:
```json
{
  "id": "unique-id",
  "type": "portfolio|program|epic|story|task",
  "title": "Human-readable title",
  "description": "What is this?",
  "parent_id": "id-of-parent",
  "status": "not-started|in-progress|completed|blocked",
  "created_at": "ISO timestamp",
  "updated_at": "ISO timestamp",
  "completed_at": "ISO timestamp (if completed)",
  "children": ["child-ids"]
}
```

## MCP Tools to Implement

1. **query_hierarchy(portfolio_id)** - Full tree view with visibility rules applied
2. **get_current_context()** - "What am I working on?" Returns parent chain to portfolio
3. **create_work_item(type, title, parent_id, description)** - Add work at any level
4. **update_status(id, status)** - Mark in-progress, completed, etc.
5. **complete_task(id)** - Complete operational item (archives it)
6. **list_active_stories(epic_id)** - Show tactical items to work on
7. **show_path_to_root(id)** - Show full chain: Task → Story → Epic → Program → Portfolio
8. **search_by_title(query)** - Find work items across all portfolios

## Session Integration

### Start of Session
```
User: "Load my work context"
Polaris: "You're in Auxilium Program → Phase 1 Epic → Feature Definition Story
         Active tasks: [List visible OPERATIONAL items]
         What do you want to do?"
```

### During Session
```
User: "Mark feature research complete"
Polaris: "✅ Research complete. 2/3 tasks done in Feature Definition.
         Next task: Write use cases. Ready?"
```

### End of Session
```
Automatically saves all state to disk.
Next session picks up exactly where you left off.
```

## Real-World Example

### Scenario: Auxilium EVE Assistant Project

```
PORTFOLIO: HaiberDyn AI-First Business
  └─ PROGRAM: Auxilium (EVE Online Voice Assistant)
      └─ EPIC: Phase 1 - Feature Ideation
          ├─ STORY: Define 5 core features
          │   ├─ TASK: Research EVE market [COMPLETED - archived]
          │   ├─ TASK: Interview EVE buddy [COMPLETED - archived]
          │   └─ TASK: Cost analysis [IN PROGRESS]
          └─ STORY: Create product specification
              ├─ TASK: Write use cases [NOT STARTED]
              ├─ TASK: Define MVP scope [NOT STARTED]
              └─ TASK: Create architecture sketch [NOT STARTED]
      └─ EPIC: Phase 2 - Architecture (NOT STARTED)
```

### What You See at Start of Session
```
Portfolio: HaiberDyn AI-First Business (top level - always visible)
Program: Auxilium (current initiative - always visible)
Epic: Phase 1 - Feature Ideation (current phase - always visible)
  Story: Define 5 core features
    Task: Cost analysis [IN PROGRESS] ← Visible
  Story: Create product specification
    Task: Write use cases [NOT STARTED] ← Visible
    Task: Define MVP scope [NOT STARTED] ← Visible
    Task: Create architecture sketch [NOT STARTED] ← Visible
  [Completed tasks hidden]

Next Epic: Phase 2 - Architecture [UPCOMING]
```

## Storage Format

Tasks stored in JSON files under `/tasks/work_hierarchy/`:
```
/tasks/work_hierarchy/
├── portfolio_001.json
├── program_auxilium.json
├── epic_phase_1.json
├── story_features.json
└── [etc]
```

File-based, human-readable, version-controllable.

## Comparison: Polaris vs Current System

| Aspect | Current | Polaris |
|--------|---------|---------|
| **Persistence** | Ephemeral (lost after session) | File-based (permanent) |
| **Hierarchy** | Flat list | 5 levels deep |
| **Context** | Lost when task completes | Preserved (bubble up) |
| **Big Picture** | Scattered across docs | Always visible |
| **Archiving** | No concept | Auto-archives completed items |
| **Session Continuity** | Manual re-read needed | Auto-load full context |

## Implementation Phases

### Phase 0: Data Model
- Define JSON schema for all 5 levels
- Create example portfolios
- Build storage/load functions

### Phase 1: MCP Server
- Implement MCP protocol
- Expose 8 tools (query, create, update, complete, etc.)
- Connect to file storage

### Phase 2: Integration
- Wire into VS Code Copilot
- Load context on startup
- Make it default todo system

### Phase 3: Advanced Features
- Sync with GitHub issues (optional)
- Time tracking (optional)
- Dependency graphs (optional)

## Why "Polaris"?

> The North Star—fixed in the sky while everything rotates around it.

Your work is never forgotten. You always know which way is true north. Context preserved. Path always visible. Never lost.

## Next Steps

1. [ ] Define exact JSON schema
2. [ ] Create example work hierarchies
3. [ ] Build file-based storage layer
4. [ ] Implement MCP server
5. [ ] Create VS Code integration docs
6. [ ] Wire into Copilot

