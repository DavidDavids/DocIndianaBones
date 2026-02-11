<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/INFRASTRUCTURE_CONSTRAINTS.md
PROCESSED: 2026-01-17T16:55:26.712952
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.70), state_management/temporal (0.30)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# INFRASTRUCTURE_CONSTRAINTS.md
## Layered Infrastructure & Capability Matrix

**Date**: December 24, 2025
**Type**: OPERATIONAL CONSTRAINT DOCUMENT
**Authority**: From AUTHORITATIVE_STATEMENTS_DEC24.md
**Critical**: Yes - affects all implementation decisions

---

## CURRENT STATE: December 24, 2025

### Layer 1: Laptop (Development/Current)
**Status**: ✅ Active NOW
**Capacity**: Limited
**Arrival**: Already here
**Components**:
- Single Substrate instance
- Local task execution
- Development environment
- Testing platform

**What Runs Here**:
- ✅ Laptop-compatible components (Phase 4 Components 1-3, 6)
- ✅ Local task system
- ✅ Learning loop
- ❌ Multi-model orchestration (aspirational only)
- ❌ Hemispheric consensus (aspirational only)

**Constraints**:
- Memory: Limited
- CPU: Single machine
- Storage: Local SSD
- Network: Local dev network

---

### Layer 2: Jetson (Enhanced Compute)
**Status**: ⏳ ARRIVING TODAY (December 24, 2025)
**Capacity**: Better than laptop, still constrained
**Arrival**: This week
**Components**:
- Specialized compute device
- Can handle increased workload
- GPU acceleration possible
- Separate from laptop

**What Runs Here** (TBD - to be decided):
- ✅ Computational-intensive tasks
- ✅ Distributed Substrate instance
- ❌ Hemispheric components (still aspirational)
- Possibly: Model inference for certain domains

**New Capability with Jetson**:
- ✅ Distributed Substrate (laptop ↔ Jetson communication)
- ✅ Load balancing between machines
- ✅ Task routing based on capability

**Constraints**:
- Still single machine
- Still limited compared to datacenter
- Two machines communicating (new complexity)

---

### Layer 3: Storage Infrastructure
**Status**: ⏳ ARRIVING END OF MONTH (~December 31, 2025)
**Capacity**: Solves storage bottleneck, not execution bottleneck
**Arrival**: ~December 31, 2025
**Components**:
- Persistent storage system
- Knowledge base infrastructure
- Document/data indexing

**What Changes**:
- ✅ Can store more facts/chunks
- ✅ Knowledge indexing possible
- ✅ Substrate knowledge backend
- ❌ Doesn't increase execution capacity
- ❌ Doesn't enable hemispheric (still computational constraint)

**Constraints**:
- Solves one problem (storage)
- Doesn't solve execution scaling

---

### Layer 4: Datacenter (Future/Aspirational)
**Status**: ❌ NOT ARRIVING SOON
**Capacity**: Cloud-level resources
**Arrival**: TBD - months out, dependent on project scale
**Components**:
- Distributed across multiple machines
- Cloud-level compute
- Parallel model execution
- Geographic distribution possible

**What Becomes Possible**:
- ✅ Hemispheric specialization (finally executable)
- ✅ Multi-model consensus (analytical + contextual)
- ✅ Parallel query routing
- ✅ Scale-to-need execution
- ✅ Geographic redundancy

**What's Required**:
- Large infrastructure investment
- DevOps/deployment expertise
- Monitoring/observability
- Cost management

**Timeline**: Unknown - not to be assumed

---

## CRITICAL INSIGHT: DISTRIBUTED SUBSTRATE

**New Understanding from User** (December 24, 2025):
> "Substrate should be able to be a DISTRIBUTED framework so it can cross machine boundaries"

**This means**:
- ✅ Substrate instances on laptop, Jetson, and datacenter talk to each other
- ✅ Task routing works across machines
- ✅ Knowledge synchronization across layers
- ✅ Graceful scaling: can start on laptop, add Jetson, add cloud
- ❌ NOT building monolithic Substrate on each machine

**Design Implication**:
```
Laptop Substrate ←→ Jetson Substrate ←→ Cloud Substrate (future)
       (tasks)          (compute)          (hemispheric)
```

**Code Implication**:
- Components should NOT assume single-machine execution
- Should be location-independent
- Should route to appropriate layer based on capability
- Should fail gracefully if higher layers unavailable

---

## WHAT RUNS WHERE (Current State)

### Laptop (NOW - December 24)
| Component | Status | Notes |
|-----------|--------|-------|
| Task System | ✅ Operational | Core execution engine |
| Learning Loop | ✅ Operational | Metrics and tuning |
| Admin UI | ✅ Operational | Monitoring/control |
| Component 1a: Metadata | ✅ Operational | Temporal awareness |
| Component 2: Confidence Decay | ✅ Operational | Domain-aware decay |
| Component 3: Query Router | ✅ Operational | Query classification |
| Component 4a: Escalation | ✅ Operational | Smart escalation rules |
| Component 4b: Model Selection | ✅ Operational | Advisory (single model) |
| Component 5: Staleness Escalation | ✅ Operational | Workflow management |
| Component 6: Context Injection | ✅ Operational | Temporal context |
| Component 4: Hemispheric | ❌ DEACTIVATED | Aspirational, code kept |
| Dual Model Consensus | ❌ DEACTIVATED | Aspirational |

### Jetson (ARRIVING TODAY)
- Not yet in use, capacity TBD
- Will operate as enhanced compute layer
- Distributed Substrate coordination

### Datacenter (FUTURE - MONTHS OUT)
- Component 4: Hemispheric (WHEN becomes operational)
- Multi-model consensus
- All aspirational components

---

## TAGGING STRATEGY (For This Work)

**Tags to apply during Phase_0 assessment**:
- `[BUILD-NOW]` - Operational on laptop NOW
- `[JETSON-READY]` - Can run on Jetson (waiting for hardware)
- `[DATACENTER-ONLY]` - Hemispheric, consensus, aspirational
- `[DEACTIVATED]` - Code exists, intentionally not used
- `[DISTRIBUTED-DESIGN]` - Assumes Substrate is distributed
- `[SINGLE-MACHINE]` - Assumes monolithic Substrate (may need refactoring)

---

## DEVELOPER GUARDRAILS

**When writing/reviewing code**:

❌ **Don't do**:
- Assume single machine execution
- Build hemispheric logic that's active (only in deactivated section)
- Write code that depends on datacenter resources
- Embed datacenter assumptions in operational code

✅ **Do**:
- Design for distributed execution
- Mark deactivated components clearly
- Keep aspirational code isolated
- Default to laptop capability as minimum
- Design graceful degradation (if Jetson unavailable, laptop handles it)

---

## WHEN THINGS CHANGE

**If Jetson arrives and is integrated**:
- Update "ARRIVING TODAY" → "OPERATIONAL"
- Document which components moved to Jetson
- Update task routing rules
- Test distributed Substrate communication

**If storage arrives (end of month)**:
- Update knowledge backend assumptions
- Document what can now be persisted
- Update indexing strategies

**If datacenter becomes available**:
- THEN and ONLY THEN activate hemispheric components
- Update all distributed routing
- Enable multi-model consensus
- Re-baseline performance metrics

---

## NEXT SESSION CHECKLIST

**Before ANY coding work**:
1. Read this file (infrastructure state)
2. Read AUTHORITATIVE_STATEMENTS_DEC24.md (latest constraints)
3. Ask: "What infrastructure am I coding for?"
   - Laptop only? (most code now)
   - Laptop + Jetson? (after Jetson arrives)
   - Laptop + Jetson + cloud? (months out, aspirational only)
4. Tag code/docs accordingly
5. Code accordingly

---

**Status**: PINNED - Ready for reference
**Authority**: From user direction, December 24, 2025
**Git Status**: Committed and pushed (before exploration)


