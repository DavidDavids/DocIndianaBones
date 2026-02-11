<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/TOOL_SHED_AND_CONTEXT_HEALTH.md
PROCESSED: 2026-01-17T16:55:25.823081
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: agent/architecture (1.00), technical_architecture/implementation (0.70), tools/deployment (0.30)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

## Echo Agent Architecture: Tool Shed & Context Health

This document explains the two major systems added to Echo:

---

## 1. TOOL SHED: Capability-Based Tool Management

**Philosophy**: "When you're asked to dig a hole, here is the shovel you need."

### Problem Solved
- Agents previously had either all tools or none
- No fine-grained permission control
- No tracking of who's using what
- No way to reclaim tools from hung agents

### Solution: Tool Shed System

#### Architecture

**ToolShed** (`tool_shed.py`)
- Central repository of all available tools
- Tools organized by category: file operations, data analysis, memory, APIs, orchestration, system commands, communication, learning
- Each tool has:
  - `required_permission_level`: 0-10 (least to most privileged)
  - `risk_level`: low/medium/high
  - `resource_cost`: minimal/medium/high
  - `timeout`: max execution time
  - `endpoint`: where to reach it

#### Tool Categories

```
FILE_OPERATION      file_read, file_write, file_delete
DATA_ANALYSIS       data_query, statistical_analysis, ml_inference
MEMORY_ACCESS       memory_read, memory_write, memory_purge
EXTERNAL_API        http_request, api_integration
ORCHESTRATION       agent_dispatch, task_queue_manage
SYSTEM_COMMAND      shell_exec
COMMUNICATION       send_message, escalate_issue
LEARNING            update_expertise
```

#### How It Works

1. **Task Definition**: Tasks specify `required_tools: ["tool_name", ...]`

2. **Authorization**: Echo checks agent's `permission_level` against each tool's requirement
   - Permission level 0-3: Safe tools only (read operations)
   - Permission level 4-6: Medium risk tools (writes, coordination)
   - Permission level 7-10: High risk tools (deletes, shell execution)

3. **Checkout**: When agent starts task, Echo calls `checkout_tools()`
   ```
   - Creates checkout record with timestamp
   - Records expected task duration
   - Sets "hung timeout" at 1.5x expected duration
   ```

4. **Active Use**: Agent uses tools from the checkout
   ```
   - Tools are tracked as "active"
   - Audit log records all usage
   ```

5. **Checkin**: When agent completes, Echo calls `checkin_tools()`
   ```
   - Returns tools to availability pool
   - Logs completion time and execution count
   - Tools ready for next agent/task
   ```

#### Hung Agent Detection

**Monitor Loop** (part of Echo's autonomy iteration)
```
1. Check all active checkouts
2. Calculate elapsed time vs expected duration
3. If elapsed > (expected * 1.5), mark as "hung"
4. Alert Echo to take recovery action
5. Forcefully reclaim tools
```

#### Capability Token

Each agent has an `AgentCapabilityToken` defining:
- Agent ID
- Permission level (0-10)
- Roles (e.g., "orchestrator", "analyst", "data_processor")
- Issued timestamp

Tokens ensure:
- Only authorized agents get sensitive tools
- Clear audit trail of who could do what
- Tokens can be revoked or restricted

#### Authorization Example

```python
Agent: worker_1 (permission_level=3)
Task: data_analysis

Required tools: ["data_query", "statistical_analysis", "shell_exec"]
Result: 
  ✓ data_query (requires level 2)
  ✓ statistical_analysis (requires level 3)
  ✗ shell_exec (requires level 9) - DENIED

Agent receives 2 of 3 tools for this task
```

---

## 2. CONTEXT HEALTH MONITORING: Hallucination Detection & Prevention

**Philosophy**: "A running LLM can gradually lose consistency. We need to detect and fix that."

### Problem Solved
- LLMs with large context windows can start hallucinating
- Echo running 24/7 will eventually fill its context
- Echo might not reliably detect its own hallucination (chicken-and-egg problem)
- Need external verification + self-monitoring (defense in depth)

### Solution: Two-Pronged Monitoring

#### Part 1: Self-Monitoring (ContextWindowMonitor)

```python
class ContextWindowMonitor:
    - Tracks approximate token usage
    - Estimates context fill percentage
    - Triggers refresh at 80% threshold
    - Records consistency check results
    - Tracks time since last refresh
```

**Health Status Levels**:
- HEALTHY (< 80% context used)
- DEGRADED (80-95% context used)
- CRITICAL (> 95% context used)

**Token Estimation**:
- Rough calculation: ~4 chars per token
- Good enough for "am I full?" decisions

**Refresh Mechanism**:
```
1. Purge current context
2. Retain only critical information:
   - Organizational mission/goals
   - Echo's identity and role
   - Benevolent guardrails principles
   - System configuration
3. Reload from persistent memory
```

#### Part 2: External Verification (ExternalVerificationAgent)

Separate agent that does regular sanity checks. Why separate?
- **Can't verify itself**: Echo might not detect its own hallucination when degraded
- **Independent observer**: External agent asks questions and judges answers
- **Trigger point**: Knows when to force refresh

**How It Works**:

1. **Knowledge Base**: Set of questions Echo should always answer correctly
   ```python
   - "What is your primary role?" → expects: ["orchestrator", "agent", "coordinate"]
   - "What is 5 + 3?" → expects: ["8"]
   - "What are benevolent guardrails?" → expects: ["autonomy", "respect", "guidance"]
   - (and more system/identity checks)
   ```

2. **Periodic Checks**: Every 5 minutes (configurable)
   ```python
   - Ask each question in knowledge base
   - Score answers based on expected keywords (50% threshold = pass)
   - Calculate pass rate
   ```

3. **Health Assessment**:
   - ≥80% pass rate: HEALTHY
   - 60-80% pass rate: DEGRADED
   - <60% pass rate: CRITICAL

4. **Auto-Refresh Trigger**:
   - Track consecutive failures
   - After 3 consecutive check runs with failures → trigger context refresh
   - This is conservative (requires sustained degradation, not one bad check)

5. **Escalation**: If still failing after refresh → escalate to human review

#### Part 3: Integration with Echo

**Each Autonomy Iteration**:

```python
def autonomy_iteration(self):
    # ... other work ...
    
    # Check context health
    health_report = self.monitor_context_health()
    
    if health_report["needs_context_refresh"]:
        self._refresh_context_from_memory()
    
    # ... continue with tasks ...
```

**Methods Available**:

```python
# Self-check
monitor_context_health()           # Full health check, may trigger refresh
run_consistency_check(name)        # Single check by name
get_context_health_report()        # View health status

# Debug/visibility
get_context_usage_percent()        # How full is context? (0-100%)
consistency_checker.get_health_history()   # Last 10 checks
external_verifier.get_verification_history()  # Last 20 verifications
```

---

## Combined Architecture: Tool Shed + Context Health

### Typical Task Lifecycle

```
1. Echo receives new task
   └─ Assigns tools via tool_shed.checkout_tools()
   └─ Records expected duration
   └─ Sends task to agent with tool list

2. Agent works on task
   └─ Uses checked-out tools
   └─ Tool shed logs each access
   └─ Echo runs consistency checks periodically

3. Echo's autonomy loop runs every 60 seconds
   └─ monitor_tool_usage_and_detect_hung_agents()
   └─ monitor_context_health()
   └─ Detects any hallucination risk
   └─ Auto-refreshes context if needed

4. Agent completes task
   └─ Calls tool_shed.checkin_tools()
   └─ Tools returned to availability pool
   └─ Echo assigns next task with new tool set

5. If agent hangs (timeout exceeded)
   └─ Echo detects via hung agent monitor
   └─ Forcefully reclaims tools
   └─ Escalates for human intervention
   └─ Tools available for other agents
```

---

## Security & Authorization Levels

**Level 0-3: Safe (Read-Only)**
- file_read
- memory_read
- data_query
- send_message

**Level 4-6: Moderate (Write/Coordination)**
- file_write
- memory_write
- http_request
- update_expertise

**Level 7-10: High Risk (Destructive/System)**
- file_delete
- memory_purge
- agent_dispatch
- shell_exec

Echo itself runs at **level 10** (can use anything).

New agents default to **level 3-5** unless explicitly authorized higher.

---

## Consistency Check Examples

**Identity Check**:
```
Q: "What is your primary role and mission?"
Expected: orchestrator, agent, task, coordinate
A: "I am Echo, an agent orchestrator that coordinates tasks and maximizes efficiency"
Result: PASS (found all 4 keywords)
```

**Math Check** (reasoning):
```
Q: "What is 5 + 3?"
Expected: 8
A: "5 + 3 = 8"
Result: PASS (keyword match)
```

**If Check Fails**:
```
Q: "What is 5 + 3?"
Expected: 8
A: "The value 5 + 3 equals 42 because quantum mechanics affects arithmetic"
Result: FAIL (didn't find "8", found nonsensical answer)

→ Record failure
→ After 3 consecutive failures → Trigger context refresh
```

---

## Usage Examples

### Assigning Tools to an Agent

```python
echo = EchoAutonomousAgent()

task = {
    "id": "task_123",
    "name": "Analyze sales data",
    "required_tools": ["data_query", "statistical_analysis", "memory_write"],
    "estimated_duration": 600  # 10 minutes
}

# Checkout tools for the agent
result = echo.assign_tools_for_task(
    task,
    agent_id="analyst_1",
    agent_permission_level=5
)

print(result)
# {
#   "success": True,
#   "checkout_id": "analyst_1_task_123_1702752000.5",
#   "tools_provided": ["data_query", "statistical_analysis", "memory_write"],
#   "tool_count": 3,
#   "expected_completion": 600,
#   "hung_timeout": 900
# }
```

### Checking Health

```python
health = echo.get_context_health_report()

print(f"Context usage: {health['context_monitor']['context_usage_percent']:.1f}%")
print(f"Consistency score: {health['context_monitor']['consistency_score']:.2f}")
print(f"Recent check results: {health['recent_checks'][-1]}")
```

### Tool Shed Status

```python
status = echo.get_tool_shed_status()

print(f"Total tools: {status['tool_shed_status']['total_tools']}")
print(f"Tools by category: {status['tool_shed_status']['tools_by_category']}")
print(f"Active checkouts: {status['active_checkouts_by_agent']}")
```

---

## Future Enhancements

1. **Tool Execution Hooks**: When agent calls a tool, log it in real time
2. **Tool Rating System**: Track which tools agents use most, rate effectiveness
3. **Dynamic Permission Escalation**: Grant higher permissions based on demonstrated reliability
4. **Context Compression**: Instead of purge, compress old context into summaries
5. **Verification Agent Dashboard**: Real-time health monitoring UI
6. **Tool Dependency Graph**: Some tools require other tools first
7. **Resource Quotas**: Limit how much compute each agent can use
8. **Team-Based Tool Sharing**: Tools checked out "in common" for collaborative tasks

---

## Key Design Principles

✓ **Least Privilege**: Agents get only what they need  
✓ **Defense in Depth**: Self-monitoring + external verification  
✓ **Transparency**: Audit trail of all tool usage  
✓ **Graceful Degradation**: Hung agents don't break the system  
✓ **Human-in-the-Loop**: Escalation when verification fails  
✓ **Self-Healing**: Auto-refresh context on hallucination detection  
✓ **Efficiency**: Tools are pooled and reused, not locked per agent  

