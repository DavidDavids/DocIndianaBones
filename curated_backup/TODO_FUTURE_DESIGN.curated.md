<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/TODO_FUTURE_DESIGN.md
PROCESSED: 2026-01-17T04:30:17.101161
NOTE: Original source file may no longer exist at this location.
-->

# TODO: Future Design & Work

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.60), business_vision/requirements (0.40)

> **TYPE**: detail

# TODO: Future Design & Work

**Purpose:** What needs to be designed, built, or improved  
**Date:** December 22, 2025  
**Status:** WORK IN PROGRESS  
**Scope:** Sprint 2 through 12+ (6+ months of work)

---

## Introduction

This document catalogs everything that's **NOT YET IMPLEMENTED** but is either:
- Designed (have a spec, no code)
- Partially implemented (some code, incomplete)
- Planned (identified need, no spec yet)
- On hold (blocked by external factors)

Reference this when planning sprints and roadmap.

---

## By Priority & Timeline

### CRITICAL PATH (Sprint 2-3): Must Complete for MVP

#### 1. Admin Dashboard Backend APIs

**Status:** 📋 DESIGNED, ❌ NOT IMPLEMENTED  
**Effort:** 2-3 sprints (40-60 hours)  
**Owner:** Backend team  
**Blocker For:** Sprint 2 goal (dashboard operational)

**What's Needed:**
```python
GET /api/v1/system/health
  Response: {status, uptime, components}

GET /api/v1/tasks
  Response: {total, queued, in_progress, completed, failed, tasks[]}

GET /api/v1/tasks/{task_id}
  Response: {id, title, status, progress, assigned_to, created_at, ...}

GET /api/v1/agents
  Response: {total, healthy, degraded, agents[]}

GET /api/v1/agents/{agent_id}/logs
  Response: {logs[]}

GET /api/v1/resources
  Response: {gpu, memory, cpu usage}

GET /api/v1/config
  Response: {current configuration}

POST /api/v1/config
  Body: {settings to change}
  Response: {success}
```

**Architecture:**
```
Admin Dashboard UI (React)
    ↓ HTTP requests
Backend API Server
    ├─ GET /api/system/health      → Check component status
    ├─ GET /api/tasks              → Query TaskManager
    ├─ GET /api/agents             → Query Agent Registry
    ├─ GET /api/resources          → Query system metrics
    └─ GET/POST /api/config        → Update settings
    ↓ queries
Database / Component State
```

**Dependencies:**
- Requires: TaskManager, Agent Registry, Resource Monitor (basic)
- Blocks: Admin Dashboard deployment

---

#### 2. Memory System Automatic Tiering

**Status:** 🟡 PARTIALLY DESIGNED, ❌ NOT IMPLEMENTED  
**Effort:** 2 sprints (30-40 hours)  
**Owner:** Backend team  
**Blocker For:** Scaling beyond initial MVP

**What's Needed:**

**Working → Persistent Tiering:**
```python
# Background job runs every 5 minutes
# Finds all working memory entries
# If age > TTL (default 4 hours), move to persistent

class AutoTieringWorker:
    async def tier_working_to_persistent(self):
        """Move aged working memory to persistent tier"""
        old_entries = await memory.find_older_than(
            tier="working",
            age_seconds=4*3600
        )
        for entry in old_entries:
            await memory.move(
                key=entry.key,
                from_tier="working",
                to_tier="persistent"
            )
```

**Persistent → Archive Tiering:**
```python
# Background job runs daily (midnight)
# Finds all persistent memory entries
# If age > 30 days, compress and move to S3

class ArchiveWorker:
    async def archive_old_persistent(self):
        """Move aged persistent memory to archive"""
        old_entries = await memory.find_older_than(
            tier="persistent",
            age_seconds=30*86400
        )
        for entry in old_entries:
            compressed = gzip.compress(json.dumps(entry.value))
            await s3.put_object(
                Bucket=ARCHIVE_BUCKET,
                Key=f"{entry.key}.json.gz",
                Body=compressed
            )
            await memory.delete(key=entry.key, tier="persistent")
```

**Configuration:**
```yaml
MEMORY_TIERING_ENABLED: true
MEMORY_WORKING_TTL: 14400        # 4 hours
MEMORY_PERSISTENT_TTL: 2592000   # 30 days
MEMORY_TIER_WORKER_INTERVAL: 300 # 5 minutes
MEMORY_ARCHIVE_WORKER_INTERVAL: 86400 # 24 hours
MEMORY_ARCHIVE_BUCKET: s3://haiberdyn-archive
```

**Testing:**
- Create entry, verify moves to persistent after TTL
- Create entry, verify archives after 30 days
- Verify data integrity through tiers
- Verify retrieval from archive works

**Dependencies:**
- Requires: S3 connection, background worker framework
- Blocks: Large-scale data retention

---

#### 3. Memory System Archive Tier (S3)

**Status:** 📋 DESIGNED, ❌ NOT IMPLEMENTED  
**Effort:** 1-2 sprints (20-30 hours)  
**Owner:** Backend team  
**Blocker For:** Long-term data retention

**What's Needed:**

**S3 Backend Implementation:**
```python
class S3ArchiveBackend(StorageBackend):
    """Archive storage in S3"""
    
    def __init__(self, bucket: str, region: str = "us-east-1"):
        self.bucket = bucket
        self.s3 = boto3.client("s3", region_name=region)
    
    async def write(self, key: str, value: Dict) -> None:
        """Store in S3 with compression"""
        compressed = gzip.compress(
            json.dumps(value).encode("utf-8")
        )
        self.s3.put_object(
            Bucket=self.bucket,
            Key=key + ".json.gz",
            Body=compressed,
            Metadata={
                "archived_at": datetime.now().isoformat(),
                "original_size": len(json.dumps(value))
            }
        )
    
    async def read(self, key: str) -> Dict:
        """Retrieve and decompress from S3"""
        response = self.s3.get_object(
            Bucket=self.bucket,
            Key=key + ".json.gz"
        )
        compressed = response["Body"].read()
        return json.loads(gzip.decompress(compressed))
    
    async def delete(self, key: str) -> None:
        """Delete from S3"""
        self.s3.delete_object(
            Bucket=self.bucket,
            Key=key + ".json.gz"
        )
```

**Restore from Archive:**
```python
async def restore_from_archive(key: str) -> Dict:
    """Restore archived data to persistent tier"""
    archived = await s3_backend.read(key)
    await persistent_backend.write(key, archived)
    await s3_backend.delete(key)
    return archived
```

**Features:**
- Compression (gzip, ~70% reduction)
- Metadata tracking (archived_at, original_size)
- Restore capability
- Delete capability

**Testing:**
- Archive data, verify compressed
- Restore data, verify integrity
- Verify metadata tracking
- Performance: <5 second restore from S3

**Cost Model:**
```
S3 Storage: ~$0.023/GB/month
Compression: ~70% → $0.007/GB/month
Example: 100GB historical data = $0.70/month
```

**Dependencies:**
- Requires: AWS S3 access (or MinIO for local)
- Requires: Automatic tiering (Sprint 2 work)
- Blocks: Indefinite data retention

---

### HIGH PRIORITY (Sprint 3-4): Core Features

#### 4. Discord Bot Deployment

**Status:** 📋 DESIGNED, 🟡 PARTIAL IMPLEMENTATION  
**Effort:** 1-2 sprints (20-30 hours)  
**Owner:** Ops/Backend team  
**Blocker For:** User-facing deployment

**What's Needed:**

**Core Commands:**
```python
@bot.command(name="assess")
async def assess_code(ctx, *, code_url: str):
    """Assess code quality for a repository"""
    task = await create_task(
        title="Code Assessment",
        description=f"Assess code at {code_url}",
        agent_type="analyst"
    )
    await ctx.send(f"Assessment started: {task.id}")

@bot.command(name="ask")
async def ask_question(ctx, *, question: str):
    """Ask the AI a question"""
    task = await create_task(
        title="Answer Question",
        description=question,
        agent_type="researcher"
    )
    await ctx.send(f"Thinking... (Task: {task.id})")

@bot.command(name="build")
async def get_build_advice(ctx, *, project: str):
    """Get build/architecture advice"""
    task = await create_task(
        title="Build Advice",
        description=f"Build advice for {project}",
        agent_type="planner"
    )
    await ctx.send(f"Analyzing... (Task: {task.id})")
```

**Result Delivery:**
```python
# When task completes, webhook fires
@app.post("/webhooks/task-complete")
async def task_completed(payload: Dict):
    task_id = payload["task_id"]
    result = await get_task_results(task_id)
    user = await get_discord_user(task_id)
    await user.send(f"Task {task_id} complete:\n{result}")
```

**Deployment:**
```bash
# Production setup
docker run -d \
  --name discord-bot \
  -e DISCORD_TOKEN=<token> \
  -e POLARIS_URL=http://polaris:8001 \
  discord-bot:latest
```

**Testing:**
- Bot responds to commands
- Tasks created successfully
- Results delivered to user
- Error handling works
- Handles 50+ concurrent users

**Dependencies:**
- Requires: TaskManager working
- Requires: Polaris MCP endpoint ready
- Blocks: User-facing MVP

---

#### 5. Policy Evaluator Engine

**Status:** 📋 DESIGNED, ❌ NOT IMPLEMENTED  
**Effort:** 3 sprints (50-70 hours)  
**Owner:** Backend team  
**Blocker For:** Cost/security enforcement

**What's Needed:**

**Policy Format (JSON):**
```json
{
  "id": "cost_control_001",
  "name": "Cost Control",
  "description": "Approve expensive tasks manually",
  "trigger": {
    "event": "task.create",
    "condition": "task.estimated_cost > 10"
  },
  "action": {
    "type": "require_approval",
    "approver": "admin"
  },
  "built_in": true
}
```

**Policy Evaluator:**
```python
class PolicyEvaluator:
    """Evaluate policies against tasks"""
    
    def __init__(self, policies: List[Policy]):
        self.policies = policies
        self.registry = self.index_policies()
    
    async def evaluate(self, task: Task) -> PolicyDecision:
        """Evaluate all policies for a task"""
        triggered_policies = []
        for policy in self.policies:
            if await self.check_trigger(policy, task):
                triggered_policies.append(policy)
        
        # Resolve conflicting policies
        decision = self.resolve_conflicts(triggered_policies)
        
        # Log decision
        await self.audit_log(task, decision)
        
        return decision
    
    async def check_trigger(self, policy: Policy, task: Task) -> bool:
        """Check if policy applies to task"""
        # Evaluate condition against task
        return await self.eval_condition(
            policy.trigger.condition,
            task
        )
    
    def resolve_conflicts(self, policies: List[Policy]) -> PolicyDecision:
        """If multiple policies apply, choose strongest action"""
        actions = [p.action for p in policies]
        # deny > require_approval > approve
        if any(a.type == "deny" for a in actions):
            return PolicyDecision(action="DENY", reason="Denied by policy")
        elif any(a.type == "require_approval" for a in actions):
            return PolicyDecision(action="REQUIRE_APPROVAL", reason="...")
        else:
            return PolicyDecision(action="APPROVE", reason="No policies triggered")
```

**Built-In Policies:**
1. **Cost Control** - Approve expensive tasks
2. **Security** - Deny tasks accessing sensitive data
3. **Quality** - Require tests for code changes
4. **Resource Limits** - Queue depth, token budget
5. **Rate Limiting** - Max tasks per user per day

**Testing:**
- Policy trigger on condition match
- Policy conflict resolution
- Audit logging
- Different actions (approve, deny, require_approval)

**Integration:**
```python
# In TaskManager.create_task()
task = Task(...)
evaluator = PolicyEvaluator(self.policies)
decision = await evaluator.evaluate(task)

if decision.action == "DENY":
    raise TaskDeniedException(decision.reason)
elif decision.action == "REQUIRE_APPROVAL":
    task.status = TaskStatus.PENDING_APPROVAL
else:
    task.status = TaskStatus.QUEUED
```

**Dependencies:**
- Requires: Task system (Sprint 1)
- Requires: Audit logging (event system)
- Blocks: Compliance, cost control

---

### MEDIUM PRIORITY (Sprint 4-5): Operational Features

#### 6. PostgreSQL Migration

**Status:** 🟡 PARTIALLY DESIGNED, ❌ NOT IMPLEMENTED  
**Effort:** 1 sprint (30-40 hours)  
**Owner:** Backend/Ops team  
**Blocker For:** Production scalability

**What's Needed:**

**Database Schema:**
```sql
-- Tasks
CREATE TABLE tasks (
    id VARCHAR(36) PRIMARY KEY,
    title VARCHAR(255),
    description TEXT,
    status VARCHAR(20),
    created_at TIMESTAMP,
    started_at TIMESTAMP,
    ended_at TIMESTAMP,
    duration_minutes FLOAT,
    -- ... metadata fields
    created_at_idx INDEX
);

-- Memory
CREATE TABLE memory (
    key VARCHAR(255) PRIMARY KEY,
    tier VARCHAR(20),
    value JSONB,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    ttl_seconds INT,
    expires_at TIMESTAMP,
    agent_id VARCHAR(36),
    -- Indexes
    tier_idx INDEX,
    created_at_idx INDEX,
    expires_at_idx INDEX
);

-- Agents
CREATE TABLE agents (
    id VARCHAR(36) PRIMARY KEY,
    type VARCHAR(50),
    status VARCHAR(20),
    created_at TIMESTAMP,
    last_activity TIMESTAMP
);

-- Audit Log
CREATE TABLE audit_log (
    id BIGSERIAL PRIMARY KEY,
    timestamp TIMESTAMP,
    agent_id VARCHAR(36),
    action VARCHAR(100),
    resource_type VARCHAR(50),
    resource_id VARCHAR(36),
    result VARCHAR(20),
    details JSONB
    -- Index on timestamp
);
```

**Migration Script:**
```python
async def migrate_sqlite_to_postgres():
    """Migrate all data from SQLite to PostgreSQL"""
    
    # Read from SQLite
    sqlite_tasks = await sqlite_backend.list_tasks()
    sqlite_memory = await sqlite_backend.list_memory()
    
    # Write to PostgreSQL
    for task in sqlite_tasks:
        await postgres_backend.save_task(task)
    
    for memory_entry in sqlite_memory:
        await postgres_backend.write(
            key=memory_entry.key,
            value=memory_entry.value
        )
    
    # Verify counts match
    assert len(sqlite_tasks) == await postgres_backend.count_tasks()
    assert len(sqlite_memory) == await postgres_backend.count_memory()
    
    # Backup SQLite
    shutil.copy("memory.db", "memory.db.backup")
```

**Production Switchover:**
```
1. Run SQLite → PostgreSQL migration (backup original)
2. Point TaskManager to PostgreSQL backend
3. Run validation queries
4. Monitor for errors
5. Keep SQLite backup for 2 weeks
```

**Testing:**
- Migration runs without errors
- Data integrity verified
- Read/write performance acceptable
- Backup/restore works
- No production data loss

**Dependencies:**
- Requires: PostgreSQL instance available
- Requires: DBA support for setup
- Blocks: Scaling beyond SQLite limits

---

#### 7. Jetson AGX Orin Integration

**Status:** 📋 DESIGNED, ❌ NOT STARTED (blocked on hardware)  
**Effort:** 3 sprints (50-70 hours)  
**Owner:** Ops/ML team  
**Blocker For:** GPU acceleration

**What's Needed:**

**Phase 1: Hardware Setup (Weeks 1-2)**
- [ ] Jetson received and unboxed
- [ ] Network configured
- [ ] IP address assigned
- [ ] SSH key setup
- [ ] System software installed
- [ ] CUDA/cuDNN verified

**Phase 2: Communication Protocol (Weeks 3-4)**
```python
class JetsonClient:
    """Client for communicating with Jetson"""
    
    def __init__(self, host: str, port: int = 9000):
        self.host = host
        self.port = port
        self.connection = None
    
    async def connect(self):
        """Establish connection to Jetson"""
        self.connection = await asyncio.open_connection(
            self.host, self.port
        )
    
    async def submit_task(self, task: Dict) -> str:
        """Submit task to Jetson for execution"""
        request = {
            "type": "execute",
            "payload": task,
            "timestamp": datetime.now().isoformat()
        }
        self.connection.write(json.dumps(request).encode())
        response = await self.connection.read(1024)
        return json.loads(response)
    
    async def get_status(self) -> Dict:
        """Get Jetson system status"""
        request = {"type": "status"}
        self.connection.write(json.dumps(request).encode())
        response = await self.connection.read(1024)
        return json.loads(response)


<!-- BLOCK_SEPARATOR -->

# 7. Jetson AGX Orin Integration

> **TAGS**: operations/implementation (1.00), task/requirements (0.80), technical_architecture/deployment (0.20)

> **TYPE**: detail

```

**Phase 3: Polaris Integration (Weeks 5-6)**
```python
# In Polaris RequestRouter
if task.get("gpu_required") or task.get("urgent"):
    jetson_client = JetsonClient(JETSON_HOST, JETSON_PORT)
    result = await jetson_client.submit_task(task)
else:
    result = await substrate_executor.execute(task)
```

**Supported Tasks:**
- LLM inference (local models)
- Image analysis (vision models)
- Audio processing
- Real-time video
- GPU-accelerated compute

**Model Support:**
```
Llama 2 (7B, 13B)
Mistral 7B
CLIP (vision-language)
Whisper (audio)
Stable Diffusion (if VRAM permits)
```

**Testing:**
- Network connectivity
- Jetson system health
- Task submission and retrieval
- Result formatting
- Error handling
- Performance benchmarking

**Timeline Factors:**
- Hardware availability: TBD
- Network setup: 1 week
- Software install: 1 week
- Integration: 3 weeks

**Dependencies:**
- Requires: Jetson hardware physically available
- Requires: Network connectivity
- Requires: Polaris MCP routing
- Blocks: GPU acceleration for users

---

### LOWER PRIORITY (Sprint 6-8+): Polish & Optimization

#### 8. Advanced Monitoring & Alerting

**Status:** 📋 DESIGNED, 🟡 PARTIAL  
**Effort:** 2 sprints (40 hours)  
**Owner:** Ops team

**What's Needed:**
- Real-time metrics (Prometheus)
- Alerting rules (PagerDuty, Slack)
- Performance dashboards (Grafana)
- Log aggregation (ELK stack)
- System health dashboard
- Capacity planning metrics

---

#### 9. Governance & RBAC Enforcement

**Status:** 📋 DESIGNED, 🟡 PARTIAL  
**Effort:** 2 sprints (40 hours)  
**Owner:** Backend team

**What's Needed:**
- RBAC middleware for API
- Permission checking on all endpoints
- Admin dashboard for user management
- Audit trail generation
- Compliance reporting

---

#### 10. Multi-Node Deployment (Distributed)

**Status:** 📋 DESIGNED, ❌ NOT IMPLEMENTED  
**Effort:** 4+ sprints (80+ hours)  
**Owner:** Architecture team

**What's Needed:**
- Task queue distribution (Redis)
- Agent coordination (message bus)
- Memory layer distribution (replicated)
- Load balancing
- Kubernetes manifests
- High availability setup

---

## By Component

### Task System TODO

| Item | Status | Effort | Priority |
|------|--------|--------|----------|
| Distributed queue | 📋 | 2 sp | Low |
| Task dependencies | 📋 | 1 sp | Med |
| Advanced scheduling | 📋 | 2 sp | Low |
| Better error recovery | 🟡 | 1 sp | Med |
| Performance optimization | 📋 | 1 sp | Low |

---

### Memory System TODO

| Item | Status | Effort | Priority |
|------|--------|--------|----------|
| Auto tiering | ❌ | 2 sp | HIGH |
| Archive/S3 | ❌ | 1 sp | HIGH |
| PostgreSQL | ❌ | 1 sp | HIGH |
| Full-text search | 📋 | 1 sp | Med |
| Compression | 📋 | 1 sp | Med |
| Encryption at rest | 📋 | 1 sp | Med |
| Backup/restore | 📋 | 1 sp | Low |

---

### ToolShed TODO

| Item | Status | Effort | Priority |
|------|--------|--------|----------|
| Dynamic tool registration | 📋 | 1 sp | Med |
| Tool versioning | 📋 | 1 sp | Low |
| Better error handling | 🟡 | 1 sp | Med |
| Performance optimization | 📋 | 1 sp | Low |

---

### Governance TODO

| Item | Status | Effort | Priority |
|------|--------|--------|----------|
| RBAC enforcement | ❌ | 2 sp | HIGH |
| Policy evaluator | ❌ | 3 sp | HIGH |
| Audit logging | 🟡 | 1 sp | HIGH |
| Admin dashboard integration | ❌ | 2 sp | HIGH |
| Compliance reporting | 📋 | 1 sp | Med |

---

### Polaris TODO

| Item | Status | Effort | Priority |
|------|--------|--------|----------|
| Jetson integration | ❌ | 3 sp | HIGH |
| Authentication | 🟡 | 1 sp | Med |
| Rate limiting | 📋 | 1 sp | Med |
| Better logging | 🟡 | 1 sp | Low |

---

### UI TODO

| Item | Status | Effort | Priority |
|------|--------|--------|----------|
| Backend APIs | ❌ | 2 sp | HIGH |
| Real-time updates | ❌ | 1 sp | Med |
| Task controls | ❌ | 1 sp | Med |
| Agent management | ❌ | 1 sp | Med |
| Configuration UI | ❌ | 1 sp | Low |
| Mobile responsive | 📋 | 1 sp | Low |

---

## Dependencies & Ordering

```
CRITICAL PATH:
  Sprint 2: Admin backend APIs (blocks Sprint 2 goal)
  Sprint 3: Auto tiering (blocks scaling)
  Sprint 3: Jetson (blocked on hardware)
  Sprint 5: Policy evaluator (needed for compliance)
  Sprint 5: PostgreSQL (needed for production)

PARALLEL TRACKS:
  Sprints 2-4: Memory system work (tiering, archive, PostgreSQL)
  Sprints 2-4: Discord bot deployment
  Sprints 3-5: Policy system (evaluator, integration)
  Sprints 4-6: Governance (RBAC, audit)
```

---

## Estimates Summary

| Phase | Sprints | Hours | Items |
|-------|---------|-------|-------|
| Sprint 2-3 (Critical) | 3 | 120-150 | 4 items |
| Sprint 3-4 (Core) | 3 | 90-110 | 3 items |
| Sprint 4-6 (Operational) | 4 | 120-160 | 3 items |
| Sprint 6-8+ (Polish) | 6+ | 180+ | 3 items |
| **TOTAL** | **12+** | **510+** | **13 items** |

---

## What We Don't Know Yet

- [ ] Jetson delivery date
- [ ] Available developer hours per week
- [ ] Customer priorities (what's most valuable?)
- [ ] Database performance at scale
- [ ] Actual error rates in production
- [ ] Multi-agent workflow complexity

---

## Questions to Answer

1. **Jetson Timing:** When will hardware arrive?
2. **Staffing:** Who owns each component?
3. **Priorities:** What should we do first?
4. **Scale:** How many concurrent users/tasks?
5. **Cost:** What's the budget for infrastructure?
6. **Timeline:** What's the hard deadline?

---

## Decision Points

| Decision | Options | Impact | By When |
|----------|---------|--------|---------|
| PostgreSQL urgency | Now vs. later | Scalability | Sprint 1 |
| Jetson order | Yes/No/When | GPU features | Now |
| Distributed | MVP vs. Phase 4.3 | Architecture | Sprint 1 |
| Policy priority | Sprint 5 vs. later | Compliance | Sprint 2 |

---

**Last Updated:** December 22, 2025  
**Status:** Working document - updates as decisions made  
**Owner:** Product + Architecture team  
**Review Frequency:** Weekly during sprints

