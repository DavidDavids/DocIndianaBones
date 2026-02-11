<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/MASTER_USE_CASES.md
PROCESSED: 2026-01-17T04:30:17.420676
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/implementation (1.00), logic_flows/architecture (0.80), state_management/operations (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# HaiberDyn Memory – Master Use Case Index

## Purpose
This document defines the complete set of memory‑related use cases that drive the HaiberDyn Memory subsystem.  
These use cases describe *what the system must remember*, *why it must remember it*, and *how that memory supports agent behavior*.

This is the source of truth for memory requirements across:
- personal agents (e.g., Iris)
- operational agents (Echo, TaskWorker, Analyst)
- customer‑facing agents
- knowledge‑driven agents
- conversational agents

Each use case links to a dedicated file with detailed requirements, memory implications, safety rules, and implementation notes.


<!-- BLOCK_SEPARATOR -->

# Memory Domains

## 1. Personal Memory
Human‑grade continuity between a personal agent and a specific user.

Includes:
- identity & biography  
- preferences & dislikes  
- emotional patterns  
- long‑term continuity  
- implicit commitments  
- personal history  
- relationship modeling  

Folder: `PersonalMemory/`

---

## 2. Operational Memory
Memory required for agents to work together, coordinate tasks, and maintain system‑level continuity.

Includes:
- task tracking  
- deadlines  
- project state  
- agent‑agent commitments  
- workflow context  

Folder: `OperationalMemory/`

---

## 3. Business Memory
Memory required for customer‑facing interactions, commitments, and legally binding statements.

Includes:
- customer commitments  
- verbal contracts  
- compliance logging  
- auditability  
- risk‑relevant utterances  

Folder: `BusinessMemory/`

---

## 4. Knowledge Memory
Memory required for document ingestion, fact extraction, semantic search, and RAG.

Includes:
- document metadata  
- extracted facts  
- semantic embeddings  
- cross‑document relationships  
- long‑term knowledge retention  

Folder: `KnowledgeMemory/`

---

## 5. Interaction Memory
Memory required for conversational continuity, tone, and behavioral modeling.

Includes:
- conversation history  
- tone adaptation  
- behavioral patterns  
- interaction style  
- user‑specific communication norms  

Folder: `InteractionMemory/`


<!-- BLOCK_SEPARATOR -->

# How to Use This Structure

1. **Start with this master file** to understand the domain layout.  
2. **Navigate into each domain folder** to explore detailed use cases.  
3. **Each use case file contains:**
   - Description  
   - Trigger conditions  
   - Expected behavior  
   - Memory requirements  
   - Storage layer mapping (HOT/WARM/COLD)  
   - Safety rules  
   - Implementation notes  
   - Open questions  

4. **Architecture decisions must reference these use cases.**  
5. **Implementation tasks must map back to these use cases.**  
6. **Agents should load this index first, then drill down.**


