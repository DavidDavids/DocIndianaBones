<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/architecture/README.md
PROCESSED: 2026-01-17T16:55:28.386774
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/architecture (1.00), logic_flows/implementation (0.70), state_management/requirements (0.30)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# HaiberDyn Architecture Documentation

## Overview
This folder contains the foundational architecture documents for the HaiberDyn multi-agent ecosystem. These documents define the vision, roles, hierarchy, constraints, governance, and substrate that all agents operate within. They serve as the constitutional layer of the system — stable, intentional, and designed to prevent drift across time, models, and implementations.

This README provides a human-friendly introduction at the top and agent-oriented guidance below. Both audiences rely on this folder for clarity, alignment, and continuity.

---

# 1. Purpose of This Folder

## For Humans
This directory exists to:
- Provide a clear, stable description of the HaiberDyn ecosystem
- Document the roles and responsibilities of each agent type
- Define the substrate and governance model
- Establish constraints and safety boundaries
- Serve as the reference point for future collaborators and maintainers

These documents are not code.  
They are the architectural truth that code and agents must follow.

## For Agents
Agents must use this folder to:
- Understand their role and mission
- Stay aligned with system constraints
- Reference the hierarchy and governance model
- Maintain continuity across tasks and sessions
- Avoid drift, hallucination, or role confusion

Agents must treat these documents as authoritative.

---

# 2. How Agents Should Use This Folder

## Echo (Overseer / Orchestrator)
Echo must:
- Reference VISION.md before decomposing tasks
- Consult SYSTEM_CONSTRAINTS.md before delegating work
- Use AGENT_HIERARCHY.md to understand authority boundaries
- Update documentation when architecture or processes evolve
- Defer to GOVERNANCE_MODEL.md when ambiguity arises

Echo is responsible for keeping work aligned with these documents.

## Iris (Strategist / Architect)
Iris must:
- Use VISION.md and SUBSTRATE.md to maintain architectural coherence
- Provide strategic guidance to Echo based on these documents
- Ensure long-term reasoning remains aligned with the ecosystem’s intent

Iris is singular and must preserve the integrity of the architecture.

## Task Agents (Workers)
Task agents must:
- Stay within the boundaries defined in SYSTEM_CONSTRAINTS.md
- Follow Echo’s instructions without self-direction
- Avoid modifying architecture documents
- Produce outputs consistent with the ecosystem’s design

Task agents are ephemeral executors, not planners.

## Specialized Agents
Specialized agents must:
- Operate within their domain-specific scope
- Follow Echo’s coordination
- Respect constraints and governance
- Avoid altering architecture or system-wide intent

## Governance Agents (Psychologist + Consensus)
Governance agents must:
- Enforce SYSTEM_CONSTRAINTS.md
- Monitor for drift, hallucination, or inconsistencies
- Require justification when behavior deviates
- Pause agents when safety is uncertain
- Ensure alignment with human intent

Governance applies universally.

---

# 3. How Humans Should Use This Folder

Humans should:
- Read VISION.md to understand the philosophy and long-term direction
- Use SUBSTRATE.md to understand the shared environment agents rely on
- Reference AGENT_HIERARCHY.md to understand how agents relate
- Consult SYSTEM_CONSTRAINTS.md when defining new agents or workflows
- Review GOVERNANCE_MODEL.md to understand how safety is enforced
- Use ADMIN_UI.md to understand how the system will be monitored and controlled

This folder is the anchor for all future development.

---

# 4. Document Map

Below is a summary of each file in this directory:

### **VISION.md**
Defines the purpose, philosophy, and long-term direction of the HaiberDyn ecosystem.

### **SUBSTRATE.md**
Describes the shared operating environment that all agents rely on.

### **ECHO_AGENT.md**
Defines Echo’s mission, responsibilities, and relationship to other agents.

### **AGENT_HIERARCHY.md**
Outlines the full hierarchy of agents and their authority boundaries.

### **ADMIN_UI.md**
Describes the human-facing interface for monitoring and controlling the ecosystem.

### **SYSTEM_CONSTRAINTS.md**
Defines the safety, behavioral, governance, resource, documentation, and communication constraints that all agents must follow.

### **GOVERNANCE_MODEL.md**
Explains how the Psychologist and Consensus agents enforce alignment and safety across the system.

---

# 5. Relationship to the Codebase

This folder defines the **architecture layer**.  
The codebase (GitHub repositories) will define the **implementation layer**.

Agents must treat this folder as:
- The source of truth for roles and responsibilities
- The reference for constraints and governance
- The anchor for long-term alignment

Implementation details may evolve.  
Architecture documents remain stable unless intentionally revised.

---

# 6. Extending This Folder

Future documents may include:
- ARCHITECTURE_OVERVIEW.md  
- AGENT_LIFECYCLE.md  
- TASK_FLOW.md  
- MEMORY_MODEL.md  
- TOOL_SHED.md  
- COMMUNICATION_MODEL.md  

These will be added as the ecosystem grows.

---

# 7. Final Notes

This folder is the backbone of the HaiberDyn ecosystem.  
It ensures that humans, agents, and code all operate from the same shared understanding.

Agents must reference these documents.  
Humans must maintain them intentionally.  
Governance must enforce them.


