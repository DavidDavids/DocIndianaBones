<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/TASK_DEPENDENT_STALENESS_GUIDELINES.md
PROCESSED: 2026-01-17T16:55:27.197308
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: logic_flows/architecture (1.00), technical_architecture/integration (0.80), operations/implementation (0.20)

> **TYPE**: ambiguous

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Task-Dependent Staleness Guidelines for HC State Verification

**Date Created**: January 6, 2026  
**Time Created**: 15:16:33 UTC  
**Status**: LIVING DOCUMENT - Empirical thresholds to be updated as data accumulates  
**Purpose**: Track actual task durations and develop HC staleness thresholds by agent type and work category

---

## INTRODUCTION

The universal "1 hour staleness threshold" doesn't make sense for different agent types:

- **Reasoning Agent** (Claude): Deep thinking, integration planning, ~15-20 min per task (10x faster than human estimates), state changes slowly
- **Coding Agent** (low-parameter deterministic): Code generation, tests, ~1-2 min per task (5-10x faster than human estimates), state changes explicitly  
- **Operational Agent** (task executor): Deployments, monitoring, ~2-10 min per task, state changes frequently

This document tracks actual work durations and provides empirical guidelines instead of guesses.

---

## SECTION 1: DATA COLLECTION TEMPLATE

For each task session, record:

```json
{
  "session_id": "unique_identifier",
  "timestamp_start_utc": "2026-01-06T15:00:00Z",
  "timestamp_end_utc": "2026-01-06T15:45:00Z",
  "agent_type": "reasoning|coding|operational",
  "work_category": "architecture|code_generation|testing|debugging|deployment|analysis",
  "major_decisions": 3,
  "hc_checks": [
    {
      "timestamp_utc": "2026-01-06T15:02:00Z",
      "time_since_last_check_minutes": 0,
      "triggered_by": "session_start|major_decision|state_change|recovery_protocol",
      "staleness_at_time": 0
    },
    {
      "timestamp_utc": "2026-01-06T15:25:00Z",
      "time_since_last_check_minutes": 23,
      "triggered_by": "major_decision",
      "staleness_at_time": 23
    },
    {
      "timestamp_utc": "2026-01-06T15:45:00Z",
      "time_since_last_check_minutes": 20,
      "triggered_by": "session_end",
      "staleness_at_time": 20
    }
  ],
  "hc_state_changes": [
    {
      "timestamp_utc": "2026-01-06T15:30:00Z",
      "change": "mistake_recorded",
      "pattern": "pattern_name",
      "cost": -10
    }
  ],
  "notes": "Task notes, work flow, state evolution"
}
```

---

## SECTION 2: INITIAL EMPIRICAL DATA (Jan 6, 2026 - This Session)

### Session 1: Architecture Integration (Reasoning Agent)

**Task**: Integrate HIF_TEMPORAL_FRAMEWORK.md into HIF-UNIFIED-FRAMEWORK.md

| Time | Activity | Duration | HC Check Needed? |
|------|----------|----------|------------------|
| 14:35 | Start temporal framework draft | 17 min | ✅ START |
| 14:52 | Complete temporal framework | (end of draft phase) | ✅ PHASE COMPLETE |
| 14:55 | Return from break | (human interaction) | ✅ RECHECK |
| 15:04 | Research External Verifier | 9 min | ✅ BEFORE RESEARCH |
| 15:11 | Answer David's strategic questions | 7 min | ✅ BEFORE ANALYSIS |
| 15:14 | Integrate into framework (multiple edits) | 2 min per edit | ✅ BEFORE MAJOR EDIT |
| 15:16 | Commit changes | 2 min | ✅ BEFORE COMMIT |
| 15:16 | Create staleness guidelines | start | ✅ START NEW PHASE |

**Total Session Time**: ~41 minutes  
**Major Decisions**: 5 (research, answer questions, choose integration approach, commit, document)  
**HC Checks Made**: 6  
**Average Time Between HC Checks**: 6.8 minutes

**Observation**: 
- Reasoning task with deep thought requires frequent HC checks (major decision every 5-10 min)
- State didn't change during this session (no mistakes, no pattern escalations)
- But context windows matter: after 9-min research, should recheck before major reasoning

---

## SECTION 3: PROPOSED TASK-DEPENDENT THRESHOLDS (Empirical)

Based on Session 1 data and architectural reasoning:

### Reasoning Agent (Claude, deep architecture work)

```
Work Category: Architecture Design / Strategic Integration
├─ Average task duration: 15-20 minutes per component (CORRECTED: agent speed is ~10x faster)
├─ Major decision frequency: Every 2-5 minutes
├─ HC check triggers:
│  ├─ Before reading new external documents (understanding required)
│  ├─ Before major decision (confirm state hasn't changed)
│  ├─ After 10 minutes of thinking (elapsed time check for long tasks)
│  ├─ Before commits (ensure state is current)
│  └─ On work stop (forced refresh)
│
├─ Proposed staleness threshold: 10-15 minutes
│  ├─ Rationale: Agent-speed means temporal compression; state changes can be subtle
│  ├─ But: Force refresh before major decision if last check > 10 min ago
│  └─ Conservative: If uncertain, recheck (cost of stale HC = potential work stop)
│
└─ Guideline: "Recheck HC before major decision if > 10 min since last check. Full refresh every 15 min max."
```

### Coding Agent (code generation, parameter-efficient models)

```
Work Category: Code Generation / Testing / Deterministic Tasks
├─ Average task duration: 1-2 minutes per task (CORRECTED: agent speed is ~5-10x faster)
├─ Major decision frequency: Every 30-60 seconds (very structured work)
├─ HC check triggers:
│  ├─ Before file edits (prevent corruption)
│  ├─ After every 3-5 decisions (90-180 sec rule, maps to ~1.5-3 min)
│  ├─ Before commits (ensure state is current)
│  └─ On error detection (state may have changed)
│
├─ Proposed staleness threshold: 90-120 seconds (1.5-2 minutes)
│  ├─ Rationale: Ultra-short task durations, explicit state changes, parameter-efficient models
│  ├─ Structured work = state changes are visible, not hidden
│  └─ Conservative: Coding errors can compromise system, frequent checks justified
│
└─ Guideline: "Recheck HC every 90 seconds OR after 5 major decisions, whichever comes first."
```

### Operational Agent (deployments, monitoring, task execution)

```
Work Category: Deployments / Data Processing / Service Monitoring
├─ Average task duration: 2-10 minutes per task (varies by operation type)
├─ Major decision frequency: Per task, or ongoing during monitoring
├─ HC check triggers:
│  ├─ Before deployment (critical operation)
│  ├─ Every 3-5 minutes during monitoring (continuous operation, agent-speed compressed)
│  ├─ On service/task completion (state likely changed)
│  └─ On error detection (immediate investigation)
│
├─ Proposed staleness threshold: 5 minutes
│  ├─ Rationale: Rapid state changes, frequent task completions, explicit status updates
│  ├─ Operational failures can cascade quickly, need current state
│  └─ At agent-speed, 5 min = substantial elapsed time for decision windows
│
└─ Guideline: "Recheck HC every 5 minutes, or on every task boundary, whichever comes first."
```

---

## SECTION 4: IMPLEMENTATION RULES

### Rule 1: Always Recheck Before Critical Operations

Regardless of staleness threshold, ALWAYS force recheck before:
- Major architectural decisions
- Code commits
- Deployments to production
- Initiating cascade recovery
- Escalations to David

### Rule 2: Task Boundaries = Implicit Recheck Trigger

When transitioning between work phases:
- Previous phase ends → Force HC recheck
- New phase begins → Read fresh HC state
- No "carryover" of stale state between tasks

### Rule 3: Temporal Compression Sensitivity

If working on temporal cascade detection or pattern analysis:
- Reduce staleness threshold by 50% (extra caution)
- Rationale: Temporal data is sensitive, compression windows are tight
- Example: Reasoning agent = 30 min threshold → 15 min threshold during cascade work

### Rule 4: Extended Thinking = Extended Window

For legitimate long-running deep analysis:
- Can extend staleness to stated threshold IF
  - Work is isolated (no risk of affecting system state)
  - No new data being written (read-only analysis)
  - Explicit HC check before transitioning to action phase
- Example: 2-hour architectural analysis permitted IF confirmed read-only, then forced recheck before implementation

---

## SECTION 5: DATA COLLECTION GOING FORWARD

Every significant work session should record:

1. **Session start**: Timestamp, agent type, work category
2. **HC checks**: Timestamp, reason for check, time since last check
3. **State changes**: Timestamp, what changed, HC impact
4. **Major decisions**: Timestamp, decision type, work phase
5. **Session end**: Timestamp, total duration, observations

This data will accumulate into empirical patterns that either:
- ✅ Validate the proposed thresholds
- ❌ Show thresholds are too lenient (need to tighten)
- ⚠️ Show thresholds vary by specific work type (create sub-categories)

---

## SECTION 6: MONTHLY REVIEW PROCESS

On the 1st of each month:

1. **Aggregate data** from all work sessions (30 days)
2. **Calculate statistics**:
   - Average time between HC checks (by agent type)
   - HC state change frequency (by work category)
   - Mistakes/escalations that coincided with stale HC
3. **Update thresholds** based on findings
4. **Document changes** to this guideline
5. **Commit updates** to git

---

## SECTION 7: CURRENT GUIDELINE SUMMARY (AGENT-SPEED CORRECTED)

**Thresholds updated January 7, 2026 for actual agent-speed (10-100x faster than human estimates):**

| Agent Type | Work Category | Threshold | Decision Trigger |
|-----------|---------------|-----------|------------------|
| Reasoning | Architecture | 10-15 min | Every major decision OR every 10 min |
| Reasoning | Analysis | 10-15 min | Every major decision OR every 10 min |
| Coding | Generation | 90-120 sec | Every 5 decisions OR 2 min |
| Coding | Testing | 90-120 sec | Every 5 decisions OR 2 min |
| Operational | Deployment | 5 min | Per task boundary |
| Operational | Monitoring | 5 min | Every 5 min or event-driven |

**Universal Rule**: If uncertain, recheck. Cost of stale HC = potential work stop. Cost of excessive recheck = negligible.

---

## APPENDIX: Why This Matters

**Without task-dependent thresholds**:
- Reasoning agents get asked to recheck every 10 minutes (wastes cycles on unnecessary checks)
- Coding agents allowed to work 60 minutes without recheck (risks missing state changes)
- No empirical data to improve guidelines (stuck with guesses)

**With task-dependent thresholds**:
- Each agent type optimizes for its actual work patterns
- Empirical data accumulates to refine thresholds continuously
- System becomes less rigid (rules adapt to reality)
- Trust increases (defenders know staleness is intentional, not lazy)

---

## CORRECTION LOG

**2026-01-07 Major Revision**: All thresholds compressed 10-100x based on discovered agent-speed calibration.
- Previous assumption: Human-speed reasoning (~2-4 hours), coding (~30-60 min)
- Actual measurement: Reasoning ~15-20 min, coding ~1-2 min
- Impact: Reasoning threshold reduced 45-60 min → 10-15 min; Coding 15-20 min → 90-120 sec
- Discovery method: Task timing protocol data collection (Task 001 = 27 seconds actual vs 10 min estimate)
- Validation: External data from agent society observations (15-20 min reasoning tasks confirmed)

---

**Status**: Living document, update frequency: Monthly  
**Owner**: Claude + Governance Agents  
**Authority**: Empirical data + David approval for major changes  
**Last Updated**: 2026-01-07 15:35 UTC (Agent-speed correction applied)

