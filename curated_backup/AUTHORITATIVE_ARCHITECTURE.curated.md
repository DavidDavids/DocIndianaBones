<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/AUTHORITATIVE_ARCHITECTURE.md
PROCESSED: 2026-01-17T04:30:17.976941
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.80), security/governance (0.20)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# AUTHORITATIVE_ARCHITECTURE.md
## HaiberDyn System Definition & Critical Constraints

**Last Updated**: December 24, 2025  
**Authority Level**: HIGHEST  
**Type**: Consolidated authoritative facts  
**Status**: Read this before every session  

---

## I. TARGET & VISION

### Primary Objective
**Smaller models operating smarter** (NOT wearable computing)

- Design for **efficiency**: 3-4B models doing 70B-equivalent work
- Design for **capability**: right tool for right task via routing
- Design for **autonomy**: no cloud dependency during operation
- Wearables are consequence, not driver

### Design Principles
- Task-aware routing: DeepSeek 1.3B (precision), Qwen 3B (reasoning)
- Every decision asks: "Does this make small models smarter?"
- Code assumes distributed Substrate, not monolithic single-machine

---

## II. INFRASTRUCTURE HIERARCHY (Current → Future)

### Layer 1: Laptop (NOW)
```
ASUS G17
├─ Processor: AMD
├─ GPU: Radeon + NVIDIA RTX 4070 (8GB VRAM)
├─ RAM: 16GB
├─ Storage: 1TB SSD
└─ Status: Full Substrate instance + development
```

### Layer 2: Jetson AGX Orin (~1 week, arriving)
```
├─ GPU: NVIDIA Ampere (64GB memory)
├─ Compute: 275 TFLOPS
├─ Power: 15W-60W configurable
└─ Status: Secondary infrastructure, distributed APIs
```

### Layer 3: Storage (End of month, TBD)
- Not execution capacity
- Knowledge base persistence layer
- Confetti encryption integration point
- Status: DESIGNED, needs verification

### Layer 4: Datacenter (Months out, TBD)
- Where hemispheric specialization operates
- Cloud-level multi-model coordination
- Status: ASPIRATIONAL, not immediate

---

## III. CRITICAL SYSTEM STATUS (Designed vs Implemented vs Verified)

### FAISS Vector Search
- Status: **✅ VERIFIED WORKING**
- Phase: B.1 complete, 116/116 tests passing
- Use: Semantic similarity search (interim until Substrate RAG)
- Bridge: Tagging taxonomy will move data to Substrate

### Whoosh Full-Text Indexing
- Status: **✅ VERIFIED WORKING**
- Phase: A.2 complete
- Use: Keyword search
- Notes: Works alongside FAISS (3-layer indexing)

### Polaris MCP Interface
- Status: **🔴 UNVERIFIED - LIKELY BROKEN**
- Designed: As Substrate memory interface
- Implemented: Code exists
- Problem: NO connection to `substrate.memory` namespace
- Risk: Don't assume it works

### Confetti Encryption
- Status: **🔴 UNVERIFIED - CRITICAL BLOCKER**
- Designed: Encrypt KB before cloud upload
- Implemented: Basic Fernet cipher exists
- Problem: Integration with cloud storage unverified
- Blocking: Cannot upload KB without verification
- Need: End-to-end test (local → encrypted → cloud → recover)

### Substrate (Full System)
- Status: **❓ UNKNOWN - NEEDS ASSESSMENT**
- Designed: Phase_3_KNOWLEDGE_INJECTION_DESIGN.md describes RAG layer
- Implemented: Code exists
- Problem: Integration status unknown
- Priority: Critical for Phase 0 continuation

### Hemispheric Component (Component 4)
- Status: **🔵 DEACTIVATED - ASPIRATIONAL**
- Design: Solid, worth preserving
- Code: KEEP intact, DO NOT ACTIVATE
- For: Future datacenter infrastructure only
- Risk: Keep deactivated to prevent aspiration mixing into ops

---

## IV. KNOWLEDGE & PROCESSES

### Knowledge Tagging Taxonomy
- Status: **CREATED & PINNED** (KNOWLEDGE_TAGGING_TAXONOMY.md)
- Purpose: Bridge to Substrate RAG, organize knowledge
- Use: Every document/chunk gets tagged during assessment
- Format: ID (CATEGORY-###), Type, Criticality, Topics, Dependencies

### Authority Hierarchy
1. **AUTHORITATIVE-CHAT** (user statements in conversation) - HIGHEST
2. **ARCHITECTURAL** (vision documents)
3. **PROTOCOL** (partnership processes)
4. **IMPLEMENTATION** (working code)
5. **REFERENCE** (analysis/research)
6. **HISTORICAL** (previous attempts) - LOWEST

### Critical Process Rule
> "Chat prompts are authoritative knowledge"
- Capture user statements immediately
- Tag as AUTHORITATIVE-CHAT with date/context
- Takes precedence over docs
- Machine-readable for future Substrate injection

### Distributed Architecture Assumption
- ✅ Code now assumes Substrate can cross machine boundaries
- ✅ Laptop + Jetson communicate via APIs (not shared state)
- ✅ Don't design for monolithic single-machine state
- Timeline: Design now, implement after Jetson online

---

## V. VERIFICATION REQUIREMENTS (Before Relying On)

**Cannot assume something works just because**:
- Code exists
- Design document exists
- Previous session mentions it

**Must verify**:
- Polaris → Test substrate.memory connection
- Confetti → Test full encryption + cloud + recovery cycle
- Substrate → Define and test critical interfaces
- Any integration between components

---

## VI. NEXT SESSION CHECKLIST

Before starting work:
- ✅ Read this file (authority)
- ✅ Review OPERATIONAL_STATE.md (current position)
- ✅ Read WORK_CONTRACT.md (constraints)
- ✅ Understand: hemispheric is deactivated/aspirational
- ✅ Remember: chat statements take precedence
- ✅ Flag: Polaris/Confetti/Substrate are unverified

---

## VII. IMMEDIATE BLOCKERS & DECISIONS

### Before Phase_0 Batch 2:
Choose ONE:
1. **Verify Critical Path First** - Test Polaris, Confetti, Substrate
2. **Document Gaps First** - Create verification checklist
3. **Proceed with Caution** - Tag unverified systems, verify in Batch 3

### Before KB Upload:
- ✅ Confetti must be verified end-to-end
- ✅ Cloud storage integration must work
- ✅ Recovery process must be tested

### When Jetson Arrives (~1 week):
- Plan distributed Substrate setup
- Test API communication between laptop/Jetson
- Verify small model routing works at scale

---

**Status**: AUTHORITATIVE - Use for all decisions  
**Git**: Pinned, committed Dec 24, 2025  


