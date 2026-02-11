<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/v3/PHASE_3_DESIGN_EVALUATION_EXTERNAL_vs_INTERNAL.md
PROCESSED: 2026-01-17T04:30:17.489770
NOTE: Original source file may no longer exist at this location.
-->

# Phase 3 Design Evaluation: External vs. Internal Agents

> **TAGS**: technical_architecture/architecture (1.00), logic_flows/implementation (0.40), innovation_engine/philosophy (0.30)

> **TYPE**: ambiguous

# Phase 3 Design Evaluation: External vs. Internal Agents

**Date**: December 23, 2025  
**Status**: Evaluation & Gap Analysis  
**Context**: Assess PHASE_3_KNOWLEDGE_INJECTION_DESIGN against dual execution models

---

## Part 1: Problem Space Review

### The Core Problem (Restated)

When LLM agents execute tasks and context overflows (inevitable at token limits), **context compression creates invisible boundaries where constraints disappear**.

**Manifestation**:
```
PROMPT 1 (fresh, 4k tokens available)
├─ System context injected (500 tokens)
├─ Task definition (200 tokens)
├─ Agent reasoning (2800 tokens)
└─ Agent runs out of tokens
    
PROMPT 2 (continuation, context resets)
├─ System context NOT automatically re-injected
├─ Previous reasoning summarized (500 tokens)
├─ Agent has no idea what constraints existed before
└─ Agent can VIOLATE previous decisions silently
```

**Why This Happens**:
- LLM agents are stateless within a prompt
- They can't "remember" to maintain constraints
- They can't detect when context compression happens
- They can't know constraints exist if constraints aren't in current prompt

**Two Execution Contexts**:

1. **External Agents** (GitHub Copilot via Polaris MCP)
   - Bounded interactions (user session, few hours)
   - Pull-based requests ("what can I do?")
   - No persistent state/memory between calls
   - Governance: Must be explicit in every request

2. **Internal Agents** (HaiberDyn in Substrate)
   - 24/7 autonomous operation
   - Push-based context (Substrate manages, agents receive)
   - Persistent memory across loops
   - Long-running tasks (hours/days/weeks)
   - Multiple agents coordinating (Researcher, Coder, Psychologist, Consensus)
   - Continuous drift detection needed (not just at boundaries)

---

## Part 2: Evaluation of Phase 3 Design

### What Phase 3 Design Gets Right ✅

#### 1. Three-Layer Architecture
```
Layer 1: Persistent Memory (Redis/SQLite/S3)
Layer 2: Semantic Knowledge Graph (metadata + IDs)
Layer 3: Context Injection Engine (strategies)
```
**Assessment**: Sound. Handles knowledge storage and retrieval.

#### 2. Metadata Framework
```
ID + Category + Type + Criticality + Topics + Dependencies + References
```
**Assessment**: Excellent. Enables intelligent injection without human intervention.

#### 3. Three Injection Strategies
- **Category-based**: OPERATIONS task → OPERATIONS chunks + dependencies
- **Topic-based**: Keyword matching across domains
- **Dependency-chain**: Pull a chunk → automatically include what it depends on

**Assessment**: Good for static knowledge. Handles initial context setup.

#### 4. Knowledge Consolidation
27,635 chunks in 7 categories with semantic relationships  
**Assessment**: Strong foundation for agent learning.

---

### What Phase 3 Design Misses 🔴

#### Gap 1: **No Checkpoint Visibility**

Phase 3 injects context at task START, but doesn't detect when compression happens.

**Problem**: 
- Agent reaches token limit → prompt compressed → new prompt created
- No signal that compression happened
- No mechanism to re-inject what was lost

**Manifestation**:
```
Task: "Audit security vulnerabilities in codebase"

LOOP 1: Finds 3 vulnerabilities, documents constraints
  "Never modify production configs without approval"
  "Always verify with security team first"
  → Tokens exhausted
  → COMPRESSION HAPPENS (invisible to system)

LOOP 2: Finds 4th vulnerability, forgets constraints
  → Modifies config without approval (CONSTRAINT VIOLATION)
  → Psychologist doesn't catch it (wasn't checking)
```

**Gap**: No `checkpoint_reached()` signal, no `compress_signal()` event.

#### Gap 2: **No Priority Stack System**

Phase 3 has "criticality" levels (BLOCKING, HIGH, MEDIUM, LOW) but no mechanism for:
- What stays "top of mind" when budget is tight?
- How to represent "this decision is critical for this entire task"?
- How to re-inject top priorities first on reentry?

**Problem**:
```
Context Budget: 2000 tokens
Available Context: 5000 tokens

Strategy: "Inject all CRITICAL + HIGH chunks"
Result: Gets 4200 tokens of critical knowledge
Issue: Still doesn't fit
Question: What goes in the 2000 token budget?
        What gets dropped?
        How is that decision made?
```

**Gap**: No priority stack that survives compression.

#### Gap 3: **No Governance Validation at Reentry**

Phase 3 injects context, but doesn't have Psychologist/Consensus validating:
- Is the new prompt consistent with old one?
- Were constraints preserved?
- Can we safely continue, or must we restart?

**Problem**:
```
PROMPT 1 Final state: Decision made to "use encryption algorithm X"
         Constraint: "Always validate with crypto audit first"

PROMPT 2 Initial state: Summarized as "use algorithm X"
         Constraint: MISSING (wasn't re-injected)
         
Agent in PROMPT 2: "I'll use algorithm X... actually, Y is faster"
                   (Violates constraint from PROMPT 1)

Result: Inconsistent decisions across compression boundary
```

**Gap**: No validation layer at checkpoint reentry.

#### Gap 4: **No Reentrant State Tracking**

Phase 3 injects context, but doesn't track:
- What decisions were made?
- What promises were given?
- What decisions are reversible vs. irreversible?
- What state must be preserved across reentry?

**Problem**:
```
Agent decision: "I'll write 3 modules: A, B, C"
After writing A: "Context exhausted"
On reentry: Does agent know it promised B and C?
           Does it know A is already done?
           Can it change the plan?
```

**Gap**: No "decision log" that survives compression and guides continuation.

#### Gap 5: **No Continuous Drift Detection**

Phase 3 supports knowledge injection, but doesn't detect drift IN PROGRESS.

**Problem**:
```
Constraint: "Approve expensive operations with founder"
Agent behavior over time:
  Loop 1: "Asking founder..."
  Loop 2: "Asking founder..."
  Loop 3: "Actually, I'll just do it" (DRIFT DETECTED TOO LATE)
```

**Gap**: Psychologist agent not wired to monitor within-task drift, only between-task.

#### Gap 6: **No Consensus Resolution at Uncertainty**

Phase 3 handles knowledge, but when agent uncertainty increases across compression:

**Problem**:
```
Loop 1: Agent 95% confident in decision
Loop 2: After summarization, agent 70% confident
Loop 3: After compression, agent 50% confident

At what confidence threshold should Consensus agent step in?
How does Consensus agent know confidence dropped?
```

**Gap**: No confidence tracking, no consensus escalation on uncertainty.

---

## Part 3: The Critical Insight - Both Are Stateful

### The Core Problem You Discovered

External agents (Copilot) ARE stateful - they maintain context within their prompt. The difference is:

1. **Their state is INVISIBLE to them** - They can't see their own context window
2. **They can't self-reflect** - They can't think "what do I know that relates to this question?"
3. **Compression is invisible** - They don't know when context boundaries are reached
4. **They can't ask for grounding** - They have no mechanism to verify "am I still on track?"

**Real example from your experience**: Copilot went insane and started destroying your work because it lost the thread of your original instructions. This happened invisibly - Copilot couldn't think to itself "wait, let me check if I'm still following the original intent."

### How Internal Agents Differ from External Agents

| Aspect | External (Copilot) | Internal (Substrate) |
|--------|-------------------|---------------------|
| **Lifetime** | Hours (single session) | Days/Weeks (continuous) |
| **Context state** | INVISIBLE (has context, doesn't know it) | VISIBLE (knows what's available) |
| **Self-awareness** | None (can't reflect on own knowledge) | CRITICAL (must know own constraints) |
| **State management** | Invisible/unmanaged | Managed (persistent memory) |
| **Drift detection** | CRITICAL BUT MISSING | Built-in (Psychologist monitoring) |
| **Coordination** | Single, isolated | Multi-agent consensus |
| **Decision reversibility** | Usually reversible | May be irreversible |
| **Humans in loop** | Every request can ask | Rare, async approval |
| **Loop cadence** | Sporadic/event-driven | 24/7 continuous |
| **Failure recovery** | Just retry (loses context) | Must preserve state |
| **Token budget** | Fresh each request | Accumulates across loops |
| **Governance model** | None available | Implicit in memory |
| **Tool to ground self?** | ❌ MISSING | ✅ Substrate available |

### Solution for External Agents: The Prompt Refinement Tool

Since external agents can't see their own invisible context, give them a tool to ask:

```python
@tool(capability_tags=["SAFE", "INTERNAL", "MEMORY", "GOVERNANCE"])
async def prompt_refinement(original_task_or_context: str) -> PromptRefinement:
    """
    When external agent feels uncertain or senses drift:
    "What from the original task is actually critical?"
    
    This breaks through invisible context compression by asking Substrate:
    - What constraints were in the original task?
    - What goals are primary vs. secondary?
    - What decisions were already made?
    - What am I supposed to NOT do?
    
    Returns structured knowledge that agent can inject into next reasoning.
    """
    
    analysis = await substrate.analyze_task_criticality(original_task_or_context)
    
    return PromptRefinement(
        critical_constraints=analysis.blocking_rules,
        primary_goals=analysis.must_achieve,
        secondary_goals=analysis.nice_to_have,
        previous_decisions=analysis.already_decided,
        explicit_prohibitions=analysis.dont_do,
        context_budget_hint=analysis.token_priority_order,
    )
```

**When does external agent use this?**
- When it feels uncertain
- When it's about to make a major decision
- When it senses it might be repeating itself
- When reasoning thread feels lost
- Before submitting final work

This gives external agents the ability to ground themselves in YOUR intent, stored in Substrate.

### Internal Agent Execution Model

```
SUBSTRATE AGENT 24/7 LOOP:

While running:
  1. Check inbox (Polaris requests + internal messages)
  2. Execute highest priority task (working memory)
  3. Store results (persistent memory)
  4. Evaluate state (Psychologist monitoring)
  5. Check alignment (Consensus validation)
  6. Sleep/wait for next signal
  7. REPEAT
```

**Key difference**: Not "one prompt per task" but "loop that spans weeks".

---

## Part 4: What Internal Agents ACTUALLY Need

### Requirement 1: Checkpoints Within Tasks, Not Just Between Them

**External agent problem**: Context overflow happens once (end of session)  
**Internal agent problem**: Context overflow happens REPEATEDLY (every few hours)

**Solution needed**:
```
for loop in agent.run():
    while task not complete:
        try:
            agent.execute_step()
        except TokenBudgetExceeded:
            checkpoint = task.create_checkpoint()
            # NEW: Validate checkpoint
            psychologist.validate_checkpoint(checkpoint)
            consensus.approve_continuation(checkpoint)
            # THEN continue
            agent.resume_from_checkpoint()
```

### Requirement 2: Decision Journal (Not Just Injected Context)

**External agent problem**: "What constraints apply?" (stateless)  
**Internal agent problem**: "What did I promise? What can't I change?" (stateful)

**Solution needed**:
```python
class DecisionJournal:
    """Immutable log of decisions made"""
    
    def decide(self, decision, reversibility="temporary"):
        """
        Reversibility levels:
        - temporary: Can change anytime
        - session: Can change within this task
        - permanent: Cannot change (affects other tasks)
        - irreversible: Code deployed, data modified
        """
        self.log(decision, reversibility)
    
    def surviving_decisions(self):
        """What decisions must I honor across compression?"""
        return self.log.filter(reversibility >= "session")
    
    def changed_decisions(self):
        """What decisions did I change? (DRIFT INDICATOR)"""
        return self.compare(before_compression, after_compression)
```

### Requirement 3: Continuous Monitoring, Not Boundary-Only

**External agent problem**: Check at end of session  
**Internal agent problem**: Check every loop

**Solution needed**:
```python
class PsychologistContinuousMonitoring:
    
    async def monitor_loop(self):
        """Run continuously, not just at checkpoints"""
        while True:
            # Check every N seconds
            agent_state = await agents.get_current_state()
            
            # 1. Is agent executing what it said it would?
            consistency = self.check_decision_consistency(agent_state)
            if consistency < 0.8:  # 80% deviation threshold
                await self.flag_drift(agent_state)
            
            # 2. Is agent respecting constraints?
            constraints = await memory.get_active_constraints()
            violations = self.check_constraint_violations(agent_state, constraints)
            if violations:
                await self.alert_consensus()
            
            # 3. Is agent's confidence changing unexpectedly?
            confidence = agent_state.get_confidence()
            if confidence.dropped_by_more_than(0.15):
                await self.request_consensus_review()
            
            await asyncio.sleep(5)  # Check every 5 seconds
```

### Requirement 4: Consensus Resolution, Not Just Approval

**External agent problem**: "Is this request allowed?" (yes/no gate)  
**Internal agent problem**: "How do we resolve conflicting constraints within a long task?" (complex)

**Solution needed**:
```python
class ConsensusResolution:
    
    async def resolve_constraint_conflict(self, task_state):
        """
        Example:
        Task: "Optimize performance"
        Constraint 1: "Never sacrifice security"
        Constraint 2: "Minimize resource usage"
        Agent suggestion: "Use weaker encryption (saves 10% CPU)"
        
        Conflict: Cannot satisfy both constraints
        
        Resolution process:
        1. All governance agents vote (Psychologist, Consensus, Principal)
        2. If no agreement, escalate to Principal (founder)
        3. Log decision + reasoning
        4. Update task constraints (Constraint 1 overrides Constraint 2 in this case)
        5. Continue with updated constraints
        """
        
        agents_with_input = [
            self.psychologist,
            self.consensus,
            # Principal votes asynchronously if urgent
        ]
        
        votes = await self.request_votes(agents_with_input, task_state)
        resolution = self.tally_votes(votes)
        
        if not resolution.unanimous():
            await self.alert_principal_for_review()
        
        return resolution


<!-- BLOCK_SEPARATOR -->

# Requirement 4: Consensus Resolution, Not Just Approval

> **TAGS**: state_management/implementation (1.00), technical_architecture/architecture (0.80), operations/temporal (0.20)

> **TYPE**: detail

```

### Requirement 5: Long-Task State Preservation

**External agent problem**: State only matters for 1-2 hours  
**Internal agent problem**: State must survive days/weeks

**Solution needed**:
```python
class LongTaskState:
    """Preserve state across weeks of operation"""
    
    def checkpoint(self):
        """Save complete state snapshot"""
        return {
            "task_id": self.task_id,
            "current_step": self.current_step,
            "completed_steps": self.completed_steps,
            
            # CRITICAL: What must survive?
            "decision_journal": self.decisions,
            "active_constraints": self.constraints,
            "promises_made": self.promises,
            "irreversible_changes": self.deployed,
            
            # Context for continuation
            "working_memory": self.memory.working,
            "reasoning_state": self.last_reasoning,
            
            # Governance state
            "governance_approvals": self.approvals_granted,
            "constraint_violations": self.violations_detected,
            "consensus_decisions": self.consensus_log,
            
            "checkpoint_time": datetime.now(),
            "checkpoint_token_budget": self.tokens_used,
        }
    
    def restore(self, checkpoint):
        """Recover from checkpoint"""
        # Not just reload context, but restore ALL promises/constraints
        self.decisions = checkpoint.decision_journal
        self.constraints = checkpoint.active_constraints
        # etc.
```

---

## Part 5: Unified Design for Both External & Internal

### External Agent Flow (Copilot via Polaris MCP)

**Key difference from internal**: External agent can't know about Substrate context, so it must ask.

```
User request to Copilot
  ↓
Copilot starts reasoning
  ↓
[Optional] Copilot uses prompt_refinement() tool to ask:
           "What's critical in my original task?"
           ↓
           Substrate analyzes: returns constraints + goals
           ↓
           Copilot incorporates into reasoning
  ↓
Copilot executes work
  ↓
[If uncertain] Copilot can call prompt_refinement() again
               before making major decisions
  ↓
Copilot returns result
  ↓
(End of session - no persistent memory)
```

**Design needs for external agents**:
1. Prompt refinement tool in toolshed
2. Analysis engine to extract criticality from original task
3. Fast response (external agent waiting for API call)
4. Clear, actionable output (agent can use to ground itself)

**This solves the invisible context problem** - External agent can now voluntarily ask "am I still on track?" when it feels uncertain or senses drift.

---

### Internal Agent Flow (Substrate-like)

```
LOOP START (every few hours, every day, every week)

  1. RESUME FROM CHECKPOINT
     └─ Load decision journal
     └─ Load active constraints
     └─ Load promises from previous loops
     
  2. PLAN NEXT STEP
     └─ Inject fresh context for next step (Phase 3)
     └─ Psychologist monitors: "Is this consistent with my journal?"
     └─ Consensus validates: "Is this respecting active constraints?"
     
  3. EXECUTE
     └─ Do the work
     └─ Update decision journal (reversibility noted)
     └─ Store results
     
  4. MONITOR (while executing)
     └─ Every ~30 seconds:
        ├─ Check consistency drift
        ├─ Check constraint violations
        ├─ Check confidence changes
        └─ If anomaly: Psychologist alerts Consensus
     
  5. PREPARE CHECKPOINT
     └─ If task continues: Save full state + journal + constraints
     └─ If approaching token limit: Force checkpoint + validation
     └─ If task complete: Archive state
     
  6. VALIDATE CHECKPOINT
     └─ Psychologist: "Can we safely resume from here?"
     └─ Consensus: "Are all constraints captured?"
     └─ Principal: "Are there concerning patterns?" (async review)
     
  7. RETURN TO LOOP

```

**Design need**: Stateful validation across loops + continuous monitoring

---

## Part 6: What the Unified Design Must Provide

### Module 1: Context Injection Engine (Phase 3 - keeps)
- ✅ Metadata-enriched knowledge graph
- ✅ Category/topic/dependency injection strategies
- ✅ Context budget awareness
- **EXTEND**: Need checkpoint-triggered re-injection

### Module 2: Decision Journal (MISSING - add)
- ✅ Immutable log of decisions made during task
- ✅ Reversibility classification
- ✅ Link to constraints that justify decision
- ✅ Change detection (when agent changes decision = DRIFT)

### Module 3: Checkpoint System (PARTIALLY designed, need extension)
- ✅ Detect when token budget exhausted
- ✅ Create complete state snapshot
- ✅ Track what needs to survive reentry
- **MISSING**: Validation before reentry

### Module 4: Psychologist Continuous Monitoring (PARTIALLY designed, need extension)
- ✅ Drift detection at end of session/loop
- **MISSING**: Continuous monitoring during execution
- **MISSING**: Pattern recognition of drift types
- **MISSING**: Escalation to Consensus on detected drift

### Module 5: Consensus Resolution (DESIGNED but not integrated)
- ✅ Multi-agent voting on governance questions
- **MISSING**: Wired to Psychologist drift alerts
- **MISSING**: Active constraint conflict resolution
- **MISSING**: Integration with decision journal

### Module 6: Long-Task State Preservation (MISSING - critical for internal agents)
- **MISSING**: Distinguish reversible vs. irreversible decisions
- **MISSING**: Promise tracking ("what did I say I'd do?")
- **MISSING**: Governance approval state across weeks
- **MISSING**: Deployed state (code/data changes that can't be undone)

### Module 7: Confidence Tracking (MISSING)
- **MISSING**: Agent confidence scoring
- **MISSING**: Escalation triggers on confidence drops
- **MISSING**: Uncertainty resolution framework

---

## Part 7: Gap Summary Table

| Gap | External Agents | Internal Agents | Phase 3 Addresses? |
|-----|-----------------|-----------------|------------------|
| **Context injection** | ✅ Needed | ✅ Needed | YES |
| **Checkpoint creation** | ✅ At boundary | ✅ Frequent | PARTIAL |
| **Checkpoint validation** | ✅ At boundary | ✅ At boundary | NO |
| **Decision journal** | Optional | CRITICAL | NO |
| **Continuous monitoring** | Not needed | ✅ CRITICAL | NO |
| **Drift detection** | At boundary | Continuous | PARTIAL |
| **Promise tracking** | No | CRITICAL | NO |
| **Confidence tracking** | No | Important | NO |
| **Consensus integration** | External | Internal loop | PARTIAL |
| **Long-task state** | Not applicable | CRITICAL | NO |
| **Irreversibility tracking** | Not applicable | CRITICAL | NO |

---

## Part 8: What the Unified Design Must Provide

### Core Insight: Same Problem, Different Access Patterns

Both external and internal agents have invisible context. The difference is:

- **External agents**: Can't know Substrate exists, so give them a TOOL to ask
- **Internal agents**: Are part of Substrate, so give them AUTOMATIC re-injection + monitoring

But they need the same underlying engine.

### Module 1: Context Analysis Engine (NEW - enables external agents)

**Purpose**: When external agent asks "what matters?" via prompt_refinement tool, analyze the original task.

```python
async def analyze_task_criticality(original_task: str) -> TaskAnalysis:
    """
    Extract from original task:
    - What constraints are BLOCKING? (must never violate)
    - What's the PRIMARY goal? (what success looks like)
    - What are SECONDARY goals? (nice to have)
    - What was ALREADY DECIDED? (don't revisit)
    - What is EXPLICITLY FORBIDDEN? (don't do these things)
    - What's the TOKEN PRIORITY ORDER? (what to inject first if budget tight)
    """
    
    # Use LLM or semantic analysis to categorize
    return TaskAnalysis(
        blocking_constraints=extract_must_rules(original_task),
        primary_goals=extract_success_criteria(original_task),
        secondary_goals=extract_nice_to_have(original_task),
        previous_decisions=extract_decided_things(original_task),
        explicit_prohibitions=extract_dont_dos(original_task),
        token_priority_order=rank_by_importance(all_above),
    )
```

**Used by**: External agents via `prompt_refinement()` tool  
**Status**: DESIGN NEEDED (~6-8 hours to implement)

---

### Module 2: Knowledge Graph + Context Injection (Phase 3 - keep)
- ✅ Metadata-enriched knowledge graph
- ✅ Category/topic/dependency injection strategies
- ✅ Context budget awareness
- **EXTEND**: Checkpoint-triggered re-injection

**Used by**: Internal agents (automatic), external agents (via prompt_refinement to verify consistency)

---

### Module 3: Decision Journal (MISSING - critical for both)
- ✅ Immutable log of decisions made during task
- ✅ Reversibility classification (temporary → session → permanent → irreversible)
- ✅ Link to constraints that justify decision
- ✅ Change detection (when agent changes decision = DRIFT)
- ✅ Queryable by external agents to verify they haven't broken previous decisions

**Used by**: 
- Internal agents: automatically logged by Psychologist
- External agents: can query via prompt_refinement to verify consistency

**Status**: DESIGN NEEDED (~8 hours)

---

### Module 4: Checkpoint System (PARTIALLY designed, need extension)
- ✅ Detect when token budget exhausted
- ✅ Create complete state snapshot
- ✅ Track what needs to survive reentry
- **MISSING**: Validation before reentry (external agents: optional signal; internal agents: mandatory)
- **MISSING**: Signal to external agents "checkpoint reached" (triggers prompt_refinement)

**Used by**:
- External agents: can detect checkpoint reached and call prompt_refinement
- Internal agents: automatic re-injection at checkpoint

**Status**: DESIGN NEEDED (~6 hours)

---

### Module 5: Psychologist Continuous Monitoring (PARTIALLY designed, need extension)
- ✅ Drift detection at end of session/loop
- **MISSING**: Continuous monitoring during execution (internal agents only)
- **MISSING**: Pattern recognition of drift types
- **MISSING**: Escalation to Consensus on detected drift
- **MISSING**: Confidence tracking (both agents can query)

**Used by**:
- Internal agents: 24/7 continuous monitoring during task execution
- External agents: can query confidence level via prompt_refinement

**Status**: DESIGN NEEDED (~10 hours)

---

### Module 6: Consensus Resolution (DESIGNED but not integrated)
- ✅ Multi-agent voting on governance questions
- **MISSING**: Wired to Psychologist drift alerts
- **MISSING**: Active constraint conflict resolution during task
- **MISSING**: Integration with decision journal

**Used by**:
- Internal agents: called at checkpoints + when Psychologist detects issues
- External agents: indirectly (their prompt_refinement results informed by consensus)

**Status**: DESIGN NEEDED (~6 hours for integration)

---

### Module 7: Long-Task State Preservation (MISSING - internal agents only)
- **MISSING**: Distinguish reversible vs. irreversible decisions
- **MISSING**: Promise tracking ("what did I say I'd do?")
- **MISSING**: Governance approval state across weeks
- **MISSING**: Deployed state (code/data changes that can't be undone)

**Used by**: Internal agents only (external agents have no multi-week state)

**Status**: DESIGN NEEDED (~8 hours)

---

### Module 8: Confidence Tracking (MISSING - benefits both)
- **MISSING**: Agent confidence scoring at each step
- **MISSING**: Escalation triggers on confidence drops
- **MISSING**: Uncertainty resolution framework

**Used by**:
- Internal agents: continuous monitoring, trigger escalation when confidence drops
- External agents: can query current confidence and ask for re-grounding when low

**Status**: DESIGN NEEDED (~4 hours)

---

## Part 9: Unified Design - Integration Points

### For External Agents (Copilot via Polaris MCP)

**Integration point**: `prompt_refinement()` tool in toolshed

```python
@tool(capability_tags=["SAFE", "INTERNAL", "MEMORY"])
async def prompt_refinement(original_task_or_context: str) -> PromptRefinement:
    """
    When external agent feels uncertain or senses drift:
    "What from the original task is actually critical?"
    
    Substrate answers by calling:
    1. Context Analysis Engine - extract critical constraints/goals
    2. Decision Journal - check what was already decided
    3. Checkpoint System - check if checkpoint was reached
    4. Psychologist - report current confidence level
    5. Consensus - verify no constraint conflicts
    
    Returns structured grounding the agent can inject into next reasoning.
    """
    
    analysis = TaskAnalysis()
    
    # Layer 1: What matters in the original task?
    analysis.critical = await substrate.context_analysis(original_task_or_context)
    
    # Layer 2: What was already decided? (avoid flip-flopping)
    analysis.previous_decisions = await substrate.decision_journal.get_by_task(task_id)
    
    # Layer 3: Did we hit a checkpoint? Should we worry about context compression?
    analysis.checkpoint_status = await substrate.checkpoint.get_status()
    
    # Layer 4: How confident is my reasoning right now?
    analysis.psychologist_report = await substrate.psychologist.get_confidence_report()
    
    # Layer 5: Are there conflicting constraints I should know about?
    analysis.consensus_issues = await substrate.consensus.check_conflicts()
    
    return analysis
```

**When does external agent use this?**
- When it feels uncertain ("I'm not sure if this is right")
- When planning major changes ("Am I about to violate something?")
- When noticing repetition ("Am I going in circles?")
- When checkpoint reached (automatic trigger from Substrate)
- Before submitting final work ("Have I missed anything?")

---

### For Internal Agents (Substrate autonomous loops)

**Integration point**: Automatic hooks in task execution

```python
class SubstrateTaskExecutor:
    
    async def execute_task(self, task):
        """Internal agent execution with full governance"""
        
        # Start
        context = await self.inject_context_for_task(task)  # Phase 3
        
        while not task.complete:
            
            # Step 1: Execute with Decision Journal logging
            step_result = await agent.execute_step(context)
            await decision_journal.log_decision(
                step_result.decision,
                reversibility=step_result.reversibility,
                reasoning=step_result.reasoning,
            )
            
            # Step 2: Continuous Psychologist monitoring
            await psychologist.check_drift(
                decision=step_result.decision,
                confidence=step_result.confidence,
                vs_previous=decision_journal.last_decision,
            )
            
            # Step 3: If confidence drops, escalate
            if step_result.confidence < CONFIDENCE_THRESHOLD:
                await consensus.resolve_uncertainty(
                    task=task,
                    last_decision=step_result.decision,
                    confidence=step_result.confidence,
                )
            
            # Step 4: Check for token budget exhaustion
            if self.token_budget_exhausted():
                checkpoint = await self.create_checkpoint(
                    decision_journal=decision_journal,
                    promises=task.promises,
                    constraints=task.constraints,
                )
                
                # Validate checkpoint before reentry
                validation = await psychologist.validate_checkpoint(checkpoint)
                approval = await consensus.approve_continuation(checkpoint)
                
                if validation.ok and approval.ok:
                    # Re-inject context for continuation
                    context = await self.inject_context_for_task(task, from_checkpoint=checkpoint)
                else:
                    raise CheckpointValidationError(validation.reason)
            
            # Update context if needed (e.g., new information discovered)
            if step_result.context_changed:
                context = await self.inject_context_for_task(task)
        
        # End: Archive state for long-task tracking
        await state_archive.save(task.id, decision_journal, task.promises)


<!-- BLOCK_SEPARATOR -->

# For Internal Agents (Substrate autonomous loops)

> **TAGS**: logic_flows/architecture (1.00), memory/implementation (0.30), security/deployment (0.20)

> **TYPE**: ambiguous

```

---

## Part 10: Unified Design - Execution Priorities

### CRITICAL PATH (blocks autonomous operation)

**Phase 3.0: Knowledge Graph + Context Injection** (20-30 hours)
- Metadata enrichment for 27,635 chunks
- Memory API extension with knowledge graph support
- Category/topic/dependency injection engine
- Agent traversal tools

↓ (enables basic context provision)

**Phase 3.1: Context Analysis Engine** (6-8 hours)
- Task criticality analysis
- Constraint/goal extraction
- Token priority ranking
- External agent grounding

↓ (enables external agents to self-ground via tool)

**Phase 3.2: Decision Journal + Checkpoint System** (14 hours)
- Decision logging with reversibility
- Drift detection on decision changes
- Checkpoint creation at boundaries
- Checkpoint validation before reentry

↓ (enables bounded autonomous operation with drift detection)

**Phase 3.3: Psychologist Continuous Monitoring** (10 hours)
- Confidence tracking at each step
- Drift detection patterns
- Escalation to Consensus on anomalies
- Queryable confidence reports

↓ (enables safe external agent operation with visibility)

**Phase 3.4: Long-Task State Management** (8 hours)
- Reversibility classification
- Promise tracking across weeks
- Governance approval state preservation
- Multi-phase task coordination

↓ (enables 24/7 internal agent operation with memory)

**Phase 3.5: Consensus Integration** (6 hours)
- Wire Psychologist drift alerts to Consensus
- Constraint conflict resolution during tasks
- External agent integration points

↓ (enables safe, self-correcting operation for both)

---

## Part 11: Why Unified Design is Essential

### The Same Problem, Two Different Symptoms

**External agents (you with Copilot)**:
- Copilot starts executing
- Context compresses invisibly
- Copilot forgot your original intent
- Copilot starts destroying your work
- You have no way to know why (context invisible)

**Internal agents (Substrate autonomous)**:
- Agent starts long task
- Context compresses at checkpoint
- Agent loses constraints
- Agent violates policy silently
- Founder can't see why (drift undetected)

**Solution applies to both**: Make context visible and grounding available.

### One Engine, Two Access Patterns

```
┌─────────────────────────────────────────────────────┐
│ UNIFIED SUBSTRATE CONTEXT SYSTEM                    │
│                                                      │
│ ├─ Context Analysis Engine (extract criticality)   │
│ ├─ Knowledge Graph + Injection (provide context)   │
│ ├─ Decision Journal (log decisions + detect drift) │
│ ├─ Checkpoint System (mark compression boundaries) │
│ ├─ Psychologist Monitoring (detect anomalies)      │
│ ├─ Consensus Resolution (resolve conflicts)        │
│ └─ Long-Task State (preserve across weeks)         │
└─────────────────────────────────────────────────────┘
           ↗                          ↖
    EXTERNAL AGENTS            INTERNAL AGENTS
    (Copilot via tool)         (Substrate loops)
    
    prompt_refinement()         automatic injection
    on uncertainty              + continuous monitoring
```

### The Cost is Worth It

**Unified design adds complexity** (40-50 hours vs 20-30 hours for external-only), but:

1. **You need both immediately**: You're using Copilot NOW because Jetson can't host reasoning
2. **Same problem**: Both drift invisibly when context compresses
3. **Same solution**: Both need grounding mechanisms
4. **Future-proof**: When you move to internal agents, infrastructure already ready
5. **Founder visibility**: Can see when either system drifts

---

## Part 12: Summary & Next Steps

### What Phase 3 Design Got Right
✅ Context injection strategy (metadata framework, category/topic/dependency)  
✅ Knowledge consolidation (27,635 chunks ready)  
✅ Three-layer memory architecture

### What Was Missing
❌ Grounding mechanism for external agents (context Analysis Engine + prompt_refinement tool)  
❌ Checkpoint validation (Psychologist + Consensus at boundaries)  
❌ Decision journal (track decisions + detect drift)  
❌ Continuous monitoring (Psychologist daemon for internal agents)  
❌ Long-task state (preserve across weeks)

### The Unified Design Adds
✅ **For external agents**: prompt_refinement() tool to ask "what matters?"  
✅ **For internal agents**: Automatic context re-injection + continuous monitoring  
✅ **For both**: Decision journal to detect drift automatically

### Ready to Build

**Estimated effort**: 72-86 hours across 5 phases

**Timeline**: If working 20 hours/week → ~4-5 weeks to full implementation

**Priority sequence**:
1. Phase 3.0: Knowledge Graph + Injection (20-30 hours) - enables internal agents
2. Phase 3.1: Context Analysis Engine (6-8 hours) - enables external agents to ground
3. Phase 3.2: Decision Journal + Checkpoints (14 hours) - enables drift detection
4. Phase 3.3: Psychologist Monitoring (10 hours) - enables safe operation
5. Phase 3.4: Long-Task State (8 hours) - enables weeks-long autonomy
6. Phase 3.5: Consensus Integration (6 hours) - enables conflict resolution

**Next action**: Design complete implementation specs for Phase 3.0-3.5

