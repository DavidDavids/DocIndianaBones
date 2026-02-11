<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/RESEARCH_METHODOLOGY_BROAD_TO_NARROW.md
PROCESSED: 2026-01-17T16:55:27.102463
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: logic_flows/implementation (1.00), business_vision/philosophy (0.30), ai_compatibility/architecture (0.40)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Research Methodology: Broad-to-Narrow Discovery Process

**Purpose**: Documented method for conducting empirical research—whether human or machine—that starts with broad exploration and narrows systematically to specific conclusions.

**Context**: Applied to Qwen quantized models + Kael + HDI agents. Not cloud models.

---

## Core Principle

Real research discovers what's actually true, not what you already assume. Starting broad prevents confirmation bias. Narrowing prevents premature conclusions.

**Universal Structure**:
```
BROAD → OBSERVE → PATTERNS → HYPOTHESIS → TEST → NARROW → VERIFY
```

---

## Phase 1: BROAD (Scope Expansion)

### Goal
Understand the entire landscape before making assumptions.

### Process

**1. Define the Domain**
- What problem are we investigating?
  - For us: "What constrains Qwen quantized models?" 
  - For you: "What breaks at 7B/14B scale?"
  - For Kael: "Where does drift occur in quantized reasoning?"

**2. Gather Existing Knowledge**
- What do others know about this domain?
  - Search papers/blogs on Qwen quantization
  - Find patterns in similar work
  - Note what's explicitly NOT documented
  - Identify assumptions vs. facts

**3. List All Potential Variables**
- What could influence outcomes?
  - Model size (7B, 14B, 32B?)
  - Quantization type (INT4, INT8, mixed?)
  - Prompt structure (how format affects output?)
  - Inference time constraints?
  - Token budget per response?
  - Latency vs. accuracy tradeoffs?
  - Context window effectiveness?
  - **List everything. No filtering yet.**

**4. Identify Measurement Points**
- How would you know if a variable matters?
  - Define what "broken" means
  - Define what "working" means
  - What's observable? What's testable?
  - What can you measure without bias?

**Output from Phase 1**: A landscape map with variables, unknowns, and measurement approaches

---

## Phase 2: OBSERVE (Data Collection)

### Goal
Gather real data without forcing it to fit your expectations.

### Process

**1. Passive Observation**
- Test without interference
- Run Kael + Qwen across baseline scenarios
- Record what naturally happens
- Note surprises (these matter most)

**2. Active Observation**
- Vary one variable at a time
- Watch what changes, what doesn't
- Test boundary conditions
  - When does MEG-3 start failing?
  - Where does EBG (Empathy Boundary Guard) degrade?
  - What's the latency floor?

**3. Unstructured Data**
- Logs of failures
- Token usage patterns
- Response quality variance
- Edge cases where behavior shifts

**4. Pattern Recognition**
- What happens repeatedly?
- What's random noise vs. signal?
- What correlates with degradation?

**Output from Phase 2**: Raw data showing what actually occurs under different conditions

---

## Phase 3: PATTERNS (Hypothesis Formation)

### Goal
Recognize what the data is telling you.

### Process

**1. Look for Regularities**
- What happens consistently?
- What breaks at predictable points?
- What's independent vs. dependent?

**2. Categorize Behaviors**
- Does Model X behave one way, Model Y another?
- Are failures clustered around certain variables?
- Do some constraints always apply together?

**3. Form Initial Hypotheses**
- NOT conclusions yet
- "When Y happens, X seems to follow"
- "Variable Z affects outcome A but not B"
- "This breaks at 7B but not 14B"

**4. Identify Contradictions**
- Where does your hypothesis fail?
- What doesn't fit the pattern?
- **These are the most important**

**Output from Phase 3**: Candidate patterns + list of things that contradict them

---

## Phase 4: HYPOTHESIS (Tentative Explanation)

### Goal
Form testable claims about why patterns exist.

### Process

**1. State Clearly**
- "Quantization degrades MEG-3 LRB-4 because [reason]"
- "Kael's drift pattern [X] occurs when [condition] because [mechanism]"
- "EBG effectiveness at Qwen-7B is limited by [constraint]"

**2. Define Test Conditions**
- What would prove this true?
- What would disprove it?
- Can you create that test?

**3. Specify Boundary**
- When does this apply?
- When does it break?
- What are the limits?

**4. Link to Mechanism**
- Why would this be true?
- What's the underlying cause, not just correlation?

**Output from Phase 4**: Specific, falsifiable hypothesis with test design

---

## Phase 5: TEST (Empirical Verification)

### Goal
Find out if your hypothesis matches reality.

### Process

**1. Design Tight Test**
- Single variable changed
- Everything else controlled
- Clear pass/fail criteria
- Repeatable 3+ times

**2. Run & Record**
- Document baseline
- Document conditions
- Document results
- Note anomalies

**3. Compare to Prediction**
- Did your hypothesis predict the outcome?
- Did it predict edge cases?
- Did it miss anything?

**4. Adjust or Accept**
- Hypothesis fails → back to Phase 3 (refine pattern)
- Hypothesis holds → move to Phase 6 (narrow)
- Partial success → identify which part holds

**Output from Phase 5**: Test results + confidence level ("This holds in X scenarios, fails in Y")

---

## Phase 6: NARROW (Scope Reduction)

### Goal
Zero in on what actually matters.

### Process

**1. Eliminate Variables**
- Which variables don't affect outcome?
- Which are correlated but not causal?
- Systematically remove non-essential factors

**2. Focus on Failure Modes**
- Don't chase what works perfectly
- Document what breaks
- Understand why it breaks
- Find the threshold

**3. Define Precise Boundaries**
- "This approach works for Qwen-7B but not 14B" → Why?
- "MEG-3 LRB-5 holds at prompt length <500 tokens" → Test it
- "CAP detection fails when latency >100ms" → Measure it

**4. Create Decision Tree**
- If condition A → do X
- If condition B → do Y
- If neither → fallback Z

**Output from Phase 6**: Clear spec of what works where, with specific boundaries

---

## Phase 7: VERIFY (Confirmation Under Variation)

### Goal
Prove your narrow conclusion holds across different conditions.

### Process

**1. Test on New Data**
- Use data NOT from your original research
- Does conclusion still hold?

**2. Vary Conditions Systematically**
- Different Qwen models
- Different quantization approaches
- Different Kael drift patterns
- Different HDI agent configurations

**3. Test Edge Cases**
- Extremes of each boundary
- Combinations of conditions
- Stress scenarios

**4. Document Exceptions**
- Where does conclusion fail?
- Is failure predictable?
- Can you model it?

**Output from Phase 7**: Validated conclusion + documented edge cases + confidence interval

---

## Applied Example: Qwen + MEG-3 Research

### Phase 1: BROAD
**Question**: "How does quantization affect MEG-3 logic hardening?"

**Variables to explore**:
- Model size (7B, 14B)
- Quantization method (INT4, INT8, mixed)
- Prompt engineering approach (direct, structured, few-shot)
- LRB type (testing each of LRB-1 through LRB-7)
- Context complexity (simple vs. complex reasoning tasks)

**Measurement**: Can Qwen produce logically sound outputs that resist self-negation traps?

### Phase 2: OBSERVE
- Run MEG-3 tests on vanilla Qwen-7B-Chat quantized → observe which LRBs hold
- Run same tests on Qwen-14B-Chat quantized → observe differences
- Note where outputs diverge from expected
- Record token usage and latency

### Phase 3: PATTERNS
- "Qwen-7B handles LRB-1 and LRB-2 well but struggles with LRB-5"
- "LRB-6 (double-bind protocol) seems to fail consistently at 7B"
- "Prompt structure matters: few-shot examples help LRB-4 hold"

### Phase 4: HYPOTHESIS
- "INT4 quantization causes LRB-6 to fail because token resolution drops below threshold needed for complex logical nesting"
- Test: Does INT8 perform better? Does longer context help? Does structured prompting compensate?

### Phase 5: TEST
- Qwen-7B-Chat INT4 + structured MEG-3 prompt → measure LRB-6 success rate
- Qwen-7B-Chat INT8 + same prompt → compare
- Document specific failure modes

### Phase 6: NARROW
- "Qwen-7B works with MEG-3 LRB-1 through LRB-4 reliably"
- "LRB-5 requires INT8 or larger model"
- "LRB-6 needs Qwen-14B minimum"
- Practical rule: Use Qwen-7B-INT4 for basic Kael reasoning, escalate to 14B for complex proofs

### Phase 7: VERIFY
- Test on fresh HDI agent scenarios
- Vary Kael's task complexity
- Confirm boundaries hold under real usage

---

## Anti-Patterns: What NOT to Do

❌ **Start with assumption**: "Quantization breaks everything" → This guarantees you miss what actually works

❌ **Cherry-pick data**: Only test favorable scenarios → You won't find real boundaries

❌ **Skip Phase 2 observation**: Jump straight to testing → You'll miss unexpected patterns

❌ **Confuse correlation with causation**: "X and Y happen together" ≠ "X causes Y"

❌ **Stop at first success**: One test passes doesn't mean conclusion is solid → Phase 7 existence proves this

❌ **Ignore edge cases**: "It works in 95% of cases" is not a conclusion if 5% is critical

❌ **Document assumptions as facts**: "Quantization reduces reasoning quality" needs evidence, not assumption

---

## Output Requirements

After completing all 7 phases, you have:

1. **Landscape Map** (Phase 1): What we don't know
2. **Raw Data** (Phase 2): What actually happened
3. **Pattern Analysis** (Phase 3): What the data suggests
4. **Testable Hypothesis** (Phase 4): Why it might work that way
5. **Test Results** (Phase 5): Whether hypothesis matched reality
6. **Precise Specs** (Phase 6): Exactly what works where
7. **Validated Conclusions** (Phase 7): What we can rely on

---

## For Qwen + Kael Specifically

**Research Questions to Answer**:
1. Which MEG-3 LRBs remain effective at Qwen-7B INT4?
2. Which degrade, and at what specific point?
3. What prompt structure compensates best?
4. What's the practical latency/quality tradeoff?
5. Where do we hit Jetson 64GB memory limits?
6. Can we detect when we're approaching LRB failure?

**Success Criteria**:
- Document which MEG components work reliably on Qwen-7B
- Identify which constraints matter (model size, quantization, prompt structure)
- Provide decision tree: Given constraint X, use strategy Y
- Find practical boundaries we can program around

---

## Key Insight

The research process is the same whether it's human scientists or machine agents. The difference is you can iterate faster and collect more data. But the logic is identical:

- Start broad, end narrow
- Let data guide conclusions, not assumptions
- Test boundaries, not just successes
- Document failures as carefully as wins
- Verify everything before shipping

This prevents the pattern we've seen before: jumping to "optimized" conclusions that turn out to be built on false assumptions.

---

**Start**: Define the problem precisely  
**Middle**: Gather real data without bias  
**End**: Precise specs with documented boundaries

Everything else is execution.

