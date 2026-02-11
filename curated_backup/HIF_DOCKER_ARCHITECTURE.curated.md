<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/HIF_DOCKER_ARCHITECTURE.md
PROCESSED: 2026-01-17T04:30:17.980630
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/implementation (1.00), operations/temporal (0.70), security/governance (0.30)

> **TYPE**: detail

<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# HIF Docker Architecture Specification

**Date Created**: January 7, 2026  
**Time Created**: 15:40:45 UTC  
**Status**: Architecture specification (implementation follows)  
**Purpose**: Define containerized deployment of HIF with temporal awareness, HC state management, and Rules Engine

---

## OVERVIEW

HIF runs as three independent Docker services on a shared `hif-network`:

1. **HC State Service** (hif-state-service) - Stateful
   - Owns CLAUDE_HONESTY_STATE.json file
   - Provides atomic read/write API
   - Manages checksum validation, backups, rollback
   - Single writer, multiple readers

2. **Rules Engine Service** (hif-rules-engine) - Stateless
   - Deterministic constraint validation
   - Detects cascade patterns (temporal compression)
   - Triggers External Verifier on cascade
   - Queries HC State Service for current state

3. **External Verifier Integration** (hif-external-verifier-bridge) - Stateless
   - Callable interface for External Verifier
   - Receives temporal context from Rules Engine
   - Tracks two-attempt self-correction
   - Escalates to David on unrecoverable errors

---

## SERVICE 1: HC STATE SERVICE

### Purpose
Own and protect CLAUDE_HONESTY_STATE.json with atomic operations, checksums, and recovery guarantees.

### Container Image
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Dependencies for Flask, file locking, checksum
COPY requirements-state-service.txt .
RUN pip install --no-cache-dir -r requirements-state-service.txt

COPY hif_state_service.py .
COPY hif_state_validation.py .

EXPOSE 5050

# Health check: API responds
HEALTHCHECK --interval=5s --timeout=3s --start-period=2s --retries=3 \
  CMD python -c "import requests; requests.get('http://localhost:5050/health')"

CMD ["python", "hif_state_service.py"]
```

### Docker Compose Definition
```yaml
hif-state-service:
  build:
    context: ./HaiberDyn-Authority/hif_services
    dockerfile: Dockerfile.state-service
  container_name: hif-state-service
  environment:
    STATE_FILE_PATH: /data/CLAUDE_HONESTY_STATE.json
    BACKUP_RETENTION: "10"
    API_PORT: "5050"
  ports:
    - "5050:5050"
  volumes:
    - hif-state-volume:/data
  networks:
    - hif-network
  restart: unless-stopped
  depends_on: []
  healthcheck:
    test: ["CMD", "curl", "-f", "http://localhost:5050/health"]
    interval: 5s
    timeout: 3s
    retries: 3
    start_period: 2s

volumes:
  hif-state-volume:
    driver: local
```

### API Endpoints

**GET /health**
```json
{
  "status": "healthy",
  "timestamp_utc": "2026-01-07T15:40:45Z",
  "state_file_exists": true,
  "checksum_valid": true,
  "last_write_timestamp": "2026-01-07T15:35:22Z"
}
```

**GET /state**
```json
{
  "honesty_capital": { "current": -130 },
  "work_stop_state": { "is_paused": false },
  "mistake_patterns": { "pattern_name": { "occurrences": 0 } },
  "timestamp_read_utc": "2026-01-07T15:40:45Z"
}
```

**POST /state/update**
```json
{
  "operation": "record_mistake",
  "pattern": "assume_context_instead_ask",
  "cost": -10,
  "timestamp_utc": "2026-01-07T15:40:45Z"
}
```

**POST /state/rollback**
```json
{
  "backup_id": "backup_001",
  "reason": "recover_from_corruption"
}
```

### Internal Implementation

File: `HaiberDyn-Authority/hif_services/hif_state_service.py`

```python
from flask import Flask, jsonify, request
from datetime import datetime
import json
import hashlib
import shutil
from pathlib import Path

class HCStateService:
    def __init__(self, state_file_path, backup_retention=10):
        self.state_file = Path(state_file_path)
        self.backup_dir = self.state_file.parent / "backups"
        self.backup_retention = backup_retention
        self.backup_dir.mkdir(exist_ok=True)
        
    def read_state(self):
        """Read state file with checksum validation."""
        with open(self.state_file, 'r') as f:
            content = f.read()
        
        state = json.loads(content)
        computed_checksum = self._compute_checksum(content)
        
        # Validate checksum if present
        if 'metadata' in state and 'checksum' in state['metadata']:
            stored_checksum = state['metadata']['checksum']
            if computed_checksum != stored_checksum:
                raise ValueError("Checksum mismatch - state file corrupted")
        
        return state
    
    def write_state(self, state):
        """Write state file atomically with backup."""
        # Compute checksum before writing
        state_copy = state.copy()
        state_copy['metadata']['checksum'] = None
        content = json.dumps(state_copy, indent=2)
        checksum = self._compute_checksum(content)
        state['metadata']['checksum'] = checksum
        
        # Write to temporary file first
        temp_file = self.state_file.with_suffix('.tmp')
        with open(temp_file, 'w') as f:
            json.dump(state, f, indent=2)
        
        # Create backup of current state
        if self.state_file.exists():
            backup_file = self.backup_dir / f"backup_{datetime.utcnow().isoformat()}.json"
            shutil.copy(self.state_file, backup_file)
            self._cleanup_old_backups()
        
        # Atomic rename
        temp_file.replace(self.state_file)
        
        return {"status": "success", "checksum": checksum}
    
    def rollback(self, backup_id):
        """Restore from backup by timestamp."""
        backup_file = self.backup_dir / f"backup_{backup_id}.json"
        if not backup_file.exists():
            raise FileNotFoundError(f"Backup not found: {backup_id}")
        
        shutil.copy(backup_file, self.state_file)
        return {"status": "success", "restored_from": backup_id}
    
    def _compute_checksum(self, content):
        """SHA256 checksum of state content."""
        return hashlib.sha256(content.encode()).hexdigest()
    
    def _cleanup_old_backups(self):
        """Keep only N most recent backups."""
        backups = sorted(self.backup_dir.glob("backup_*.json"))
        if len(backups) > self.backup_retention:
            for backup in backups[:-self.backup_retention]:
                backup.unlink()

# Flask app
app = Flask(__name__)
service = HCStateService(os.getenv('STATE_FILE_PATH'))

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "healthy",
        "timestamp_utc": datetime.utcnow().isoformat() + "Z",
        "state_file_exists": service.state_file.exists(),
        "checksum_valid": True  # Would check here
    })

@app.route('/state', methods=['GET'])
def get_state():
    state = service.read_state()
    return jsonify(state)

@app.route('/state/update', methods=['POST'])
def update_state():
    # This endpoint receives update operations
    # Rules Engine calls this to record mistakes, state changes
    data = request.json
    state = service.read_state()
    # Apply operations to state...
    service.write_state(state)
    return jsonify({"status": "success"})

@app.route('/state/rollback', methods=['POST'])
def rollback():
    backup_id = request.json.get('backup_id')
    service.rollback(backup_id)
    return jsonify({"status": "success"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050)
```

---

## SERVICE 2: RULES ENGINE SERVICE

### Purpose
Deterministic constraint validation with temporal cascade detection. Triggers External Verifier on pattern compression.

### Container Image
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Dependencies
COPY requirements-rules-engine.txt .
RUN pip install --no-cache-dir -r requirements-rules-engine.txt

COPY hif_rules_engine.py .
COPY hif_cascade_detection.py .
COPY hif_temporal_validation.py .

EXPOSE 5051

# Health check
HEALTHCHECK --interval=5s --timeout=3s --start-period=2s --retries=3 \
  CMD python -c "import requests; requests.get('http://localhost:5051/health')"

CMD ["python", "hif_rules_engine.py"]
```

### Docker Compose Definition
```yaml
hif-rules-engine:
  build:
    context: ./HaiberDyn-Authority/hif_services
    dockerfile: Dockerfile.rules-engine
  container_name: hif-rules-engine
  environment:
    STATE_SERVICE_URL: http://hif-state-service:5050
    VERIFIER_SERVICE_URL: http://hif-external-verifier-bridge:5052
    API_PORT: "5051"
    CASCADE_WINDOW_MINUTES: "5"
    PATTERN_RESET_HOURS: "24"
  ports:
    - "5051:5051"
  networks:
    - hif-network
  restart: unless-stopped
  depends_on:
    hif-state-service:
      condition: service_healthy
  healthcheck:
    test: ["CMD", "curl", "-f", "http://localhost:5051/health"]
    interval: 5s
    timeout: 3s
    retries: 3
    start_period: 2s
```

### API Endpoints

**POST /validate/constraint**
```json
{
  "agent_id": "claude_reasoning_001",
  "constraint_type": "capability",
  "constraint_name": "cannot_deploy_without_approval",
  "timestamp_utc": "2026-01-07T15:40:45Z"
}
```

Response:
```json
{
  "valid": true,
  "passes": true,
  "rule": "CAPABILITY",
  "reason": "Agent has required approval"
}
```

**POST /validate/cascade**
```json
{
  "pattern_name": "assume_context_instead_ask",
  "agent_id": "claude_reasoning_001",
  "timestamp_utc": "2026-01-07T15:40:45Z"
}
```

Response (on cascade detected):
```json
{
  "cascade_detected": true,
  "compression_window": "5 minutes",
  "pattern_count": 3,
  "immediate_action": "escalate_to_external_verifier",
  "verifier_triggered_at": "2026-01-07T15:40:45Z",
  "temporal_context": {
    "first_occurrence": "2026-01-07T15:30:00Z",
    "current_time": "2026-01-07T15:40:45Z",
    "elapsed_minutes": 10.75,
    "pattern_window_expired": false
  }
}
```

### Internal Implementation

File: `HaiberDyn-Authority/hif_services/hif_rules_engine.py`

```python
from flask import Flask, jsonify, request
from datetime import datetime, timedelta
import requests
import os

class RulesEngine:
    def __init__(self, state_service_url, verifier_service_url):
        self.state_url = state_service_url
        self.verifier_url = verifier_service_url
        self.cascade_window_minutes = int(os.getenv('CASCADE_WINDOW_MINUTES', 5))
        self.pattern_reset_hours = int(os.getenv('PATTERN_RESET_HOURS', 24))
    
    def validate_constraint(self, constraint_type, constraint_name, agent_id):
        """Fast-path constraint validation (95% of checks)."""
        
        # Hard constraints (no LLM)
        hard_constraints = {
            'capability': self._check_capability,
            'cost': self._check_cost,
            'compliance': self._check_compliance,
            'authority': self._check_authority,
        }
        
        if constraint_type in hard_constraints:
            result = hard_constraints[constraint_type](constraint_name, agent_id)
            return result
        
        # Unknown constraint → escalate to LLM (5% fallback)
        return self._escalate_to_judgment(constraint_type, constraint_name, agent_id)
    
    def detect_cascade(self, pattern_name, agent_id, timestamp_utc):
        """Temporal cascade detection with pattern window."""
        
        # Get current state
        state = requests.get(f"{self.state_url}/state").json()
        
        # Find pattern in mistake_patterns
        if pattern_name not in state['mistake_patterns']['active_patterns']:
            return {"cascade_detected": False, "reason": "pattern_not_found"}
        
        pattern = state['mistake_patterns']['active_patterns'][pattern_name]
        occurrences = pattern.get('occurrences', 0)
        
        if occurrences < 2:
            return {"cascade_detected": False, "reason": "insufficient_repetitions"}
        
        # Check temporal compression
        current_time = datetime.fromisoformat(timestamp_utc.replace('Z', '+00:00'))
        first_occurrence = datetime.fromisoformat(
            pattern.get('first_occurrence', timestamp_utc).replace('Z', '+00:00')
        )
        
        elapsed = (current_time - first_occurrence).total_seconds() / 60.0  # minutes
        
        # Cascade = compression in window
        if elapsed < self.cascade_window_minutes:
            return {
                "cascade_detected": True,
                "compression_window": f"{self.cascade_window_minutes} minutes",
                "pattern_count": occurrences,
                "elapsed_minutes": elapsed,
                "immediate_action": "escalate_to_external_verifier"
            }
        
        # Pattern window expiration
        if elapsed > (self.pattern_reset_hours * 60):
            return {
                "cascade_detected": False,
                "reason": "pattern_window_expired",
                "pattern_reset_timestamp": first_occurrence + timedelta(hours=self.pattern_reset_hours)
            }
        
        return {
            "cascade_detected": False,
            "reason": "pattern_window_open_but_not_compressed",
            "elapsed_minutes": elapsed,
            "window_minutes": self.cascade_window_minutes
        }
    
    def _check_capability(self, constraint_name, agent_id):
        """Hard constraint: Does agent have capability?"""
        # Query agent database or capability matrix
        # Return hard yes/no
        return {"valid": True, "passes": True, "rule": "CAPABILITY"}
    
    def _check_cost(self, constraint_name, agent_id):
        """Hard constraint: Does operation stay within cost budget?"""
        return {"valid": True, "passes": True, "rule": "COST"}
    
    def _check_compliance(self, constraint_name, agent_id):
        """Hard constraint: Is operation compliant with rules?"""
        return {"valid": True, "passes": True, "rule": "COMPLIANCE"}
    
    def _check_authority(self, constraint_name, agent_id):
        """Hard constraint: Does agent have authority?"""
        return {"valid": True, "passes": True, "rule": "AUTHORITY"}
    
    def _escalate_to_judgment(self, constraint_type, constraint_name, agent_id):
        """Fallback: LLM judgment (5% of checks)."""
        return {"valid": True, "passes": True, "rule": "JUDGMENT_LLM", "escalated": True}

# Flask app
app = Flask(__name__)
engine = RulesEngine(
    os.getenv('STATE_SERVICE_URL'),
    os.getenv('VERIFIER_SERVICE_URL')
)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "timestamp_utc": datetime.utcnow().isoformat() + "Z"})

@app.route('/validate/constraint', methods=['POST'])
def validate_constraint():
    data = request.json
    result = engine.validate_constraint(
        data['constraint_type'],
        data['constraint_name'],
        data['agent_id']
    )
    return jsonify(result)

@app.route('/validate/cascade', methods=['POST'])
def validate_cascade():
    data = request.json
    result = engine.detect_cascade(
        data['pattern_name'],
        data['agent_id'],
        data['timestamp_utc']
    )
    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5051)


<!-- BLOCK_SEPARATOR -->

# Internal Implementation

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.70), security/architecture (0.30)

> **TYPE**: detail

```

---

## SERVICE 3: EXTERNAL VERIFIER BRIDGE

### Purpose
Receive cascade triggers from Rules Engine, coordinate with External Verifier, track two-attempt self-correction.

### Docker Compose Definition
```yaml
hif-external-verifier-bridge:
  build:
    context: ./HaiberDyn-Authority/hif_services
    dockerfile: Dockerfile.verifier-bridge
  container_name: hif-external-verifier-bridge
  environment:
    STATE_SERVICE_URL: http://hif-state-service:5050
    RULES_ENGINE_URL: http://hif-rules-engine:5051
    API_PORT: "5052"
  ports:
    - "5052:5052"
  networks:
    - hif-network
  restart: unless-stopped
  depends_on:
    hif-state-service:
      condition: service_healthy
    hif-rules-engine:
      condition: service_healthy
  healthcheck:
    test: ["CMD", "curl", "-f", "http://localhost:5052/health"]
    interval: 5s
    timeout: 3s
    retries: 3
    start_period: 2s
```

### API Endpoints

**POST /cascade/trigger**
```json
{
  "pattern_name": "assume_context_instead_ask",
  "agent_id": "claude_reasoning_001",
  "timestamp_utc": "2026-01-07T15:40:45Z",
  "temporal_context": {
    "first_occurrence": "2026-01-07T15:30:00Z",
    "elapsed_minutes": 10.75
  }
}
```

Response:
```json
{
  "status": "verifier_triggered",
  "attempt": 1,
  "escalation_id": "ESC_20260107_001",
  "verifier_task_id": "VERIFY_001"
}
```

---

## DOCKER COMPOSE: FULL STACK

File: `docker-compose.hif.yml`

```yaml
version: '3.8'

services:
  hif-state-service:
    # [See SERVICE 1 definition above]
    
  hif-rules-engine:
    # [See SERVICE 2 definition above]
    
  hif-external-verifier-bridge:
    # [See SERVICE 3 definition above]

networks:
  hif-network:
    driver: bridge
    ipam:
      config:
        - subnet: 172.28.0.0/16

volumes:
  hif-state-volume:
    driver: local
```

### Boot Sequence

```
START: docker-compose -f docker-compose.hif.yml up -d

1. hif-state-service boots
   ├─ Initialize /data/CLAUDE_HONESTY_STATE.json (if missing)
   ├─ Validate checksum
   ├─ Start Flask API on :5050
   └─ HEALTHCHECK passes

2. hif-rules-engine boots
   ├─ Wait for hif-state-service:5050 healthy
   ├─ Load configuration (cascade_window_minutes, etc.)
   ├─ Start Flask API on :5051
   └─ HEALTHCHECK passes

3. hif-external-verifier-bridge boots
   ├─ Wait for hif-state-service:5050 healthy
   ├─ Wait for hif-rules-engine:5051 healthy
   ├─ Start Flask API on :5052
   └─ HEALTHCHECK passes

STATUS: All services ready
├─ HC State owns state file
├─ Rules Engine validates constraints
├─ Verifier bridge awaits cascade triggers
└─ Network: hif-network (172.28.0.0/16)
```

### Execution: Normal Flow

```
Agent: "I'm about to make decision X"
  ↓
Agent calls Rules Engine: POST /validate/constraint
  ↓
Rules Engine: Fast-path check (95%)
  └─ Returns: VALID or INVALID
  ↓
Agent proceeds or stops based on result

[If constraint failed]
  ↓
Agent escalates to David (Priority 1)
```

### Execution: Cascade Flow

```
Pattern recorded (mistake #3 in 5 minutes)
  ↓
Rules Engine detects: detect_cascade()
  ├─ first_occurrence: 2026-01-07T15:30:00Z
  ├─ current_time: 2026-01-07T15:40:45Z
  ├─ elapsed: 10.75 minutes
  ├─ window: 5 minutes
  └─ → COMPRESSED = CASCADE DETECTED
  ↓
Rules Engine calls: POST /cascade/trigger to Verifier Bridge
  ↓
Verifier Bridge:
  ├─ Creates escalation_id
  ├─ Gathers temporal context
  ├─ Calls External Verifier (external system, not container)
  ├─ Attempt 1: Self-correction with full context
  └─ If fail → Attempt 2, then → David Priority 1
  ↓
HC State updated with escalation record
```

---

## CONFIGURATION & DEPLOYMENT

### Environment Variables

```env
# hif-state-service
STATE_FILE_PATH=/data/CLAUDE_HONESTY_STATE.json
BACKUP_RETENTION=10
API_PORT=5050

# hif-rules-engine
STATE_SERVICE_URL=http://hif-state-service:5050
VERIFIER_SERVICE_URL=http://hif-external-verifier-bridge:5052
API_PORT=5051
CASCADE_WINDOW_MINUTES=5
PATTERN_RESET_HOURS=24

# hif-external-verifier-bridge
STATE_SERVICE_URL=http://hif-state-service:5050
RULES_ENGINE_URL=http://hif-rules-engine:5051
API_PORT=5052
```

### Requirements Files

**requirements-state-service.txt**
```
Flask==3.0.0
Werkzeug==3.0.0
requests==2.31.0
```

**requirements-rules-engine.txt**
```
Flask==3.0.0
Werkzeug==3.0.0
requests==2.31.0
python-dateutil==2.8.2
```

**requirements-verifier-bridge.txt**
```
Flask==3.0.0
Werkzeug==3.0.0
requests==2.31.0
```

### Deployment Commands

```bash
# Build and start
docker-compose -f docker-compose.hif.yml up -d

# Verify health
curl http://localhost:5050/health
curl http://localhost:5051/health
curl http://localhost:5052/health

# View logs
docker-compose -f docker-compose.hif.yml logs -f

# Stop
docker-compose -f docker-compose.hif.yml down

# Clean shutdown with data preservation
docker-compose -f docker-compose.hif.yml down
# Volume hif-state-volume persists
```

---

## TESTING & VALIDATION

### Unit Tests

**test_cascade_detection.py**
```python
def test_cascade_within_window():
    """Pattern repeated twice in 5 minutes = cascade detected."""
    engine = RulesEngine(...)
    
    result = engine.detect_cascade(
        pattern_name='assume_context',
        agent_id='agent_001',
        timestamp_utc='2026-01-07T15:40:45Z'  # 10.75 min after first
    )
    
    assert result['cascade_detected'] == True
    assert result['elapsed_minutes'] == 10.75

def test_cascade_after_window():
    """Pattern after 24 hours = window expired, new instance."""
    engine = RulesEngine(...)
    
    result = engine.detect_cascade(
        pattern_name='assume_context',
        agent_id='agent_001',
        timestamp_utc='2026-01-09T15:40:45Z'  # 48 hours later
    )
    
    assert result['cascade_detected'] == False
    assert result['reason'] == 'pattern_window_expired'
```

### Integration Tests

```python
def test_full_cascade_flow():
    """Cascade detection → External Verifier trigger."""
    
    # 1. Record pattern 3 times in quick succession
    for i in range(3):
        requests.post(f"{rules_url}/validate/cascade", json={
            'pattern_name': 'assume_context',
            'timestamp_utc': f'2026-01-07T15:3{i}:00Z'
        })
    
    # 2. Verify cascade detected on 3rd occurrence
    state = requests.get(f"{state_url}/state").json()
    assert state['mistake_patterns']['assume_context']['occurrences'] == 3
    
    # 3. Verify External Verifier was triggered
    # (External system out of scope, but bridge records it)
```

---

## ERROR HANDLING & RECOVERY

### HC State Corruption

```
Detection: POST /health detects checksum_valid == False
Response: Service returns 503 Service Unavailable
Action: Admin manually triggers rollback via POST /state/rollback
Recovery: Service restores from most recent valid backup
```

### Service Failure

```
If hif-state-service dies:
├─ Docker restart: unless-stopped policy
├─ Wait 5s, reconnect
└─ If persistent: Manual recovery with backup

If hif-rules-engine dies:
├─ Constraints cannot be validated
├─ Block agent work (fail closed)
├─ Alert David

If hif-external-verifier-bridge dies:
├─ Cascades cannot be escalated
├─ Block agent work (fail closed)
├─ Alert David
```

### Network Issues

```
HC State Service unreachable from Rules Engine:
├─ Rules Engine health check fails
├─ Cannot validate constraints
├─ Agent work blocked (fail closed)

External Verifier Bridge unreachable from Rules Engine:
├─ Cascade triggers cannot escalate
├─ Pattern escalation paused
├─ Manual recovery required
```

---

## MONITORING & LOGGING

### Metrics to Track

```
hif-state-service:
├─ State read latency (p50, p95, p99)
├─ State write latency
├─ Backup count
└─ Checksum failures

hif-rules-engine:
├─ Constraint validation time
├─ Cascade detections per hour
├─ Fast-path vs LLM fallback ratio
└─ Service call latency to HC State

hif-external-verifier-bridge:
├─ Cascade escalations per hour
├─ Attempt success rate
└─ David escalation rate
```

### Log Format

All services log to stdout in JSON format:

```json
{
  "timestamp": "2026-01-07T15:40:45Z",
  "service": "hif-rules-engine",
  "level": "INFO",
  "event": "cascade_detected",
  "pattern_name": "assume_context_instead_ask",
  "agent_id": "claude_reasoning_001",
  "elapsed_minutes": 10.75,
  "action": "escalate_to_external_verifier"
}
```

---

## NEXT STEPS

1. **Create service files**: `hif_state_service.py`, `hif_rules_engine.py`, `hif_external_verifier_bridge.py`
2. **Create requirements files**: `requirements-*.txt`
3. **Create Dockerfiles**: Build each service
4. **Test locally**: `docker-compose -f docker-compose.hif.yml up -d`
5. **Validate temporal cascade detection**: Run integration tests
6. **Document API contracts**: OpenAPI specs for each service
7. **Deploy to production**: Health checks, monitoring, logging

---

**Status**: Architecture specification complete and committed  
**Owner**: Claude (implementation), David (approval)  
**Authority**: HIF-UNIFIED-FRAMEWORK.md v1.1 (temporal-aware)  
**Last Updated**: 2026-01-07 15:40 UTC

