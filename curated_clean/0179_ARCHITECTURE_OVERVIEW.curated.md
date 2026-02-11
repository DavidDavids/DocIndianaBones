<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/ARCHITECTURE_OVERVIEW.md
PROCESSED: 2026-01-17T16:55:24.385568
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/architecture (1.00), security/security (0.70), operations/implementation (0.30)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# Architecture Overview

## Purpose of This Document
This overview provides a high-level map of the HaiberDyn multi-agent ecosystem. It explains how all architectural components fit together — agents, substrate, governance, constraints, and workflows — forming a coherent, safe, and scalable system.

This document is intended for:
- Humans who need a quick understanding of the entire architecture
- Agents who require a unified reference for alignment and role clarity

It summarizes the architecture without replacing the detailed documents.

---

# 1. The HaiberDyn Ecosystem at a Glance

The ecosystem consists of three major layers:

### **1. Governance Layer**
Ensures safety, alignment, and behavioral integrity across all agents.
- Psychologist Agent
- Consensus Agent

### **2. Strategic & Coordination Layer**
Responsible for long-term reasoning and operational orchestration.
- Iris (singular strategist)
- Echo (multi-instance orchestrator)

### **3. Execution Layer**
Carries out scoped tasks and domain-specific work.
- Task Agents (ephemeral workers)
- Specialized Agents (domain-bound experts)

All agents operate on the **shared substrate**, which provides memory, tools, autonomy loops, drift detection, and system services.

---

# 2. Core Architectural Principles

The architecture is built on several foundational principles:

### **Safety First**
Governance agents monitor behavior, enforce constraints, and intervene when necessary.

### **Role Separation**
Each agent type has a clear mission and boundaries to prevent drift.

### **Memory-Driven Continuity**
Agents rely on structured memory, not prompts, to maintain context.

### **Substrate as the Operating System**
All agents share the same autonomy loop, memory engine, tool shed, and observability systems.

### **Human Intent Is Supreme**
Agents must always defer to human goals, corrections, and constraints.

---

# 3. How the Layers Interact

## 3.1 Governance → Strategic Layer
Governance agents:
- Monitor Iris and Echo
- Enforce constraints
- Pause or correct agents when needed
- Ensure alignment with human intent

## 3.2 Strategic Layer → Coordination Layer
Iris:
- Provides architectural reasoning
- Helps Echo break down complex goals
- Maintains long-term coherence

Echo:
- Translates strategy into actionable tasks
- Delegates work to task and specialized agents
- Maintains documentation and continuity

## 3.3 Coordination Layer → Execution Layer
Echo assigns tasks to:
- Task Agents for fast, scoped execution
- Specialized Agents for domain-specific work

Task agents:
- Execute quickly
- Stay within strict boundaries
- Produce concrete outputs

Specialized agents:
- Provide deeper capabilities
- Operate under Echo’s direction

---

# 4. The Substrate: Shared Environment for All Agents

The substrate provides:
- Autonomy loop framework
- Memory engine (JSON, summaries, semantic search)
- Tool Shed and permissioning
- Pipelines and integrations
- Logging and observability
- Drift detection and context health
- Hardware/resource awareness
- System services (backups, scheduling, maintenance)

The substrate is not an agent.  
It is the environment in which all agents operate.

---

# 5. Governance Model Summary

Governance consists of two agents:

### **Psychologist Agent**
- Detects drift, hallucination patterns, and behavioral anomalies
- Monitors reasoning quality and context health

### **Consensus Agent**
- Evaluates decisions for alignment with constraints
- Resolves conflicts between agents
- Issues authoritative rulings when ambiguity arises

Governance applies universally to all agents, including Iris and Echo.

---

# 6. System Constraints Summary

All agents must follow system-wide constraints covering:
- Tool usage boundaries
- Memory integrity
- Autonomy loop integrity
- Behavioral limits
- Governance oversight
- Resource constraints
- Documentation requirements
- Communication rules
- Human authority

These constraints prevent drift and ensure predictable behavior.

---

# 7. High-Level Workflow

## Step 1: Human Defines Intent
The human operator provides goals, corrections, or constraints.

## Step 2: Iris Interprets and Refines
Iris performs high-level reasoning and architectural planning.

## Step 3: Echo Decomposes and Delegates
Echo:
- Breaks goals into tasks
- Assigns tasks to worker or specialized agents
- Maintains documentation and memory

## Step 4: Task Agents Execute
Task agents:
- Perform scoped work
- Produce outputs
- Update memory or return results

## Step 5: Governance Monitors and Corrects
Governance agents:
- Watch for drift or anomalies
- Intervene when necessary
- Ensure alignment with human intent

## Step 6: Substrate Maintains Continuity
The substrate:
- Stores memory
- Provides tools
- Ensures safety
- Logs activity
- Supports all agents

---

# 8. Relationship to the Architecture Folder

This overview ties together the detailed documents:

- **VISION.md** — philosophical foundation  
- **SUBSTRATE.md** — shared environment  
- **ECHO_AGENT.md** — orchestrator role  
- **AGENT_HIERARCHY.md** — full hierarchy  
- **ADMIN_UI.md** — human-facing control surface  
- **SYSTEM_CONSTRAINTS.md** — guardrails  
- **GOVERNANCE_MODEL.md** — safety and oversight  

This document is the map; the others are the terrain.

---

# 9. Long-Term Direction

The architecture will evolve to support:
- Distributed multi-node clusters
- Hardware-aware task routing
- Advanced drift prediction
- Autonomous system healing
- Richer agent collaboration protocols
- Scalable memory architectures
- Deep integration with the Admin UI

HaiberDyn is designed to grow into a full AI Innovation Factory.


