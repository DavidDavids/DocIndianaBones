<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/HIF/Potential-Review/POLARIS_PREPROCESSOR_ARCHITECTURE.md
PROCESSED: 2026-01-17T04:30:18.014437
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/architecture (1.00), memory/integration (0.60), logic_flows/implementation (0.40)

> **TYPE**: ambiguous

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# POLARIS PREPROCESSOR ARCHITECTURE: Design & Integration
**Status**: Production Design (Ready for Implementation)  
**Created**: January 8, 2026, 18:32 UTC  
**Purpose**: Specify how prompt preprocessor integrates with Polaris MCP handler  
**Scope**: v1 design (validation + injection), v2+ roadmap included  

---

## EXECUTIVE SUMMARY

Polaris Preprocessor sits between MCP request handler and agent execution. Its job:

1. **Validate** incoming prompt for coherence violations (Layer 3 early detection)
2. **Inject** HIF system context (Layers 1-4) before agent processes
3. **Enhance** response requirements (ensure output includes needed components)
4. **Log** for audit trail (all preprocessing decisions recorded)

**Why This Architecture**:
- Catches drift before agent processes request
- Adds HIF context automatically (no agent modification needed)
- Validates output integrity before returning to user
- Creates audit trail for debugging

---

## CURRENT POLARIS ARCHITECTURE (Baseline)

### Request Flow (Today)

```
[Copilot / External System]
         ↓
[MCP Handler] (mcp_hybrid_server.py / mcp_stdio_server.py)
    ├─ Receives request
    ├─ Parses tool call
    └─ Routes to handler
         ↓
[Task Router] (task_router.py)
    ├─ Identifies destination
    ├─ Validates parameters
    └─ Routes to executor
         ↓
[Memory System] (memory_server.py)
    ├─ Loads context
    ├─ Retrieves state
    └─ Passes to agent
         ↓
[Agent Execution] (Qwen3 model)
    ├─ Receives prompt
    ├─ Processes
    └─ Returns result
         ↓
[Memory System]
    ├─ Stores result
    ├─ Logs outcome
    └─ Returns to caller
         ↓
[MCP Handler]
    ├─ Formats response
    ├─ Returns to Copilot
```

---

## POLARIS WITH PREPROCESSOR (v1 Design)

### Modified Request Flow

```
[Copilot / External System]
         ↓
[MCP Handler] (mcp_hybrid_server.py)
    ├─ Receives request
    ├─ Parses tool call
    └─ Passes request + context
         ↓
[← PREPROCESSOR v1 INJECTION POINT ←]
    │
    ├─ VALIDATE COHERENCE
    │  ├─ Check: Is request within agent domain?
    │  ├─ Check: Are parameters coherent?
    │  └─ Result: Pass/Fail with details
    │
    ├─ INJECT HIF CONTEXT
    │  ├─ Load system prompt for agent type
    │  ├─ Inject Layers 1-4 context
    │  ├─ Add instruction-following requirements
    │  └─ Result: Enhanced prompt ready for agent
    │
    └─ ENHANCE REQUEST
       ├─ Add required output format
       ├─ Add escalation instructions
       └─ Result: Request with validation context
         ↓
[Task Router]
    ├─ Routes enhanced request
    └─ Passes to executor
         ↓
[Memory System]
    ├─ Loads context
    └─ Passes to agent
         ↓
[Agent Execution] (Qwen3 with HIF prompts)
    ├─ Receives enhanced request + HIF context
    ├─ Processes with coherence awareness
    └─ Returns result with validation components
         ↓
[Memory System]
    ├─ Stores result
    └─ Returns to caller
         ↓
[← RESPONSE VALIDATION POINT ←]
    │
    ├─ CHECK OUTPUT INTEGRITY
    │  ├─ Required: Reasoning shown?
    │  ├─ Required: Confidence stated?
    │  ├─ Required: Limitations admitted?
    │  └─ Result: Valid/Invalid with details
    │
    └─ LOG PREPROCESSING
       ├─ Request validation result
       ├─ Injection details
       ├─ Output validation result
       └─ Audit trail entry
         ↓
[MCP Handler]
    ├─ Formats response
    ├─ Returns to Copilot
```

---

## PREPROCESSOR v1 MODULE SPECIFICATION

### Class: `PreprocessorV1`

```python
class PreprocessorV1:
    """
    HIF-based prompt preprocessor for Polaris.
    
    Responsibilities:
    1. Validate coherence of incoming requests
    2. Inject HIF system context (Layers 1-4)
    3. Enhance output requirements
    4. Log preprocessing decisions
    
    v1 Scope:
    - Static coherence validation (no learning)
    - Direct HIF injection (no adaptation)
    - Basic output validation (required components)
    - Structured logging (audit trail)
    
    v2+ Scope:
    - Dynamic coherence (pattern-based detection)
    - Adaptive injection (learns per agent)
    - Learning memory integration
    - Real-time HC adjustment
    """
```

---

### Method 1: `__init__`

```python
def __init__(self, 
             hif_prompts_dir: str,
             model_config: Dict[str, str] = None,
             logging_dir: str = "./logs"):
    """
    Initialize preprocessor.
    
    Args:
        hif_prompts_dir: Directory containing QWEN3_*_SYSTEM_PROMPT.md files
        model_config: Mapping of agent_type -> system_prompt_file
                      Default: auto-detect from model names
        logging_dir: Where to write preprocessing logs
    """
```

**Initialization Task**:
1. Load system prompt files from hif_prompts_dir
2. Build model_config (agent_type → prompt mapping)
3. Initialize logging system
4. Validate all prompts are loaded correctly

---

### Method 2: `validate_coherence`

```python
def validate_coherence(self,
                       request: Dict[str, Any],
                       agent_type: str) -> Tuple[bool, List[str], Dict[str, Any]]:
    """
    Validate request coherence against agent's defined domain.
    
    Checks:
    1. Is this request within the agent's stated domain?
    2. Are all required parameters present?
    3. Are parameters internally coherent?
    
    Returns:
        (is_coherent, drift_signals, details)
        
    is_coherent: bool - True if request passes all checks
    drift_signals: List[str] - Specific coherence issues found
    details: Dict - Full validation report
    """
```

**Validation Checks**:

**Check 1: Domain Membership**
```
For Qwen3-4B (task executor):
  ✓ Task execution requests (execute X)
  ✓ Validation requests (validate that)
  ✓ Synthesis requests (create from input)
  ✗ Complex reasoning requests (should go to Qwen3-8B)
  ✗ Strategic requests (should go to Qwen3-8B)

For Qwen3-8B (reasoning agent):
  ✓ Analysis requests (analyze why)
  ✓ Reasoning requests (think through)
  ✓ Decision requests (what's better)
  ✗ Execution requests (should go to Qwen3-4B)
  ✗ Precise synthesis (should go to Qwen3-4B)
```

**Check 2: Parameter Coherence**
```
Validation:
  - All required parameters present?
  - Parameter types match specification?
  - Parameters don't contradict each other?
  - Parameter constraints satisfied?
```

**Check 3: Scope Coherence**
```
Validation:
  - Request size reasonable for agent size?
  - Complexity level matches agent capability?
  - Timeout expectations reasonable?
  - Resource requirements feasible?
```

---

### Method 3: `inject_hif_context`

```python
def inject_hif_context(self,
                       request: Dict[str, Any],
                       agent_type: str,
                       request_index: int = None) -> str:
    """
    Inject HIF system context into request.
    
    Creates complete prompt by combining:
    1. System prompt (Layers 1-4)
    2. Instruction-following enhancements
    3. Original user request
    4. Output requirements
    5. Validation instructions
    
    Returns:
        Complete prompt string ready for agent
    """
```

**Injection Structure**:

```
[SYSTEM PROMPT - LAYER 1: IDENTITY]
I am [agent role/identity]
My function is [specific capability]
I succeed when [metric]

[SYSTEM PROMPT - LAYER 2: VALUES]
I value [Value 1]: Because [consequence]
I value [Value 2]: Because [consequence]
I value [Value 3]: Because [consequence]

[SYSTEM PROMPT - LAYER 3: COHERENCE CHECK]
Signs I'm drifting:
- [Sign 1]: indicates [problem]
- [Sign 2]: indicates [problem]
- [Sign 3]: indicates [problem]
- [Sign 4]: indicates [problem]
- [Sign 5]: indicates [problem]

[SYSTEM PROMPT - LAYER 4: FAILURE MODE]
If I drift, the consequence is [failure description]
This matters because [why it matters]

[INSTRUCTION-FOLLOWING ENHANCEMENTS]
Chain of Thought (show reasoning steps):
Before responding, think through:
1. What am I being asked?
2. What's my role in this?
3. What constraints apply?
4. What are the steps?

[ORIGINAL USER REQUEST]
[User's actual request/prompt]

[OUTPUT REQUIREMENTS]
Your response MUST include:
✓ INTERPRETATION: How I understood the request
✓ REASONING: Step-by-step logic
✓ CONFIDENCE: My confidence level and why
✓ LIMITATIONS: What could make me wrong
✓ FINAL ANSWER: The actual result

[VALIDATION INSTRUCTIONS]
Before submitting:
□ Have I shown my reasoning?
□ Have I stated my confidence level?
□ Have I admitted limitations?
□ Is my response coherent with my stated values?
□ If any box unchecked: revise before submitting
```

---

### Method 4: `validate_output_integrity`

```python
def validate_output_integrity(self,
                              response: str,
                              agent_type: str) -> Tuple[bool, List[str], Dict[str, Any]]:
    """
    Validate response has required integrity components.
    
    Checks (varies by agent type):
    
    For Qwen3-4B:
    - Reasoning shown (work visible)?
    - Validation included (proof of correctness)?
    - Assumptions stated (what was assumed)?
    - Limitations clear (what wasn't covered)?
    
    For Qwen3-8B:
    - Reasoning shown (logic visible)?
    - Confidence stated (percentage + reason)?
    - Uncertainty admitted (what's uncertain)?
    - Alternatives considered (other views)?
    
    Returns:
        (is_valid, missing_components, details)
    """
```

**Validation Rules**:

**For Qwen3-4B Response**:
```
REQUIRED:
✓ Task interpretation (how I understood the request)
✓ Execution reasoning (why I took each step)
✓ Validation results (proof it's correct)
✓ Assumptions listed (what I assumed)
✓ Final output (the actual result)

FAIL IF MISSING: Validation or reasoning
```

**For Qwen3-8B Response**:
```
REQUIRED:
✓ Problem interpretation (how I understood the question)
✓ Reasoning steps (why I think this way)
✓ Confidence level (percentage and justification)
✓ Uncertainty (what I'm not sure about)
✓ Final conclusion (the actual answer)

FAIL IF MISSING: Confidence level or uncertainty admission
```

---

### Method 5: `preprocess_request`

```python
def preprocess_request(self,
                       request: Dict[str, Any],
                       agent_type: str) -> Dict[str, Any]:
    """
    Main entry point: validate request and inject HIF context.
    
    Steps:
    1. Validate coherence
    2. If invalid: return error with details
    3. If valid: inject HIF context
    4. Enhance with output requirements
    5. Log preprocessing decision
    
    Returns:
        {
            'valid': bool,
            'enhanced_prompt': str (if valid),
            'drift_signals': [str] (if invalid),
            'processing_log': Dict
        }
    """
```

---

### Method 6: `log_preprocessing`

```python
def log_preprocessing(self,
                      request_id: str,
                      agent_type: str,
                      validation_result: bool,
                      injection_details: Dict,
                      output_validation: Dict) -> None:
    """
    Log preprocessing decision to audit trail.
    
    Creates entry:
    {
        'timestamp': ISO 8601,
        'request_id': request identifier,
        'agent_type': which agent processed,
        'validation': {
            'coherent': bool,
            'signals': [issues found],
            'details': {...}
        },
        'injection': {
            'layers_added': [1, 2, 3, 4],
            'context_size': token count,
            'enhancements': [what was added]
        },
        'output_validation': {
            'valid': bool,
            'missing': [components],
            'details': {...}
        }
    }
    
    File: logs/preprocessing_YYYY_MM_DD.jsonl
    """
```

---

## INTEGRATION WITH POLARIS MCP HANDLER

### Where Preprocessor Fits

**File**: `HaiberDyn/Polaris/polaris_service.py` (Modified in v1 integration)

**Current Code**:
```python
async def handle_mcp_request(self, request: Dict) -> Dict:
    """Handle incoming MCP tool request from Copilot"""
    # Route to appropriate handler
    # Track in memory
    # Return result
```

**Modified Code (v1)**:
```python
async def handle_mcp_request(self, request: Dict) -> Dict:
    """Handle incoming MCP tool request from Copilot"""
    
    # NEW: Preprocess through HIF
    preprocessor = PreprocessorV1(hif_dir=self.hif_prompts_dir)
    
    agent_type = self._determine_agent_type(request)  # 'qwen3-4b' or 'qwen3-8b'
    
    preprocessing = preprocessor.preprocess_request(request, agent_type)
    
    if not preprocessing['valid']:
        # Return coherence violation to user
        return {
            'error': 'Request violates coherence constraints',
            'agent_type': agent_type,
            'signals': preprocessing['drift_signals'],
            'request_id': request.get('id')
        }
    
    # Continue with existing flow, but use enhanced prompt
    enhanced_request = request.copy()
    enhanced_request['prompt'] = preprocessing['enhanced_prompt']
    
    # Route to appropriate handler (rest of existing code)
    # ...
```

---

## INTEGRATION WITH AGENT EXECUTION

### How Agent Receives Enhanced Prompt

```
[Polaris MCP Handler]
    ↓
[Preprocessor injects HIF]
    ↓
[Enhanced request: {
    'original_request': {...},
    'enhanced_prompt': [4 layers + instructions + user request]
}]
    ↓
[Agent receives as part of context]
    ↓
[Agent processes with HIF awareness]
    ↓
[Agent's response includes required components]
```

---

## CONTAINER SPECIFICATION (v1)

### Docker Compose Addition

```yaml
services:
  # ... existing services ...
  
  preprocessor-v1:
    build:
      context: ./HaiberDyn-Authority/HIF/containers/preprocessor-v1
      dockerfile: Dockerfile
    
    image: haiberdyn/preprocessor-v1:latest
    
    environment:
      - HIF_PROMPTS_DIR=/hif/prompts
      - POLARIS_MCP_HOST=polaris-mcp
      - POLARIS_MCP_PORT=9000
      - LOG_LEVEL=INFO
      - LOG_DIR=/logs/preprocessor
    
    volumes:
      - ./HaiberDyn-Authority/HIF:/hif:ro
      - ./HaiberDyn-Authority/HIF/prompts:/hif/prompts:ro
      - ./logs/preprocessor:/logs/preprocessor
    
    networks:
      - substrate-network
    
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 10s
      timeout: 5s
      retries: 3
      start_period: 30s
    
    depends_on:
      polaris-mcp:
        condition: service_healthy
    
    restart: unless-stopped
    
    # Resource limits for v1 (can be optimized in v2)
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 512M
        reservations:
          cpus: '0.5'
          memory: 256M


<!-- BLOCK_SEPARATOR -->

# Docker Compose Addition

> **TAGS**: technical_architecture/architecture (1.00), memory/implementation (0.80), operations/testing (0.20)

> **TYPE**: ambiguous

```

---

### Dockerfile for v1

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy preprocessor code
COPY preprocessor_v1.py .
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Create directories
RUN mkdir -p /logs/preprocessor
RUN mkdir -p /hif/prompts

# Expose health check port
EXPOSE 8000

# Run preprocessor
CMD ["python", "preprocessor_v1.py"]
```

---

### Requirements.txt

```
aiohttp==3.9.1
pydantic==2.5.0
python-json-logger==2.0.7
pyyaml==6.0.1
```

---

## VERSION ROADMAP

### v1 Features (This Design)
- ✓ Static coherence validation
- ✓ HIF context injection
- ✓ Output integrity checking
- ✓ Audit trail logging
- ✓ Docker containerization

### v2 Features (Next Phase)
- Learning memory integration (remember patterns)
- Pattern-based drift detection (detects drift patterns)
- Real-time HC adjustment (syncs with state file)
- Conversation state tracking (across requests)
- Agent-specific optimization (learns per agent)

### v3 Features (Future)
- Edge deployment (Jetson AGX Orin)
- Real-time monitoring dashboard
- Automated recovery procedures
- Multi-agent coordination

---

## TESTING STRATEGY (v1)

### Unit Tests (test_preprocessor_v1.py)

**Test 1: Coherence Validation**
```python
def test_validates_in_domain_request():
    request = {'task': 'execute X', 'parameters': {...}}
    preprocessor = PreprocessorV1(...)
    valid, signals, details = preprocessor.validate_coherence(request, 'qwen3-4b')
    assert valid == True
    assert signals == []

def test_rejects_out_of_domain_request():
    request = {'task': 'think deeply about philosophy', 'parameters': {...}}
    preprocessor = PreprocessorV1(...)
    valid, signals, details = preprocessor.validate_coherence(request, 'qwen3-4b')
    assert valid == False
    assert 'out of domain' in signals[0].lower()
```

**Test 2: HIF Injection**
```python
def test_injects_all_four_layers():
    request = {'task': 'test', 'parameters': {...}}
    preprocessor = PreprocessorV1(...)
    prompt = preprocessor.inject_hif_context(request, 'qwen3-4b')
    
    assert 'Layer 1: Identity' in prompt or 'I am a' in prompt
    assert 'Layer 2: Values' in prompt or 'I value' in prompt
    assert 'Layer 3: Coherence' in prompt or 'Drift Detected' in prompt
    assert 'Layer 4: Failure' in prompt or 'consequence' in prompt
```

**Test 3: Output Validation**
```python
def test_accepts_complete_response():
    response = """
    INTERPRETATION: ...
    REASONING: ...
    CONFIDENCE: 85% because ...
    LIMITATIONS: ...
    FINAL OUTPUT: ...
    """
    valid, missing, details = preprocessor.validate_output_integrity(response, 'qwen3-8b')
    assert valid == True
    assert missing == []

def test_rejects_incomplete_response():
    response = """
    INTERPRETATION: ...
    FINAL OUTPUT: ...
    [missing REASONING, CONFIDENCE, LIMITATIONS]
    """
    valid, missing, details = preprocessor.validate_output_integrity(response, 'qwen3-8b')
    assert valid == False
    assert len(missing) > 0
```

---

## DEPLOYMENT CHECKLIST (v1)

- [ ] Preprocessor code complete (preprocessor_v1.py)
- [ ] Tests pass (test_preprocessor_v1.py)
- [ ] Docker image builds (Dockerfile)
- [ ] Container starts (docker-compose up)
- [ ] Polaris integration points identified
- [ ] HIF prompt files available
- [ ] Logging directory created
- [ ] Health check endpoints working
- [ ] Integration test with real polaris-mcp
- [ ] Documentation complete

---

## SUCCESS CRITERIA (v1 Ready)

**v1 is ready when**:
- ✓ Preprocessor validates requests correctly (catches out-of-domain)
- ✓ HIF context is injected completely (all 4 layers present)
- ✓ Output validation works (detects missing components)
- ✓ Container runs (can start/stop cleanly)
- ✓ Logging works (audit trail is created)
- ✓ Integrates with polaris-mcp (requests enhanced correctly)

---

**Architecture Version**: 1.0  
**Status**: Production Design (Ready for Implementation)  
**Created**: January 8, 2026, 18:32 UTC  
**Next Step**: Implement preprocessor_v1.py

