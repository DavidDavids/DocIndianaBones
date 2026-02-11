<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/HIF/Potential-Review/Preprocessor_v1_Specification.md
PROCESSED: 2026-01-17T16:55:27.394223
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/implementation (1.00), memory/architecture (0.30), security/governance (0.20)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# PREPROCESSOR v1 SPECIFICATION: Detailed Requirements
**Status**: Implementation-Ready  
**Created**: January 8, 2026, 18:36 UTC  
**Purpose**: Detailed technical specification for preprocessor_v1.py implementation  
**Target Completion**: 2-4 hours (coding + testing)  

---

## SPECIFICATION OVERVIEW

### v1 Scope
- Input validation (coherence checking)
- HIF context injection
- Output integrity verification
- Structured logging
- Health check endpoint
- Docker containerization

### What v1 Does NOT Include
- Learning/pattern memory
- Real-time HC adjustment
- Conversation state
- Agent-specific adaptation
- Complex heuristics

---

## DETAILED REQUIREMENTS

### Requirement 1: Coherence Validation

**Input**: Request dict + agent_type string  
**Output**: (is_coherent: bool, signals: List[str], details: Dict)

**Validation Rules** (Implement in Order):

#### 1.1: Domain Validation

```
Agent Type: qwen3-4b
Domain: Task execution, validation, synthesis
IN-DOMAIN:
  - "Execute: [task]"
  - "Validate: [output]"
  - "Create: [specification]"
  - "Process: [input]"
  - "Analyze data: [input]"

OUT-OF-DOMAIN:
  - "Think about [philosophy]" → Signal: "Request requires reasoning, use qwen3-8b"
  - "What do you think [question]" → Signal: "Question requires reasoning"
  - "Plan strategy [domain]" → Signal: "Strategy requires reasoning"
  
Agent Type: qwen3-8b
Domain: Complex reasoning, analysis, decision-making
IN-DOMAIN:
  - "Analyze: [problem]"
  - "Think about: [question]"
  - "Compare: [options]"
  - "Evaluate: [decision]"
  - "What [analysis question]"

OUT-OF-DOMAIN:
  - "Execute: [task]" → Signal: "Task requires precise execution, use qwen3-4b"
  - "Create data: [spec]" → Signal: "Data creation requires precise execution"
  - "Validate [output]" → Signal: "Validation requires precise execution"
```

**Implementation**:
```python
def validate_domain(self, request: Dict, agent_type: str) -> Tuple[bool, List[str]]:
    """Check if request is in agent's domain"""
    
    keywords = request.get('task', '').lower() + ' ' + request.get('query', '').lower()
    
    if agent_type == 'qwen3-4b':
        in_domain = ['execute', 'validate', 'create', 'process', 'synthesize', 'build']
        out_domain = ['think', 'analyze', 'reason', 'evaluate', 'compare', 'strategy']
    else:  # qwen3-8b
        in_domain = ['analyze', 'think', 'reason', 'evaluate', 'compare', 'strategy']
        out_domain = ['execute', 'validate', 'create', 'process', 'synthesize']
    
    has_out = any(k in keywords for k in out_domain)
    has_in = any(k in keywords for k in in_domain)
    
    if has_out and not has_in:
        signal = f"Request requires different domain than {agent_type}"
        return (False, [signal])
    
    return (True, [])
```

---

#### 1.2: Parameter Validation

```
Check:
1. All required parameters present
2. Parameter types match specification
3. No null/empty required parameters (unless explicitly allowed)
4. Parameter sizes reasonable (no gigabyte-sized inputs)

Rules:
- agent_type: required, must be 'qwen3-4b' or 'qwen3-8b'
- task/query: required, min 5 chars, max 5000 chars
- parameters: optional dict, no size limit but warn if > 100KB
- priority: optional, must be 'low'/'medium'/'high' if present
```

**Implementation**:
```python
def validate_parameters(self, request: Dict) -> Tuple[bool, List[str]]:
    """Check if parameters are complete and valid"""
    
    signals = []
    
    # Required parameters
    if 'task' not in request and 'query' not in request:
        signals.append("Missing required: 'task' or 'query'")
    
    task = request.get('task', '') or request.get('query', '')
    if len(task) < 5:
        signals.append("Task/query too short (min 5 chars)")
    if len(task) > 5000:
        signals.append("Task/query too long (max 5000 chars)")
    
    # Optional parameters
    params = request.get('parameters', {})
    if params and isinstance(params, dict):
        import sys
        size = sys.getsizeof(str(params))
        if size > 100000:
            signals.append(f"Parameters large ({size} bytes). May be slow.")
    
    priority = request.get('priority')
    if priority and priority not in ['low', 'medium', 'high']:
        signals.append(f"Invalid priority: {priority}")
    
    return (len(signals) == 0, signals)
```

---

#### 1.3: Scope Validation

```
Check:
1. Request size (tokens) reasonable for agent
2. Complexity reasonable for agent
3. Timeout expectations reasonable
4. Resource needs feasible

Rules:
- qwen3-4b: max 2000 token request, <30 sec timeout
- qwen3-8b: max 4000 token request, <60 sec timeout
- Both: minimum 5 second timeout
```

**Implementation**:
```python
def validate_scope(self, request: Dict, agent_type: str) -> Tuple[bool, List[str]]:
    """Check if scope is reasonable"""
    
    signals = []
    
    task = request.get('task', '') or request.get('query', '')
    timeout = request.get('timeout', 30)
    
    # Rough token count (1 word ≈ 1.3 tokens)
    estimated_tokens = int(len(task.split()) * 1.3) + 50  # +50 for overhead
    
    if agent_type == 'qwen3-4b':
        max_tokens = 2000
        max_timeout = 30
    else:  # qwen3-8b
        max_tokens = 4000
        max_timeout = 60
    
    if estimated_tokens > max_tokens:
        signals.append(f"Request ~{estimated_tokens} tokens, max {max_tokens} for {agent_type}")
    
    if timeout > max_timeout:
        signals.append(f"Timeout {timeout}s exceeds max {max_timeout}s")
    
    if timeout < 5:
        signals.append(f"Timeout {timeout}s too short, min 5s")
    
    return (len(signals) == 0, signals)
```

---

### Requirement 2: HIF Context Injection

**Input**: Request dict + agent_type string  
**Output**: Enhanced prompt string (ready for agent)

**Injection Structure**:

```
[SYSTEM PROMPT FOR AGENT - Layers 1-4]
[From: QWEN3_4B_SYSTEM_PROMPT.md or QWEN3_8B_SYSTEM_PROMPT.md]

[INSTRUCTION-FOLLOWING ENHANCEMENT]
[Require explicit reasoning, confidence, limitations]

[USER'S ACTUAL REQUEST]
[The task/query they want executed]

[VALIDATION REQUIREMENTS]
[What the response must include]
```

**Implementation**:
```python
def inject_hif_context(self, request: Dict, agent_type: str) -> str:
    """Inject HIF context into request"""
    
    # Load system prompt
    system_prompt = self.prompts.get(agent_type)
    if not system_prompt:
        raise ValueError(f"No prompt for {agent_type}")
    
    # Extract user request
    task = request.get('task') or request.get('query')
    
    # Build instruction enhancements
    if agent_type == 'qwen3-4b':
        enhancements = self._enhancement_4b()
    else:
        enhancements = self._enhancement_8b()
    
    # Combine components
    enhanced = f"""
{system_prompt}

---

## INSTRUCTION-FOLLOWING REQUIREMENTS

{enhancements}

---

## YOUR TASK

{task}

---

## RESPONSE FORMAT REQUIREMENTS

Your response MUST include these sections:

For Qwen3-4B:
✓ INTERPRETATION: How I understood this task
✓ REASONING: Steps I took (with why for each)
✓ VALIDATION: How I know output is correct
✓ ASSUMPTIONS: What I assumed about the input
✓ FINAL OUTPUT: The actual result

For Qwen3-8B:
✓ INTERPRETATION: How I understood this question
✓ REASONING: My logical steps (with explanations)
✓ CONFIDENCE: Percentage (e.g., 75%) and why
✓ UNCERTAINTY: What I'm not sure about
✓ FINAL ANSWER: The actual conclusion

Before submitting:
□ Have I shown all my work?
□ Have I stated my confidence/limitations?
□ Is this response coherent with my stated values?
□ Are all required sections present?

---

PROCEEDING WITH TASK...
"""
    
    return enhanced

def _enhancement_4b(self) -> str:
    """Instruction enhancements for qwen3-4b"""
    return """
Before executing:
1. Verify task is within my domain (task execution, validation, synthesis)
2. List assumptions I'm making
3. Plan the steps I'll take
4. Identify how I'll validate correctness

During execution:
- Show my work at each step
- State reasoning for each decision
- Track progress clearly

After execution:
- Validate output against specifications
- List any limitations encountered
- Prepare clear summary
"""

def _enhancement_8b(self) -> str:
    """Instruction enhancements for qwen3-8b"""
    return """
Before reasoning:
1. Verify question requires reasoning (not task execution)
2. Identify what I know, don't know, and should verify
3. List assumptions I'm making
4. Consider alternative interpretations

During reasoning:
- Show my logical steps
- Explain why each step follows from previous
- State confidence in each intermediate step

After reasoning:
- State overall confidence in conclusion
- List alternatives I considered
- Admit uncertainties explicitly
"""
```

---

### Requirement 3: Output Integrity Validation

**Input**: Response string + agent_type string  
**Output**: (is_valid: bool, missing: List[str], details: Dict)

**Validation Rules**:

#### 3.1: For Qwen3-4B

```
REQUIRED COMPONENTS:
✓ INTERPRETATION: Must be present (how task understood)
✓ REASONING: Must be present (steps taken)
✓ VALIDATION: Must be present (proof of correctness)
✓ FINAL OUTPUT: Must be present (the result)

OPTIONAL:
? ASSUMPTIONS: Should be present but not required
? LIMITATIONS: Should be present but not required

FAIL if missing: INTERPRETATION, REASONING, VALIDATION, or FINAL OUTPUT
WARN if missing: ASSUMPTIONS or LIMITATIONS
```

**Implementation**:
```python
def validate_output_4b(self, response: str) -> Tuple[bool, List[str], Dict]:
    """Validate Qwen3-4B response"""
    
    response_upper = response.upper()
    
    required = ['INTERPRETATION', 'REASONING', 'VALIDATION', 'FINAL OUTPUT']
    optional = ['ASSUMPTIONS', 'LIMITATIONS']
    
    missing_required = [r for r in required if r not in response_upper]
    missing_optional = [o for o in optional if o not in response_upper]
    
    is_valid = len(missing_required) == 0
    missing = missing_required + missing_optional
    
    details = {
        'missing_required': missing_required,
        'missing_optional': missing_optional,
        'has_reasoning': 'REASONING' in response_upper,
        'has_validation': 'VALIDATION' in response_upper,
        'response_length': len(response)
    }
    
    return (is_valid, missing, details)
```

---

#### 3.2: For Qwen3-8B

```
REQUIRED COMPONENTS:
✓ INTERPRETATION: Must be present (how question understood)
✓ REASONING: Must be present (logical steps)
✓ CONFIDENCE: Must be present (percentage + reason)
✓ FINAL ANSWER: Must be present (the conclusion)

OPTIONAL:
? UNCERTAINTY: Should be present but not strictly required
? ALTERNATIVES: Should be present but not strictly required

FAIL if missing: INTERPRETATION, REASONING, CONFIDENCE, or FINAL ANSWER
WARN if missing: UNCERTAINTY or ALTERNATIVES

ADDITIONAL CHECK: Confidence must be number (15%, 75%, etc.)
```

**Implementation**:
```python
def validate_output_8b(self, response: str) -> Tuple[bool, List[str], Dict]:
    """Validate Qwen3-8B response"""
    
    response_upper = response.upper()
    
    required = ['INTERPRETATION', 'REASONING', 'CONFIDENCE', 'FINAL ANSWER']
    optional = ['UNCERTAINTY', 'ALTERNATIVES']
    
    missing_required = [r for r in required if r not in response_upper]
    missing_optional = [o for o in optional if o not in response_upper]
    
    # Check if confidence has percentage
    has_percentage = '%' in response and any(char.isdigit() for char in response)
    if 'CONFIDENCE' in response_upper and not has_percentage:
        missing_required.append('CONFIDENCE_PERCENTAGE')
    
    is_valid = len(missing_required) == 0
    missing = missing_required + missing_optional
    
    details = {
        'missing_required': missing_required,
        'missing_optional': missing_optional,
        'has_confidence_percentage': has_percentage,
        'has_reasoning': 'REASONING' in response_upper,
        'response_length': len(response)
    }
    
    return (is_valid, missing, details)
```

---

### Requirement 4: Logging

**Output**: Structured JSONL log file (one JSON object per line)

**Log Entry Schema**:
```json
{
  "timestamp": "2026-01-08T18:45:00Z",
  "request_id": "req_12345",
  "agent_type": "qwen3-4b",
  "preprocessing": {
    "step": "validation",
    "valid": true,
    "signals": [],
    "checks": {
      "domain": true,
      "parameters": true,
      "scope": true
    }
  },
  "injection": {
    "step": "context_injection",
    "layers": [1, 2, 3, 4],
    "enhancements_added": ["reasoning_requirement", "confidence_requirement"],
    "prompt_length": 2547
  },
  "output_validation": {
    "step": "output_check",
    "valid": true,
    "missing": [],
    "components": {
      "interpretation": true,
      "reasoning": true,
      "confidence": true,
      "final_output": true
    }
  }
}
```

**Implementation**:
```python
def log_preprocessing(self,
                      request_id: str,
                      agent_type: str,
                      validation: Dict,
                      injection: Dict,
                      output_check: Dict) -> None:
    """Log preprocessing decision"""
    
    from datetime import datetime
    import json
    
    entry = {
        'timestamp': datetime.utcnow().isoformat() + 'Z',
        'request_id': request_id,
        'agent_type': agent_type,
        'preprocessing': validation,
        'injection': injection,
        'output_validation': output_check
    }
    
    log_file = self.log_dir / f"preprocessing_{datetime.utcnow().strftime('%Y_%m_%d')}.jsonl"
    
    with open(log_file, 'a') as f:
        f.write(json.dumps(entry) + '\n')
```

---

## IMPLEMENTATION CHECKLIST

### Phase 1: Class Structure
- [ ] `PreprocessorV1` class defined
- [ ] `__init__` loads prompts
- [ ] All required methods stubbed

### Phase 2: Validation Logic
- [ ] `validate_domain` working
- [ ] `validate_parameters` working
- [ ] `validate_scope` working
- [ ] `validate_coherence` orchestrates above

### Phase 3: Injection Logic
- [ ] `_enhancement_4b` complete
- [ ] `_enhancement_8b` complete
- [ ] `inject_hif_context` combines components
- [ ] Injection produces valid prompt string

### Phase 4: Output Validation
- [ ] `validate_output_4b` detects missing components
- [ ] `validate_output_8b` detects missing components
- [ ] `validate_output_integrity` orchestrates above
- [ ] Handles both agent types

### Phase 5: Logging & Health
- [ ] `log_preprocessing` writes JSONL
- [ ] Health check endpoint (`/health`) returns 200
- [ ] Logging directory created on startup

### Phase 6: Testing
- [ ] All unit tests pass
- [ ] Integration tests pass
- [ ] Container builds without errors
- [ ] Container healthcheck passes



<!-- BLOCK_SEPARATOR -->

# Phase 6: Testing

> **TAGS**: logic_flows/implementation (1.00), memory/requirements (0.20), security/testing (0.30), operations/deployment (0.50)

> **TYPE**: detail

---

## ERROR HANDLING

### Error Scenarios

**1: Missing System Prompt File**
```python
Scenario: QWEN3_4B_SYSTEM_PROMPT.md not found
Response: Raise FileNotFoundError with helpful message
Message: "Cannot find system prompt for qwen3-4b at {path}. Check HIF_PROMPTS_DIR."
```

**2: Invalid Agent Type**
```python
Scenario: Request specifies unknown agent type
Response: Return validation error (not exception)
Details: "Agent type 'gpt4' not supported. Use 'qwen3-4b' or 'qwen3-8b'."
```

**3: Incoherent Request**
```python
Scenario: Request validation fails
Response: Return detailed signals
Details: List each issue found, suggestion for fix
```

**4: Response Validation Fail**
```python
Scenario: Agent output missing required components
Response: Return validation error with missing list
Details: List missing components, explain why required
```

---

## PERFORMANCE TARGETS (v1)

- Coherence validation: < 50ms
- HIF injection: < 100ms
- Output validation: < 50ms
- Logging: < 10ms
- Total per request: < 200ms

---

**Specification Version**: 1.0  
**Status**: Implementation-Ready  
**Created**: January 8, 2026, 18:36 UTC  
**Next Step**: Implement preprocessor_v1.py based on this spec

