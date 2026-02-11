<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/02_Operational_UC1_ActiveWorkflowState.md
PROCESSED: 2026-01-17T04:30:17.358541
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/architecture (1.00), operations/implementation (0.80), state_management/integration (0.40)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Use Case: Active Workflow State

**Domain**: Operational Memory
**Tier**: HOT (actively running) + WARM (paused/archived workflow)
**Priority**: Critical
**Status**: Core functionality

## Overview

At any given moment, the user may have multiple workflows in progress - code debugging sessions, writing projects, data analysis tasks. The agent must maintain precise state of each workflow so the user can switch contexts fluidly and resume exactly where they left off.

## Goals

- Maintain complete execution state of active workflows
- Enable seamless context switching between parallel tasks
- Track intermediate results and outputs within workflows
- Automatically inject workflow context when task is resumed
- Preserve workflow history for post-mortem analysis
- Recover from interruptions without losing progress

## Actors

- **User**: Initiating and managing workflows
- **Echo Agent**: Tracks workflow state and orchestrates resumption
- **Memory System**: Stores HOT workflow state, archives completed workflows
- **Task Orchestrator**: Manages workflow transitions

## Preconditions

- Workflow has been formally initiated with clear goals
- Memory system is operational to receive state updates
- User has capability to interrupt/resume workflows

## Main Flow

1. User starts a new coding task: "Debug the authentication flow in login.ts"
2. Agent creates workflow entry in HOT memory with:
   - Workflow ID and name
   - Starting timestamp
   - Initial context (what file, what problem)
   - Links to relevant code/documentation
3. User and agent work through debugging steps
4. After each significant step, workflow state is updated:
   - Current location in code
   - What's been tried and results
   - Hypothesis being tested
   - Next steps planned
5. User context-switches: "I need to handle that API request I got"
6. Workflow 1 state is captured completely to HOT
7. New workflow 2 started, same process
8. User returns to workflow 1: "Back to the auth debugging"
9. Agent retrieves workflow 1 state from HOT
10. Agent injects complete context: file location, what was tried, current hypothesis
11. User resumes exactly where they left off
12. Workflow eventually completes or is abandoned
13. Completed workflow promoted from HOT to WARM for reference

## Alternate Flows

### Interruption Without Planned Resume

1. User receives urgent request, must drop current workflow
2. Agent urgently saves all HOT state for workflow
3. New urgent workflow started
4. Original workflow context preserved in HOT
5. User may resume later or abandon

### Workflow Failure/Reset

1. Approach in workflow fails
2. User: "Let's try a completely different approach"
3. Agent marks current approach as "attempted but failed"
4. Creates new branch in workflow with alternative approach
5. Both branches preserved for learning (attempted approach + successful approach)

### Multi-Agent Workflow Coordination

1. Workflow requires Echo and Iris working on different aspects
2. HOT memory includes which sub-tasks belong to which agent
3. Each agent updates its portion of HOT state
4. Workflow maintains coherence across agents
5. Results merged when agents complete their portions

## Success Criteria

- User can switch context 10+ times without losing workflow state
- Resuming a paused workflow shows exact state including current line of thinking
- Intermediate results and outputs are perfectly preserved
- Time to resume is minimal (<1s with HOT memory)
- User reports feeling "in flow" with workflow state always available

## Exceptions

- Workflow interrupted and user doesn't resume for weeks (transition to WARM)
- Multiple users working on same workflow (collaboration mode)
- Workflow state becomes stale (user changed something external)
- Workflow hits hard error requiring investigation

## Related Memories

- Active task list and their states
- Code context and current line being worked on
- Intermediate outputs and test results
- Decisions made during workflow
- Hypotheses tested and their outcomes
- Links to relevant documentation and examples

## Tier Transitions

```
Workflow Initiated (HOT)
    ↓ (actively running)
Workflow Paused (HOT)
    ↓ (abandoned or completed)
Completed Workflow (WARM)
    ↓ (months pass, rarely referenced)
Historical Workflow (COLD)
```

## Governance Notes

- **State Integrity**: HOT state must be atomic - either complete update or rollback
- **Provenance**: Track which agent/user updated state at each step
- **Isolation**: Each workflow isolated from others unless explicitly linked
- **User Control**: User can request state dump/export at any time
- **Cleanup**: Auto-archive workflows not accessed for 30 days (to WARM)

