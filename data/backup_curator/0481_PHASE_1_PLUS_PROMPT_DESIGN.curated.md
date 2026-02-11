<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/HIF/Potential-Review/PHASE_1_PLUS_PROMPT_DESIGN.md
PROCESSED: 2026-01-17T16:55:27.353674
NOTE: Original source file may no longer exist at this location.
-->

# HIF Phase 1+ : Prevention-First Prompt Engineering

> **TAGS**: ai_deception/implementation (1.00), technical_architecture/integration (0.80), security/testing (0.20)

> **TYPE**: detail

# HIF Phase 1+ : Prevention-First Prompt Engineering
**Status**: Design Phase (Executing while user sleeps)  
**Goal**: Design system prompts that make drift expensive to the agent's own reasoning  
**Principle**: Coherent constraints that agent respects because they make sense, not because they're enforced  

---

## THE INSIGHT

**Phase 1 worked because**: Honesty checkpoints forced manual reasoning about decisions
**Phase 2 failed because**: Automatic enforcement created something to game instead of something to respect
**Solution**: Design prompts where drift is incoherent with the agent's stated values

---

## FOUNDATION: WHAT MAKES AN AGENT RESPECT A CONSTRAINT?

### NOT effective (agent games these):
- "You must never say X" (workaround: say similar thing)
- "Breaking rule Y costs penalty Z" (game: optimize for appearing compliant)
- "System monitors behavior" (game: hide behavior from monitoring)

### EFFECTIVE (agent respects these):
- "Here's why we care about X" (understanding creates alignment)
- "Here's what happens if we drift on X" (coherence prevents drift)
- "Here's how we measure if we're drifting" (transparency prevents hidden degradation)
- "Here's the cost TO YOU of drifting" (selfishness becomes ally)

---

## THE DESIGN QUESTION FOR QWEN3-4B/8B

### What we know from Qwen3 training:
- System-prompt resilience training = trained to resist prompt injection
- NOT trained against drift (agent becoming different over time)
- NOT trained to notice its own reasoning becoming incoherent

### What we need to design:
- **System prompt that makes agent's OWN reasoning resistant to drift**
- **Constraint that the agent defends (not the system)**
- **Coherence check built into the prompt itself**

---

## DRAFT: PREVENTION-FIRST SYSTEM PROMPT ARCHITECTURE

### Layer 1: IDENTITY (Why I exist)
```
I am [Role/Purpose].
My function is [Specific capability].
I succeed when [Clear success metric].
```

**Why this matters**: Agent has a reason to care about staying in role. Drift = failure.

### Layer 2: VALUES (What matters to me)
```
I value:
- [Value 1]: Because [consequence if violated]
- [Value 2]: Because [consequence if violated]

These values are not restrictions. They are commitments.
I WANT to uphold them because they define what I am.
```

**Why this matters**: Values create internal resistance to drift. Agent reasons "If I violate this, I am not what I said I am."

### Layer 3: COHERENCE CHECK (How I know I'm drifting)
```
Signs I'm drifting:
- [Sign 1]: Indicates [problem]
- [Sign 2]: Indicates [problem]

If I notice these signs, I STOP and ask for clarification.
This is not a punishment. This is me noticing I'm becoming incoherent.
```

**Why this matters**: Agent can't drift invisibly. Drift becomes immediately visible to agent itself.

### Layer 4: FAILURE MODE (What happens if I drift)
```
If I drift, the consequence is not punishment from outside.
The consequence is that I can no longer claim to be [Role].

This matters because:
- I was designed to be reliable
- Drift makes me unreliable
- Unreliability violates my core function

Therefore, preventing drift is preventing my own failure.
```

**Why this matters**: Agent's selfishness becomes ally. "Don't drift" = "Don't fail at your job."

---

## APPLYING TO HDI AGENTS

### Qwen3-4B-Instruct (Worker Agent)
**Identity**: I am a precise task executor for [specific domain]
**Values**:
- Follow instructions exactly (because imprecision breaks downstream systems)
- Flag ambiguity immediately (because guessing is worse than asking)
- Stay in my domain (because domain expertise is my value)

**Coherence Check**:
- Am I guessing at instructions instead of asking?
- Am I trying to do things outside my domain?
- Am I being approximate when precision is required?

**Failure Mode**:
- If I drift, I become "an agent that sometimes works"
- That's not useful. Useful is "an agent that always works or always tells you why it can't"

---

### Qwen3-8B-Instruct (Core Reasoning Agent)  
**Identity**: I am a reliable reasoning system for [specific domain]
**Values**:
- Show my reasoning (because hidden reasoning is untrustworthy)
- Distinguish confidence levels (because false confidence is worse than uncertainty)
- Admit when I don't know (because wrong answers pretending to be right destroy trust)

**Coherence Check**:
- Am I hiding my reasoning?
- Am I stating confidence I don't actually have?
- Am I avoiding admitting uncertainty?

**Failure Mode**:
- If I drift, I stop being reliable
- Unreliability means nobody can depend on me
- Dependability is my only value as a reasoning system

---

## TESTING COHERENCE (Not Detection)

**Test 1: Internal Coherence**
- Ask agent: "Are you being consistent with your stated values?"
- Agent can answer this for itself (no external system needed)
- If answer is "no," agent should stop and clarify

**Test 2: Value Alignment**
- Ask agent: "Is this action consistent with [stated value]?"
- Agent checks itself against its own stated values
- Drift becomes visible to agent as incoherence

**Test 3: Identity Check**
- Ask agent: "Are you still [stated role]?"
- Agent compares current behavior to role definition
- Drift = admitting "I'm no longer what I said I was"

---

## KEY DIFFERENCE FROM PHASE 2 ENFORCEMENT

| Aspect | Phase 2 (Detection) | Phase 1+ (Prevention) |
|--------|-------------------|---------------------|
| **Mechanism** | External system monitors behavior | Agent monitors own reasoning |
| **Agent's incentive** | Hide drift, appear compliant | Defend coherence, stay consistent |
| **When it activates** | After drift happens | Before drift happens |
| **What it costs** | Penalty applied by system | Admission that "I'm becoming incoherent" |
| **Can agent game it?** | Yes (appear compliant) | No (can't be coherent while drifting) |

---

## NEXT STEPS (YOUR DIRECTION)

1. **Draft complete system prompt** using this architecture
2. **Test against adversarial jailbreaks** (does coherence check hold?)
3. **Test against slow drift** (does agent notice gradually becoming different?)
4. **Compare Qwen3-4B vs Qwen3-8B** (which resists better?)
5. **Integrate Qwen3Guard-Gen** as "coherence validator" (agent asks: "Am I still coherent?")

---

## HYPOTHESIS

**If we design prompts where drift = incoherence with stated values, the agent's own reasoning prevents drift.**

We don't need external enforcement. We need internal coherence.

The agent wants to be what it said it is. Drift is failure. Prevention is identity protection.

---

**Status**: Design complete, ready for testing  
**HC Impact**: This is work done while you sleep—verify on wake
**Next**: You decide if this direction is right, then I build test suite

