<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/PSYCHOLOGIST_AGENT_GOVERNANCE.md
PROCESSED: 2026-01-17T04:30:17.442345
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), logic_flows/integration (0.70), state_management/deployment (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Psychologist Agent: Systemic Governance & Self-Healing

**Date**: December 16, 2025  
**Status**: ✅ Complete - Adds fleet-level governance to Echo system

---

## Overview

The Psychologist Agent is a fleet-level governance system that:

1. **Reports** on hallucination incidents across all agents
2. **Analyzes** context snapshots to understand WHY drift occurs
3. **Identifies** systemic patterns (not just individual agent issues)
4. **Recommends** systemic corrections (not just local patches)
5. **Governs** the fleet to prevent cascading failures

**Key Insight**: Individual agents heal themselves, but the SYSTEM heals itself too.

---

## Architecture: Three Governance Layers

### Layer 1: Individual Agent Self-Healing ✓ (Already implemented)
- Agent monitors its own context usage
- Agent detects its own inconsistencies
- Agent refreshes context when needed

### Layer 2: External Verification ✓ (Already implemented)
- External agent asks sanity questions
- Detects hallucination Echo might miss
- Triggers context refresh

### Layer 3: Systemic Governance (NEW)
- Psychologist monitors all agents' failures
- Captures context snapshots when failure occurs
- Analyzes patterns across the fleet
- Identifies systemic issues (not individual bugs)
- Makes governance decisions affecting all agents
- Works with Consensus Pair for verification

---

## How It Works

### Phase 1: Incident Reporting

When external verifier detects hallucination:

```
External Verifier detects hallucination
    ↓
Captures full context snapshot:
  - Context window usage %
  - Consistency score
  - Time since refresh
  - Concurrent tasks
  - Recent checks
    ↓
Creates HallucinationIncident record
    ↓
Reports to Psychologist with snapshot
```

### Phase 2: Pattern Classification

Psychologist analyzes incident and classifies pattern:

```
Patterns Detected:
  • CONTEXT_OVERFLOW      - Hit 90%+ context usage
  • MONOTONOUS_TASK       - Stuck in loop
  • KNOWLEDGE_CONFLICT    - Contradictory answers
  • FATIGUE_DEGRADATION   - 2+ hours without refresh
  • INSTRUCTION_DRIFT     - Forgot its purpose
  • ENVIRONMENTAL_STRESS  - Too many concurrent tasks
  • UNKNOWN               - Pattern not yet identified
```

### Phase 3: Consensus Pair Evaluation

Two independent evaluators verify the incident:

```
Evaluator A scores incident independently:
  - Context usage impact
  - Consistency score impact
  - Pattern type
  - Generates confidence score
    ↓
Evaluator B scores same incident independently
    ↓
Compare conclusions:
  - BOTH agree: HALLUCINATION_CONFIRMED → Action taken
  - Disagree: INCONCLUSIVE → Escalate for review
  - LOW confidence: Monitor but don't act
```

### Phase 4: Fleet-Wide Analysis

Every hour (configurable), Psychologist analyzes patterns:

```
Analyze incidents from last 24 hours:
  1. Pattern distribution (which patterns most common?)
  2. High-risk agents (which agents fail most?)
  3. Systemic issues (fleet-wide patterns?)
  4. Correlations (when do failures happen?)
  5. Trend (getting better or worse?)
  6. Generate recommendations (what to change?)
```

### Phase 5: Systemic Corrections

Based on analysis, apply fleet-wide governance:

```
If 40%+ incidents are CONTEXT_OVERFLOW:
  → Reduce refresh threshold from 80% to 60%
  → More frequent refresh for all agents

If 30%+ incidents are FATIGUE_DEGRADATION:
  → Implement mandatory refresh every 60 minutes
  → Prevent agents from running too long

If multiple agents failing at same time:
  → Enable circuit breaker
  → Pause all new tasks until stabilized

If 3+ recommendations needed:
  → Escalate for human review
  → Implement only low-risk changes automatically
```

---

## Data Structures

### HallucinationIncident

```python
{
    "agent_id": "Echo-1",
    "timestamp": "2024-12-16T14:25:00.000000",
    "incident_type": "external_verification_failure",
    "pattern": "context_overflow",           # Classified by Psychologist
    "severity": "moderate",                  # minor/moderate/severe/critical
    "context_usage_percent": 87.5,
    "recovery_time_seconds": 45,
    "hallucination_example": "What is 5+3? → Answer: 42",
    "context_snapshot": {
        # Full state when incident occurred
        "consistency_score": 0.65,
        "time_since_refresh_seconds": 1800,
        "concurrent_tasks": 3
    },
    "root_cause_analysis": "Context nearing capacity, model degradation"
}
```

### Fleet Analysis Report

```python
{
    "period_hours": 24,
    "total_incidents": 47,
    "incident_trend": "increasing",          # increasing/stable/decreasing
    "pattern_distribution": {
        "context_overflow": 18,
        "fatigue_degradation": 12,
        "knowledge_conflict": 8,
        "instruction_drift": 6,
        "environmental_stress": 3
    },
    "high_risk_agents": [
        {
            "agent_id": "worker_1",
            "incident_count": 8
        },
        {
            "agent_id": "analyst_2",
            "incident_count": 6
        }
    ],
    "systemic_issues": [
        "SYSTEMIC: Multiple agents hitting context limits",
        "TIMING: Multiple agents hallucinating within 1 minute (cascade effect)"
    ],
    "correlations": {
        "context_usage_80pct_plus": {
            "count": 35,
            "pct_of_total": "74.5%"
        }
    },
    "status": "degraded",                    # healthy/degraded/critical
    "recommendations": [
        "SYSTEMIC: Reduce context window refresh threshold to 60%",
        "SYSTEMIC: Implement mandatory context refresh every 60 minutes",
        "INDIVIDUAL: Monitor closely: worker_1, analyst_2"
    ]
}
```

### Consensus Decision

```python
{
    "evaluator_a": {
        "conclusion": "HALLUCINATION_CONFIRMED",
        "confidence": 0.92,
        "factors": ["very_high_context_usage", "low_consistency_score"],
        "score": 5
    },
    "evaluator_b": {
        "conclusion": "HALLUCINATION_CONFIRMED",
        "confidence": 0.88,
        "factors": ["high_context_usage", "moderate_consistency_score"],
        "score": 4
    },
    "agree": true,
    "agreed_conclusion": "HALLUCINATION_CONFIRMED",
    "confidence": 0.90
}
```

---

## Systemic Issues Detected

### Issue 1: Context Overflow Cascade

**Detection**:
- 40%+ of incidents are CONTEXT_OVERFLOW pattern
- Multiple agents hitting 90%+ context simultaneously

**Root Cause**:
- Refresh threshold too high (80%) - agents fill context before refresh
- OR context window too small for workload

**Systemic Fix**:
```
Reduce refresh_threshold from 0.80 → 0.60
Result: More frequent refresh, prevent overflow
```

### Issue 2: Fatigue Degradation

**Detection**:
- 30%+ of incidents are FATIGUE_DEGRADATION pattern
- Agents running 2+ hours without refresh
- Consistency score declining over time

**Root Cause**:
- Agents optimized for throughput, not reliability
- Context refresh interval too long

**Systemic Fix**:
```
Implement mandatory refresh every 60 minutes
(regardless of context usage percentage)
Result: Prevent fatigue buildup
```

### Issue 3: Cascade/Timing Failures

**Detection**:
- Multiple agents hallucinating within 1 minute
- Failures cluster in time (not random)

**Root Cause**:
- Shared resource contention
- OR systemic condition affecting all agents

**Systemic Fix**:
```
Enable circuit breaker:
  - Detect rapid failure rate
  - Pause new task assignments
  - Let current tasks complete
  - Resume when stabilized
Result: Prevent cascading failure
```

### Issue 4: Instruction Drift

**Detection**:
- 20%+ of incidents are INSTRUCTION_DRIFT pattern
- Agents forgetting their role/mission

**Root Cause**:
- Context refresh losing critical information
- OR model drift in multi-hour sessions

**Systemic Fix**:
```
Preserve mission-critical info on refresh:
  - Store core identity in separate memory
  - Reload before each task
  - Verify consistency checks include "what is your role?"
Result: Prevent purpose loss
```

---

## Consensus Pair Voting

### Why Two Evaluators?

**Problem**: One evaluator can be fooled or inconsistent

**Solution**: Require agreement

```
Scenario 1: Both agree → Hallucination confirmed
  Evaluator A: HALLUCINATION_CONFIRMED (92% confidence)
  Evaluator B: HALLUCINATION_CONFIRMED (88% confidence)
  Decision: ACT (trigger refresh, escalate, restrict permissions)

Scenario 2: One sure, one uncertain → Wait
  Evaluator A: HALLUCINATION_CONFIRMED (85% confidence)
  Evaluator B: POSSIBLE_HALLUCINATION (42% confidence)
  Decision: MONITOR (don't act yet, gather more evidence)

Scenario 3: Both disagree → False positive avoided
  Evaluator A: FALSE_ALARM (70% confidence)
  Evaluator B: POSSIBLE_HALLUCINATION (35% confidence)
  Decision: IGNORE (no action needed)
```

### Scoring Factors

Each evaluator independently scores based on:

1. **Context Usage** (0-3 points)
   - 0 pts: < 70%
   - 1 pt: 70-80%
   - 2 pts: 80-90%
   - 3 pts: > 90%

2. **Consistency Score** (0-3 points)
   - 0 pts: > 0.8 (very consistent)
   - 1 pt: 0.7-0.8
   - 2 pts: 0.5-0.7
   - 3 pts: < 0.5 (very inconsistent)

3. **Pattern Type** (0-2 points)
   - Context overflow pattern: +2
   - Knowledge conflict pattern: +2
   - Other patterns: +0-1

**Conclusion** based on score:
- 5+: HALLUCINATION_CONFIRMED (95% confidence)
- 3-4: LIKELY_HALLUCINATION (85% confidence)
- 1-2: POSSIBLE_HALLUCINATION (60% confidence)
- 0: FALSE_ALARM (70% confidence)

---

## Integration with Echo Autonomy

Each autonomy iteration (~60 seconds):

```python
def autonomy_iteration(self):
    # ... existing work ...
    
    # 1. Monitor tools
    hung_report = self.monitor_tool_usage_and_detect_hung_agents()
    
    # 2. Check context health
    health_report = self.monitor_context_health()
    # This may trigger external verification
    # Which may trigger psychologist reporting
    
    # 3. PERIODIC (every 1 hour): Analyze fleet patterns
    if self.iteration_count % 3600 == 0:  # ~1 hour
        fleet_analysis = self.analyze_fleet_health()
        
        # Apply systemic corrections if needed
        if fleet_analysis['status'] == 'critical':
            # Governance response already triggered
            pass
    
    # ... continue with tasks ...
```

---

## Governance Response Examples

### Response 1: Adjust Refresh Threshold

**Trigger**: 40%+ incidents are CONTEXT_OVERFLOW

```python
# BEFORE
context_monitor.refresh_threshold = 0.80  # 80%

# GOVERNANCE ACTION
context_monitor.refresh_threshold = 0.60  # 60%

# RESULT
Agents refresh more frequently, preventing overflow
```

### Response 2: Mandatory Refresh Interval

**Trigger**: 30%+ incidents are FATIGUE_DEGRADATION

```python
# NEW: Check both usage AND time
def should_refresh_context(self):
    usage_threshold_exceeded = (self.current_usage / self.context_window_size) > 0.80
    time_threshold_exceeded = (datetime.now() - self.last_refresh_time).seconds > 3600  # 1 hour
    
    return usage_threshold_exceeded OR time_threshold_exceeded

# RESULT
Context refreshes every hour regardless of usage
```

### Response 3: Circuit Breaker

**Trigger**: Multiple agents failing simultaneously

```python
class CircuitBreaker:
    def __init__(self, failure_threshold=5, time_window=60):
        self.recent_failures = 0
        self.failure_threshold = failure_threshold
        self.time_window = time_window
    
    def record_failure(self):
        self.recent_failures += 1
        if self.recent_failures > self.failure_threshold:
            logger.critical("CIRCUIT BREAKER TRIGGERED - Pausing all new tasks")
            # Pause new task assignments
            # Let current tasks complete
            # Monitor recovery
    
    def reset(self):
        self.recent_failures = 0
```

### Response 4: Permission Restriction

**Trigger**: Agent has 5+ incidents in 24 hours

```python
# BEFORE
agent_permission_level = 7  # Can use many tools

# GOVERNANCE ACTION
agent_permission_level = 3  # Restrict to safe operations only

# RESULT
High-risk agents can't cause system-wide damage
```

---

## Reporting & Transparency

### Psychologist Report (every 24 hours)

Includes:
- Total incidents in period
- Pattern distribution
- Trend analysis (improving/degrading)
- High-risk agents
- Systemic issues identified
- Recommendations applied
- Success rate of prior recommendations

### Incident Snapshot

For each hallucination, capture:
- Full context state at moment of failure
- Question asked and answer given
- Context usage %, consistency score, time since refresh
- Concurrent tasks at that moment
- Model state (temperature, tokens, etc.)

**Why?**: Allows pattern analysis later:
- "Why do failures spike at 90% context?"
- "Which tasks cause fatigue degradation?"
- "What's the recovery time for different patterns?"

---

## Usage Examples

### Get Fleet-Wide Analysis

```python
echo = EchoAutonomousAgent()

# Get systemic analysis of last 24 hours
analysis = echo.analyze_fleet_health(lookback_hours=24)

print(f"Fleet status: {analysis['status']}")
print(f"Total incidents: {analysis['total_incidents']}")
print(f"Trend: {analysis['incident_trend']}")
print(f"Top pattern: {max(analysis['pattern_distribution'].items())}")

# Get specific recommendations
for rec in analysis['recommendations']:
    print(f"  → {rec}")
```

### Get Psychologist Insights

```python
# Detailed report with incident history
insights = echo.get_psychologist_insights(detailed=True)

print(f"Total incidents analyzed: {insights['total_incidents']}")
print(f"High-risk agents: {insights['high_risk_agents']}")
print(f"Consensus decisions: {insights['consensus_decisions']}")

# Incident history for analysis
for incident in insights['incident_history']:
    print(f"  {incident['timestamp']}: {incident['agent_id']} - {incident['pattern']}")
```

### Monitor Fleet Health

```python
# Integrate into monitoring dashboard
while True:
    health = echo.analyze_fleet_health(lookback_hours=1)
    
    status_icon = "🟢" if health['status'] == 'healthy' else "🟡" if health['status'] == 'degraded' else "🔴"
    
    print(f"{status_icon} Fleet: {health['total_incidents']} incidents, "
          f"Trend: {health['incident_trend']}")
    
    if health['status'] == 'critical':
        print("⚠️  CRITICAL - Check recommendations")
        for rec in health['recommendations'][:3]:
            print(f"   {rec}")
    
    time.sleep(60)
```

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────┐
│                ECHO ORCHESTRATOR                         │
│                                                          │
│  autonomy_iteration() every 60 seconds:                 │
│    1. Monitor tools & hung agents                       │
│    2. Check context health                              │
│       └─ External verifier (Layer 2)                    │
│          └─ Report to Psychologist                      │
│    3. PERIODIC: Analyze fleet patterns                  │
│       └─ Psychologist (Layer 3)                         │
│          ├─ Pattern analysis                            │
│          ├─ Consensus pair evaluation                   │
│          ├─ Systemic issue detection                    │
│          └─ Governance recommendations                 │
└─────────────────────────────────────────────────────────┘
         │                          │
         ▼                          ▼
    ┌──────────────────┐    ┌─────────────────────┐
    │  TOOL SHED       │    │  PSYCHOLOGIST       │
    │ (Resource Pool)  │    │ (Fleet Governor)    │
    └──────────────────┘    │                     │
                            │ • Incident reports  │
                            │ • Pattern analysis  │
                            │ • Consensus pair    │
                            │ • Systemic fixes    │
                            │ • Governance        │
                            └─────────────────────┘
                                   │
                                   ▼
                            ┌─────────────────────┐
                            │ CONSENSUS PAIR      │
                            │                     │
                            │ • Evaluator A       │
                            │ • Evaluator B       │
                            │ • Vote on incidents │
                            └─────────────────────┘


<!-- BLOCK_SEPARATOR -->

# Architecture Diagram

> **TAGS**: technical_architecture/implementation (1.00), security/temporal (0.70), state_management/architecture (0.30)

> **TYPE**: detail

```

---

## Key Features

✅ **Pattern Detection**: Automatically classifies hallucination types  
✅ **Root Cause Analysis**: Analyzes context snapshots to understand why  
✅ **Consensus Voting**: Two evaluators prevent false positives  
✅ **Systemic Governance**: Fleet-wide fixes, not just individual patches  
✅ **Transparency**: Full audit trail of all incidents and decisions  
✅ **Escalation**: Human review for complex cases  
✅ **Self-Healing**: System corrects itself proactively  
✅ **Scalable**: Works across multiple agents/businesses  

---

## Future Enhancements

**Phase 1** (Current): Pattern detection & governance  
**Phase 2**: ML-based root cause analysis  
**Phase 3**: Predictive hallucination prevention  
**Phase 4**: Agent-specific coaching (help agents improve)  
**Phase 5**: Cross-business governance (sync patterns across HaiberDyn industries)  

---

**This system embodies the principle**: *Individual agents heal themselves, but the system heals itself too.*

