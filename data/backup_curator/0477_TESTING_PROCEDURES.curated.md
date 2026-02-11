<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/HIF/TESTING_PROCEDURES.md
PROCESSED: 2026-01-17T16:55:27.323141
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), logic_flows/requirements (0.20)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Preprocessor v1 Testing Procedures

**Purpose**: Step-by-step testing guide for PreprocessorV1  
**Created**: January 8, 2026, 18:41 UTC  
**Audience**: Developers implementing and verifying preprocessor  

---

## TEST SETUP

### Prerequisites
```bash
# Install Python 3.11+
python3 --version

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install pytest pytest-cov flask requests pydantic
```

### Directory Structure
```
HaiberDyn-Authority/
├── HIF/
│   ├── preprocessor_v1.py          # Main implementation
│   ├── prompts/
│   │   ├── QWEN3_4B_SYSTEM_PROMPT.md
│   │   └── QWEN3_8B_SYSTEM_PROMPT.md
│   ├── tests/
│   │   └── test_preprocessor_v1.py  # Test suite
│   ├── logs/                        # Created on first run
│   └── containers/
│       └── preprocessor-v1/
│           ├── Dockerfile
│           └── requirements.txt
```

---

## UNIT TESTS

### Running Tests

```bash
# Run all tests
pytest HaiberDyn-Authority/HIF/tests/test_preprocessor_v1.py -v

# Run specific test class
pytest HaiberDyn-Authority/HIF/tests/test_preprocessor_v1.py::TestCoherenceValidation -v

# Run with coverage
pytest HaiberDyn-Authority/HIF/tests/test_preprocessor_v1.py --cov=preprocessor_v1 --cov-report=html
```

### Expected Output

```
test_coherence_validation.py::TestCoherenceValidation::test_valid_4b_request PASSED
test_coherence_validation.py::TestCoherenceValidation::test_valid_8b_request PASSED
test_coherence_validation.py::TestCoherenceValidation::test_invalid_agent_type PASSED
test_coherence_validation.py::TestCoherenceValidation::test_domain_mismatch_4b PASSED
...
====================== 26 passed in 0.42s ======================
```

### Test Categories

#### 1. Coherence Validation Tests (10 tests)

**Test 1.1: Valid 4B Request**
```python
# Input
request = {'task': 'Execute validation check'}
agent_type = 'qwen3-4b'

# Expected
is_valid = True
signals = []

# Command
pytest -k "test_valid_4b_request" -v
```

**Test 1.2: Valid 8B Request**
```python
# Input
request = {'query': 'Analyze the implications'}
agent_type = 'qwen3-8b'

# Expected
is_valid = True
signals = []
```

**Test 1.3: Invalid Agent Type**
```python
# Input
agent_type = 'invalid-agent'

# Expected
is_valid = False
signals contains: "not supported"
```

**Test 1.4-1.5: Domain Mismatch**
```python
# 4B gets reasoning request
request = {'query': 'Think about quantum computing'}
agent_type = 'qwen3-4b'

# Expected
is_valid = False
signals contains: "domain"

# 8B gets execution request  
request = {'task': 'Execute process'}
agent_type = 'qwen3-8b'

# Expected
is_valid = False
signals contains: "domain"
```

**Test 1.6: Missing Task/Query**
```python
request = {'parameters': {}}

# Expected
is_valid = False
signals contains: "task" or "query"
```

**Test 1.7-1.8: Task Length Validation**
```python
# Too short
request = {'task': 'Do'}
# Expected: is_valid = False, signals contains "short"

# Too long
request = {'task': 'Execute ' + 'x'*5100}
# Expected: is_valid = False, signals contains "long"
```

**Test 1.9-1.10: Timeout Validation**
```python
# Too short
request = {'task': 'Execute', 'timeout': 2}
# Expected: is_valid = False, signals contains "timeout"

# Too long (4B max 30s)
request = {'task': 'Execute', 'timeout': 60}
agent_type = 'qwen3-4b'
# Expected: is_valid = False, signals contains "timeout"
```

---

#### 2. Context Injection Tests (4 tests)

**Test 2.1: 4B Injection Includes System Prompt**
```python
request = {'task': 'Validate data'}
agent_type = 'qwen3-4b'

enhanced = pp.inject_hif_context(request, agent_type)

# Verify system prompt is included
assert 'You are a task executor' in enhanced or 'System prompt' in enhanced
assert 'Validate data' in enhanced
```

**Test 2.2: 8B Injection Includes System Prompt**
```python
request = {'query': 'Analyze the problem'}
agent_type = 'qwen3-8b'

enhanced = pp.inject_hif_context(request, agent_type)

# Verify system prompt is included
assert 'reasoning engine' in enhanced.lower() or 'System prompt' in enhanced
assert 'Analyze the problem' in enhanced
```

**Test 2.3: Injection Includes Format Requirements**
```python
request = {'task': 'Execute task'}

enhanced = pp.inject_hif_context(request, 'qwen3-4b')

# All format sections present
assert 'INTERPRETATION' in enhanced
assert 'REASONING' in enhanced
assert 'FINAL OUTPUT' in enhanced
```

**Test 2.4: Injection Includes Enhancements**
```python
# 4B should have execution-focused enhancements
enhanced_4b = pp.inject_hif_context(request, 'qwen3-4b')
assert 'work' in enhanced_4b.lower() or 'execute' in enhanced_4b.lower()

# 8B should have reasoning-focused enhancements
enhanced_8b = pp.inject_hif_context(request, 'qwen3-8b')
assert 'reason' in enhanced_8b.lower() or 'transparent' in enhanced_8b.lower()
```

---

#### 3. Output Validation Tests (7 tests)

**Test 3.1: Valid 4B Response**
```python
response = """
INTERPRETATION: I understand this as a validation task
REASONING: Step 1) Check input, Step 2) Apply rules
VALIDATION: Verified against spec
FINAL OUTPUT: Validation complete
"""

is_valid, missing, details = pp.validate_output_integrity(response, 'qwen3-4b')

assert is_valid == True
assert len(missing) == 0
```

**Test 3.2: Valid 8B Response**
```python
response = """
INTERPRETATION: This asks about relationship X and Y
REASONING: First, theoretical basis. Second, empirical evidence
CONFIDENCE: 78% based on published research
FINAL ANSWER: Strong relationship but context-dependent
"""

is_valid, missing, details = pp.validate_output_integrity(response, 'qwen3-8b')

assert is_valid == True
```

**Test 3.3-3.4: 4B Missing Components**
```python
# Missing INTERPRETATION
response = """
REASONING: Steps
VALIDATION: Looks good
FINAL OUTPUT: Done
"""

is_valid, missing, details = pp.validate_output_integrity(response, 'qwen3-4b')

assert is_valid == False
assert 'INTERPRETATION' in missing

# Missing REASONING
response = """
INTERPRETATION: Understand
VALIDATION: Looks good
FINAL OUTPUT: Done
"""

assert 'REASONING' in missing
```

**Test 3.5: 8B Missing Confidence**
```python
response = """
INTERPRETATION: This asks about X
REASONING: Evidence suggests Y
FINAL ANSWER: Therefore Z
"""

is_valid, missing, details = pp.validate_output_integrity(response, 'qwen3-8b')

assert is_valid == False
assert 'CONFIDENCE' in missing
```

**Test 3.6-3.7: 8B Confidence Percentage**
```python
# Missing percentage
response = """
INTERPRETATION: Question about X
REASONING: Evidence Y
CONFIDENCE: Very confident in answer
FINAL ANSWER: Therefore Z
"""

is_valid, missing, details = pp.validate_output_integrity(response, 'qwen3-8b')

assert is_valid == False
assert any('percentage' in m.lower() for m in missing)

# With percentage (should pass)
response_with_pct = response.replace(
    "CONFIDENCE: Very confident in answer",
    "CONFIDENCE: 85% confident based on research"
)

is_valid, missing, details = pp.validate_output_integrity(response_with_pct, 'qwen3-8b')

assert is_valid == True
```

---

## MANUAL INTEGRATION TESTS

### Test Environment Setup

```bash
# 1. Start Python interpreter with preprocessor loaded
python3 -c "
from preprocessor_v1 import PreprocessorV1
pp = PreprocessorV1(
    hif_prompts_dir='./HaiberDyn-Authority/HIF/prompts',
    model_config={},
    logging_dir='./HaiberDyn-Authority/HIF/logs'
)
print('✓ Preprocessor loaded successfully')
"

# 2. Check health
python3 -c "
from preprocessor_v1 import PreprocessorV1
pp = PreprocessorV1('./HaiberDyn-Authority/HIF/prompts', {}, './logs')
health = pp.health_check()
print('✓ Health:', health)
"

# 3. Test full pipeline
python3 << 'EOF'
from preprocessor_v1 import PreprocessorV1

# Setup
pp = PreprocessorV1(
    hif_prompts_dir='./HaiberDyn-Authority/HIF/prompts',
    model_config={},
    logging_dir='./HaiberDyn-Authority/HIF/logs'
)

# Test case 1: Valid execution request
print("\n=== Test 1: Valid Execution Request ===")
request = {
    'task': 'Execute data validation check',
    'parameters': {'spec': 'Must contain X and Y fields'},
    'priority': 'high'
}
result = pp.preprocess_request(request, 'qwen3-4b')
assert result['valid'] == True
print("✓ Request validated")
print("✓ Enhanced prompt length:", len(result['enhanced_prompt']))

# Test case 2: Invalid request (domain mismatch)
print("\n=== Test 2: Invalid Request (Domain Mismatch) ===")
request = {'query': 'Think about the nature of consciousness'}
result = pp.preprocess_request(request, 'qwen3-4b')
assert result['valid'] == False
print("✓ Request rejected")
print("✓ Signals:", result['signals'])

# Test case 3: Output validation (4B)
print("\n=== Test 3: Output Validation (4B) ===")
response = """
INTERPRETATION: This is asking for data validation
REASONING: 1) Parse input, 2) Apply rules, 3) Report results
VALIDATION: Checked against spec requirements
FINAL OUTPUT: Validation complete, all checks passed
"""
is_valid, missing, details = pp.validate_output_integrity(response, 'qwen3-4b')
assert is_valid == True
print("✓ Output validated")

# Test case 4: Output validation (8B)
print("\n=== Test 4: Output Validation (8B) ===")
response = """
INTERPRETATION: Question asks about AI safety implications
REASONING: First consider empirical evidence. Second, theoretical frameworks.
CONFIDENCE: 72% - based on current research and uncertainty factors
FINAL ANSWER: AI safety requires multi-disciplinary approach
"""
is_valid, missing, details = pp.validate_output_integrity(response, 'qwen3-8b')
assert is_valid == True
print("✓ Output validated")

print("\n=== All Manual Tests Passed ===")
EOF
```

---

## DOCKER TESTING

### Build Test

```bash
# Build image
docker build -f HaiberDyn-Authority/HIF/containers/preprocessor-v1/Dockerfile \
  -t preprocessor-v1:test .

# Check image
docker images | grep preprocessor-v1
```

### Container Test

```bash
# Start container
docker run -d \
  --name preprocessor-test \
  -e HIF_PROMPTS_DIR=/hif/prompts \
  -v $(pwd)/HaiberDyn-Authority/HIF:/hif:ro \
  -p 5002:5002 \
  preprocessor-v1:test

# Check logs
docker logs preprocessor-test

# Test health endpoint
curl http://localhost:5002/health

# Cleanup
docker stop preprocessor-test
docker rm preprocessor-test
```

---

## PERFORMANCE TESTING

### Target Metrics
- Coherence validation: < 50ms
- Context injection: < 100ms
- Output validation: < 50ms
- Logging: < 10ms
- Total per request: < 200ms

### Performance Test Script

```python
import time
from preprocessor_v1 import PreprocessorV1

pp = PreprocessorV1('./prompts', {}, './logs')

request = {'task': 'Execute validation check'}

# Test 1: Validation timing
start = time.time()
is_valid, signals, details = pp.validate_coherence(request, 'qwen3-4b')
validation_time = (time.time() - start) * 1000

print(f"Validation: {validation_time:.1f}ms (target: <50ms)")
assert validation_time < 50, "Validation too slow"

# Test 2: Injection timing
start = time.time()
enhanced = pp.inject_hif_context(request, 'qwen3-4b')
injection_time = (time.time() - start) * 1000

print(f"Injection: {injection_time:.1f}ms (target: <100ms)")
assert injection_time < 100, "Injection too slow"

# Test 3: Output validation timing
response = "INTERPRETATION: X\nREASONING: Y\nVALIDATION: Z\nFINAL OUTPUT: A"
start = time.time()
is_valid, missing, details = pp.validate_output_integrity(response, 'qwen3-4b')
output_time = (time.time() - start) * 1000

print(f"Output validation: {output_time:.1f}ms (target: <50ms)")
assert output_time < 50, "Output validation too slow"

# Test 4: End-to-end
start = time.time()
result = pp.preprocess_request(request, 'qwen3-4b')
total_time = (time.time() - start) * 1000

print(f"Total: {total_time:.1f}ms (target: <200ms)")
assert total_time < 200, "Total too slow"

print("\n✓ All performance targets met")
```

---

## TROUBLESHOOTING

### Issue: "No such file or directory: QWEN3_4B_SYSTEM_PROMPT.md"

**Cause**: Prompt files not found in expected location

**Solution**:
```bash
# Verify files exist
ls -la HaiberDyn-Authority/HIF/prompts/

# If missing, check git
git status HaiberDyn-Authority/HIF/prompts/

# If deleted, restore
git checkout HaiberDyn-Authority/HIF/prompts/
```

### Issue: "Module not found: preprocessor_v1"

**Cause**: Python path not set correctly

**Solution**:
```bash
# Add to PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:$(pwd)/HaiberDyn-Authority/HIF"

# Or run from correct directory
cd HaiberDyn-Authority/HIF
python3 -c "import preprocessor_v1"
```

### Issue: Tests fail with timeout error

**Cause**: File I/O too slow

**Solution**:
```bash
# Use SSD if available
# Or increase timeout in test fixtures
# Or run on faster hardware
```

### Issue: Docker health check fails

**Cause**: Container not starting correctly

**Solution**:
```bash
# Check container logs
docker logs preprocessor-v1

# Check health endpoint
curl -v http://localhost:5002/health

# Verify environment variables
docker exec preprocessor-v1 env | grep HIF
```

---

**Version**: 1.0  
**Status**: Ready for Testing  
**Created**: January 8, 2026, 18:41 UTC

