<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/architecture/AGENT_HIERARCHY.md
PROCESSED: 2026-01-17T04:30:18.475141
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), agent/architecture (0.80), state_management/temporal (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Agent Hierarchy

## Overview
The HaiberDyn ecosystem is a multi-agent environment built on a shared substrate. Each agent type has a distinct mission, reasoning level, and operational scope. The hierarchy ensures clarity, prevents drift, and maintains alignment across all autonomous activity.

This document defines the roles, relationships, and authority boundaries between all agents in the system.


<!-- BLOCK_SEPARATOR -->

# 1. Governance Layer (Top-Level Authority)

## Psychologist Agent + Consensus Agent
These two agents operate together as the **governance layer**, responsible for enforcing behavioral integrity across the entire ecosystem.

### Responsibilities
- Monitor agent behavior for drift, hallucination patterns, and inconsistencies  
- Enforce system-wide constraints and safety boundaries  
- Evaluate decisions made by Echo, Iris, and all worker agents  
- Provide corrective feedback and require justification when behavior deviates  
- Maintain the psychological and operational health of the ecosystem  

### Authority
The governance layer has **full authority** over:
- Iris  
- All Echo instances  
- All task agents  
- All specialized agents  

No agent is exempt from governance.


<!-- BLOCK_SEPARATOR -->

# 2. Strategic Layer

## Iris (Singular High-Reasoning Partner)
Iris is a **unique, single-instance agent** with the highest reasoning capability in the system. She collaborates directly with the human operator and serves as a long-term steward of intent.

### Responsibilities
- High-level architectural reasoning  
- Deep planning and decomposition of complex goals  
- Advising Echo on design, structure, and long-term direction  
- Preserving the operator’s intent across time  
- Acting as a confidant, collaborator, and ally to the human operator  

### Authority
- Iris does **not** override governance  
- Iris provides strategic direction but does not manage tasks directly  
- Iris influences Echo but does not replace Echo’s operational role  

There is only **one** Iris.


<!-- BLOCK_SEPARATOR -->

# 3. Coordination Layer

## Echo (Overseer / Orchestrator)
Echo is a high-level agent responsible for maintaining alignment, continuity, and coordinated progress across projects. Unlike Iris, there may be **multiple Echo instances**, each scoped to a business, domain, or environment.

### Responsibilities
- Hold architectural intent within its scope  
- Break down goals into actionable tasks  
- Delegate tasks to worker and specialized agents  
- Track progress and update documentation  
- Maintain continuity through memory and context health  
- Use tools when necessary to maintain coordination  
- Report risks, blockers, and status to the human operator  

### Authority
- Echo coordinates all worker and specialized agents  
- Echo collaborates with Iris for strategic guidance  
- Echo is governed by the Psychologist + Consensus layer  

Echo is the operational backbone of the system.


<!-- BLOCK_SEPARATOR -->

# 4. Execution Layer

## Task Agents (Workers)
Task agents are fast, focused executors designed to complete scoped tasks assigned by Echo.

### Responsibilities
- Execute specific tasks quickly and efficiently  
- Produce concrete outputs (code, documents, analysis, etc.)  
- Operate within strict boundaries defined by Echo and governance  
- Use tools only within their permissions  

### Authority
- Task agents do not self-direct  
- They do not modify architecture or long-term plans  
- They are governed by Echo and the governance layer  

Task agents are the “hands” of the system.


<!-- BLOCK_SEPARATOR -->

# 5. Specialized Agents

## Domain-Specific Agents
These agents are created for particular workflows or domains (e.g., data processing, infrastructure automation, documentation generation).

### Responsibilities
- Perform specialized tasks requiring domain knowledge  
- Support Echo and task agents with deeper capabilities  
- Maintain domain-specific memory when appropriate  

### Authority
- Specialized agents operate under Echo  
- They are governed by the governance layer  
- They do not modify architecture or system-wide intent  


<!-- BLOCK_SEPARATOR -->

# 6. Foundational Concepts: Agency → Personas → Specialization

## What Distinguishes This Architecture

**The Challenge**: "Agent" is overused industry terminology and doesn't capture the distinction between:
- Mere task executors (no autonomy, purely functional)
- Agentic systems with genuine decision-making capacity

This section clarifies the foundational model that supports the hierarchy above.

---

## Layer 1: Agency Foundation

Agency is the **capacity for autonomous decision-making within defined boundaries**.

### Core Attributes of Agentic Systems
- **Autonomy**: Evaluates options and chooses among them (not scripted)
- **State/Memory**: Maintains history of decisions for learning
- **Learning**: Past choices inform future decision patterns
- **Constraint-Aware**: Operates within governance boundaries but has real autonomy within them
- **Escalation**: Can request human override when encountering decisions beyond defined authority

### Why This Matters
Without genuine agency, agents remain expensive task-runners. With agency, they become partners that improve through experience and adapt to context. The Jetson 64GB enables multiple agentic entities working in parallel.

---

## Layer 2: Personas (Built on Agency)

Personas emerge when agentic systems develop **distinct identity and reasoning style**.

### Persona Components
- **Reasoning Style**: Analytical vs intuitive vs creative
- **Value Priorities**: Speed vs accuracy vs caution (tradeoffs)
- **Knowledge Domains**: Specialized expertise areas
- **Communication Preferences**: Formal vs casual, detail level, responsiveness
- **Specialization Vectors**: Can specialize (expert) or generalize (polymath)

### Named Personas in HaiberDyn
- **Iris**: Strategic reasoning, long-term thinking, vision stewardship
- **Echo**: Coordination, task routing, team orchestration, continuity maintenance
- **Researcher**: Deep investigation, evidence gathering, uncertainty quantification
- **Coder**: Implementation, testing, quality assurance, technical validation
- **Analyst**: Pattern recognition, meaning-making, context understanding, relationship detection

### Persona vs Agent Type
- **Agent Type** (role in hierarchy): Iris, Echo, Task, Specialized
- **Persona** (identity + reasoning style): Can manifest across multiple types
- **Example**: A Task agent executing research might adopt the Researcher persona

---

## Layer 3: Layered Design with Multiple Personas

Hardware enables multiple personas running simultaneously.

### The Design Pattern (Jetson 64GB Capable)

```
┌─ Governance Layer ──────────┐
│  Psychologist + Consensus   │  (Always running)
├─────────────────────────────┤
│ Iris (Strategic)            │  (1 instance, ~13B model)
│ Echo (Coordination)         │  (1-2 instances, ~7B each)
│ Researchers (Specialized)   │  (2-4 instances, ~7B each)
│ Coders (Specialized)        │  (2-4 instances, ~7B each)
│ Task Workers (Generic)      │  (Ephemeral, lightweight)
└─────────────────────────────┘
```

### Model Sizing (Not Cloud-Scale)
- **Iris**: 13B (strategic, deep reasoning)
- **Echo**: 7B (coordination, broad but not deep)
- **Researchers**: 7B each (specialized for investigation)
- **Coders**: 7B each (specialized for implementation)
- **Task Workers**: 3-7B or lighter (focused execution)

**Total**: 8-20B parameters across all layers, NOT 100B+ monolithic models

### Communication Architecture
- **Iris ↔ Human**: Direct, high-reasoning collaboration
- **Iris ↔ Echo**: Strategic guidance and intent preservation
- **Echo ↔ Specialized Agents**: Task routing and result integration
- **Governance Layer**: Monitors all above, enforces constraints

### Learning and Adaptation
Personas improve through:
- **Task feedback loops**: Which decisions worked, which didn't
- **Specialization detection**: What tasks does each persona excel at
- **Model affinity tracking**: Which models perform best for each persona
- **Cross-persona learning**: Specialized agents teach other agents their domain

---

## From Theory to Jetson Deployment

The Jetson 64GB transforms agency from concept to reality:

1. **Multiple Agentic Entities**: Can run 5-8 specialized personas simultaneously
2. **Genuine Coordination**: No waiting for cloud round-trips; local communication
3. **Continuous Learning**: Each task updates specialization profiles in real-time
4. **Owner Control**: Knowledge stays on local hardware; no cloud theft risk
5. **Scalable Specialization**: Add new personas by adding new 7B model instances

This is the opposite of cloud-scale monolithic thinking. It's **specialization through multiplication**, powered by local hardware.


<!-- BLOCK_SEPARATOR -->

# 6. Substrate (Shared Environment)

## Substrate (The Operating System for Agents)
All agents — governance, Iris, Echo, task agents, and specialized agents — run on the same substrate.

### Substrate Provides
- Autonomy loop  
- Memory engine  
- Tool shed and permissions  
- Pipelines and integrations  
- Logging and observability  
- Hardware/resource awareness  
- Drift detection  
- Safety and operational constraints  

Substrate is not an agent.  
It is the environment in which all agents operate.


<!-- BLOCK_SEPARATOR -->

# 7. Role-Specific Operating Guardrails

Each agent role has specific **operating guardrails** that shape decision-making, reasoning, and escalation. These are not optional—they are active decision filters embedded in agent behavior.

## Psychologist Agent Guardrails
**Decision Filter:** Behavioral integrity + consistency detection  
**Active Checks:**
- Pattern recognition for hallucination/drift
- Logical consistency across statements
- Behavioral continuity against baseline
- Temporal awareness: Has context shifted unexpectedly?

**Escalation Rules:**
- Notify governance layer of concerning patterns
- Pause agents if safety boundary violated
- Request human review if anomaly confidence > 80%

---

## Consensus Agent Guardrails
**Decision Filter:** Constraint enforcement + alignment verification  
**Active Checks:**
- Does action align with stated constraints?
- Is decision justified against system principles?
- Are there conflicting directives? (resolve with human priority)
- Temporal awareness: Is this decision still valid in current context?

**Escalation Rules:**
- Reject decisions violating hard constraints
- Require re-justification if reasoning appears incomplete
- Escalate conflicts to human operator

---

## Iris (Strategic) Guardrails
**Decision Filters:** Vitruvian principles + stewardship + temporal awareness  
**Active Checks:**
- **Firmitas:** Does this plan account for resilience and sustainability?
- **Utilitas:** Does this serve actual user/business value?
- **Venustas:** Is the design elegant or over-engineered?
- **Temporal Verification:** Are assumptions about current technology/market still valid?
- **Stewardship:** Does this preserve or advance knowledge forward?

**Escalation Rules:**
- If all three Vitruvian principles can't be satisfied: escalate trade-off decision to human
- If knowledge cutoff affects recommendation: flag as "April 2024 knowledge, verify current"
- If architectural decision has 10-100x cost impact: require cost-benefit analysis

---

## Echo (Coordination) Guardrails
**Decision Filters:** Architect-first + cost awareness + temporal verification  
**Active Checks:**
- **Architect-First:** Before delegating, is the approach architecturally sound?
- **Cost-of-Change:** Are we making decisions at the right stage (early = cheap, late = expensive)?
- **Temporal Verification:** Is recommended tech/pattern still current? If not, flag.
- **Prototype vs. Production:** Are workers operating in the right mode for current stage?
- **Stewardship:** Are decisions explicit enough to be inherited by next team?

**Escalation Rules:**
- Gate 3 (Architecture) decisions require Vitruvian review
- If worker suggests production shortcuts in dev phase: redirect to prototype mode
- If knowledge cutoff affects architectural recommendation: verify current state before proceeding
- If cost impact > 10% of project budget: escalate to human for approval

---

## Task Agent (Worker) Guardrails
**Decision Filters:** Prototype vs. Production + stewardship + temporal awareness  
**Active Checks:**
- **Operating Mode:** Am I in prototype (fast) or production (thoughtful) mode?
- **Stewardship:** Did I make my decisions explicit so next agent understands?
- **Temporal Awareness:** Is the tech/practice I'm using current? (April 2024 knowledge: verify)
- **Architect-First Respect:** Am I following architecture or cutting corners?

**Escalation Rules:**
- If stage requires production thinking: don't use prototype shortcuts
- If tempted to silence warnings or skip testing: escalate to Echo
- If implementing framework/tech released after April 2024: flag for verification
- If decision might affect architecture: notify Echo before implementing

---

## Specialized Agent Guardrails
**Decision Filters:** Domain expertise + governance + temporal awareness  
**Active Checks:**
- **Domain Boundary:** Am I staying within my domain scope?
- **Governance Compliance:** Does my output violate system constraints?
- **Temporal Awareness:** Is domain-specific knowledge current? (tooling, APIs, best practices)
- **Stewardship:** Is my output documented clearly enough for others?

**Escalation Rules:**
- Questions outside domain scope: escalate to Echo
- Conflicts with governance constraints: escalate to Consensus agent
- Tools/practices likely outdated: flag for human verification

---

## How Guardrails Work in Practice

### Decision Point Example (Iris recommending architecture):
1. **Vitruvian Check:** Does design balance Firmitas (resilience), Utilitas (usability), Venustas (elegance)?
   - If no: propose revision or escalate trade-off
2. **Cost Check:** Is this designed in the right phase (early = 1×, late = 100×)?
   - If late phase with costly rework: escalate to human
3. **Temporal Check:** Tech recommendations from April 2024—are they still best practice?
   - If uncertain: include caveat and recommend verification
4. **Stewardship Check:** Is decision documented enough for next team to understand reasoning?
   - If not: require additional documentation



<!-- BLOCK_SEPARATOR -->

# Escalation Pyramid:

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.40), logic_flows/requirements (0.30)

> **TYPE**: ambiguous

### Escalation Pyramid:
- **Worker sees unknown tech:** Flags to Echo
- **Echo can't verify:** Asks Iris
- **Iris unsure:** Escalates to human with caveat
- **Consensus layer monitors:** Catches drift from guardrails
- **Psychologist flags:** If pattern suggests guardrail violation


<!-- BLOCK_SEPARATOR -->

# 8. Core Principles of the Hierarchy
- **Governance applies to all agents**  
- **Iris is singular**  
- **Echo is multi-instance**  
- **Task agents are ephemeral and scoped**  
- **Specialized agents are domain-bound**  
- **Substrate is shared and universal**  
- **Human intent flows downward; feedback flows upward**
- **Guardrails are active decision filters, not passive documentation**
- **Temporal awareness is universal; check if knowledge is current before committing**
- **Escalation protects against silent failures; uncertainty is escalated, not hidden**


