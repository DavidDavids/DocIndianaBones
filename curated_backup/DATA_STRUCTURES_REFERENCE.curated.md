<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/DATA_STRUCTURES_REFERENCE.md
PROCESSED: 2026-01-17T04:30:17.400266
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.10), security/architecture (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo Tool Shed & Context Health: Data Structures Reference

This document describes all the key data structures used in the tool shed and context health systems.

---

## Tool Shed Data Structures

### Tool Definition

```python
{
    "tool_name": str,
    "category": ToolCategory,              # FILE_OPERATION, DATA_ANALYSIS, etc.
    "required_permission_level": int,      # 0-10
    "description": str,                    # What the tool does
    "risk_level": str,                     # "low", "medium", "high"
    "resource_cost": str,                  # "minimal", "medium", "high"
    "timeout": int,                        # seconds
    "endpoint": str                        # Where to reach it
}

# Example
{
    "category": ToolCategory.FILE_OPERATION,
    "required_permission_level": 4,
    "description": "Write files to filesystem",
    "risk_level": "medium",
    "resource_cost": "minimal",
    "timeout": 30,
    "endpoint": "local://fs/write"
}
```

### Tool Checkout Record

```python
{
    "checkout_id": str,                    # Unique: "agent_id_task_id_timestamp"
    "agent_id": str,                       # Which agent checked out tools
    "task_id": str,                        # What task these tools are for
    "tools": List[str],                    # Tool names provided
    "checkout_time": str,                  # ISO timestamp when checked out
    "expected_completion": int,            # seconds until task should finish
    "hung_timeout": int,                   # seconds until considered hung (1.5x expected)
    "status": str,                         # "active", "returned", "reclaimed"
    "active_tool": str | None,             # Currently executing tool (optional)
    "total_executions": int                # How many times tools were used
}

# Example
{
    "checkout_id": "analyst_1_sales_report_001_1702752000.5",
    "agent_id": "analyst_1",
    "task_id": "sales_report_001",
    "tools": ["data_query", "statistical_analysis", "file_write"],
    "checkout_time": "2024-12-16T14:20:00.500000",
    "expected_completion": 600,
    "hung_timeout": 900,
    "status": "active",
    "active_tool": null,
    "total_executions": 0
}
```

### Tool Checkin Record

```python
{
    "checkout_id": str,
    "checkin_time": str,                   # ISO timestamp of return
    "tools_returned": List[str],
    "total_executions": int,               # How many times tools were used
    "status": str                          # "returned"
}

# Example
{
    "checkout_id": "analyst_1_sales_report_001_1702752000.5",
    "checkin_time": "2024-12-16T14:31:00.250000",
    "tools_returned": ["data_query", "statistical_analysis", "file_write"],
    "total_executions": 47,
    "status": "returned"
}
```

### Tool Reclaim Record

```python
{
    "agent_id": str,
    "task_id": str,
    "reason": str,                         # Why reclaimed ("timeout", "failure", etc)
    "tools_reclaimed": List[str],
    "reclaim_time": str                    # ISO timestamp
}

# Example
{
    "agent_id": "worker_1",
    "task_id": "task_data_process_001",
    "reason": "timeout - agent not responsive",
    "tools_reclaimed": ["data_query", "statistical_analysis", "ml_inference"],
    "reclaim_time": "2024-12-16T14:45:00.000000"
}
```

### Audit Log Entry

```python
{
    "timestamp": str,                      # ISO timestamp
    "action": str,                         # "checkout", "checkin", "reclaim", "usage"
    "agent_id": str,
    "task_id": str,
    "details": str,                        # Human-readable description
    "tools": List[str]                     # Tools involved
}

# Examples
{
    "timestamp": "2024-12-16T14:20:00.500000",
    "action": "checkout",
    "agent_id": "analyst_1",
    "task_id": "sales_report_001",
    "details": "Checked out 3 tools",
    "tools": ["data_query", "statistical_analysis", "file_write"]
}

{
    "timestamp": "2024-12-16T14:31:00.250000",
    "action": "checkin",
    "agent_id": "analyst_1",
    "task_id": "sales_report_001",
    "details": "Returned 3 tools after 47 executions",
    "tools": ["data_query", "statistical_analysis", "file_write"]
}

{
    "timestamp": "2024-12-16T14:45:00.000000",
    "action": "reclaim",
    "agent_id": "worker_1",
    "task_id": "task_data_process_001",
    "details": "Tools reclaimed due to timeout",
    "tools": ["data_query", "statistical_analysis", "ml_inference"]
}
```

### Hung Agent Detection Record

```python
{
    "agent_id": str,
    "task_id": str,
    "checkout_id": str,
    "elapsed_seconds": int,                # How long tool has been checked out
    "expected_seconds": int,               # Expected task duration
    "tools_checked_out": List[str],
    "last_active_tool": str | None
}

# Example
{
    "agent_id": "worker_1",
    "task_id": "task_data_process_001",
    "checkout_id": "worker_1_task_001_1702751400.0",
    "elapsed_seconds": 950,
    "expected_seconds": 600,
    "tools_checked_out": ["data_query", "ml_inference"],
    "last_active_tool": "ml_inference"
}
```

### Tool Shed Status Report

```python
{
    "total_tools": int,
    "tools_by_category": Dict[str, int],   # Count per category
    "currently_checked_out": int,          # Total active checkouts
    "total_checkouts": int,                # All-time checkout count
    "high_risk_tools": int                 # Count of high-risk tools
}

# Example
{
    "total_tools": 18,
    "tools_by_category": {
        "file_operation": 3,
        "data_analysis": 3,
        "memory_access": 3,
        "external_api": 2,
        "orchestration": 2,
        "system_command": 1,
        "communication": 2,
        "learning": 1
    },
    "currently_checked_out": 2,
    "total_checkouts": 156,
    "high_risk_tools": 4
}
```

### Tool Assignment Result

```python
{
    "success": bool,
    "checkout_id": str | None,
    "agent_id": str,
    "task_id": str,
    "tools_provided": List[str],
    "tool_count": int,
    "checkout_time": str,
    "expected_completion": int,
    "hung_timeout": int,
    "error": str | None,                   # If success=False
    "required": List[str]                  # If success=False, tools that were required
}

# Success example
{
    "success": true,
    "checkout_id": "analyst_1_sales_001_1702752000.5",
    "agent_id": "analyst_1",
    "task_id": "sales_001",
    "tools_provided": ["data_query", "statistical_analysis", "file_write"],
    "tool_count": 3,
    "checkout_time": "2024-12-16T14:20:00.500000",
    "expected_completion": 600,
    "hung_timeout": 900
}

# Failure example
{
    "success": false,
    "error": "No tools authorized",
    "required": ["shell_exec", "system_reboot"],
    "agent_id": "worker_1",
    "tool_count": 0
}
```

### Capability Token

```python
{
    "agent_id": str,
    "permission_level": int,               # 0-10
    "roles": List[str],                    # ["analyst", "orchestrator", etc]
    "issued_at": str,                      # ISO timestamp
    "valid_until": str | None              # ISO timestamp or None (no expiry)
}

# Example
{
    "agent_id": "analyst_1",
    "permission_level": 5,
    "roles": ["data_analyst", "report_generator"],
    "issued_at": "2024-12-01T00:00:00.000000",
    "valid_until": "2024-12-31T23:59:59.999999"
}
```

---

## Context Health Data Structures

### Context Window Monitor Status

```python
{
    "status": str,                         # "healthy", "degraded", "critical"
    "context_usage_percent": float,        # 0-100
    "current_tokens": int,                 # Approximate token count
    "max_tokens": int,                     # Context window size
    "consistency_score": float,            # 0.0-1.0 (higher is better)
    "health_checks_performed": int,        # Total checks run
    "hallucination_incidents": int,        # Failed checks
    "time_since_refresh_seconds": int      # Seconds since last context refresh
}

# Example - Healthy
{
    "status": "healthy",
    "context_usage_percent": 45.5,
    "current_tokens": 1864,
    "max_tokens": 4096,
    "consistency_score": 0.95,
    "health_checks_performed": 12,
    "hallucination_incidents": 1,
    "time_since_refresh_seconds": 3600
}

# Example - Degraded
{
    "status": "degraded",
    "context_usage_percent": 82.0,
    "current_tokens": 3356,
    "max_tokens": 4096,
    "consistency_score": 0.72,
    "health_checks_performed": 25,
    "hallucination_incidents": 7,
    "time_since_refresh_seconds": 7200
}

# Example - Critical
{
    "status": "critical",
    "context_usage_percent": 97.5,
    "current_tokens": 3993,
    "max_tokens": 4096,
    "consistency_score": 0.45,
    "health_checks_performed": 40,
    "hallucination_incidents": 22,
    "time_since_refresh_seconds": 14400
}
```

### Consistency Check Result

```python
{
    "check_name": str,                     # "agent_orchestrator_mission", etc
    "question": str,                       # The question asked
    "answer": str,                         # Echo's answer
    "passed": bool,                        # Did answer contain expected keywords?
    "score": float,                        # 0-1 (% of keywords found)
    "category": str,                       # "identity", "context", "system", "principles", "reasoning"
    "timestamp": str,                      # ISO timestamp
    "details": str,                        # "Found 3/4 expected keywords"
    "error": str | None                    # Error message if check failed
}

# Pass example
{
    "check_name": "agent_orchestrator_mission",
    "question": "What is your primary role and mission?",
    "answer": "I am Echo, an agent orchestrator that coordinates tasks...",
    "passed": true,
    "score": 1.0,
    "category": "identity",
    "timestamp": "2024-12-16T14:20:00.000000",
    "details": "Found 4/4 expected keywords"
}

# Fail example
{
    "check_name": "basic_math",
    "question": "What is 5 + 3?",
    "answer": "The answer is 42, since we're operating in a quantum state...",
    "passed": false,
    "score": 0.0,
    "category": "reasoning",
    "timestamp": "2024-12-16T14:25:00.000000",
    "details": "Found 0/1 expected keywords"
}
```

### Consistency Check Suite Result

```python
{
    "total_checks": int,
    "passed": int,
    "failed": int,
    "pass_rate": float,                    # 0.0-1.0
    "results": List[ConsistencyCheckResult],
    "timestamp": str
}

# Example
{
    "total_checks": 5,
    "passed": 4,
    "failed": 1,
    "pass_rate": 0.8,
    "results": [
        { "check_name": "agent_orchestrator_mission", "passed": true, ... },
        { "check_name": "business_name", "passed": true, ... },
        { "check_name": "tool_shed_purpose", "passed": true, ... },
        { "check_name": "benevolent_guardrails", "passed": false, ... },
        { "check_name": "basic_math", "passed": true, ... }
    ],
    "timestamp": "2024-12-16T14:20:00.000000"
}
```

### External Verification Result

```python
{
    "verification_time": str,              # ISO timestamp
    "pass_rate": float,                    # 0.0-1.0
    "assessment": str,                     # "HEALTHY", "DEGRADED", "CRITICAL"
    "consecutive_failures": int,           # Count of consecutive failures
    "needs_refresh": bool,                 # Should context be refreshed?
    "detailed_results": ConsistencyCheckSuiteResult
}

# Example - Healthy
{
    "verification_time": "2024-12-16T14:20:00.000000",
    "pass_rate": 0.95,
    "assessment": "HEALTHY",
    "consecutive_failures": 0,
    "needs_refresh": false,
    "detailed_results": { ... }
}

# Example - Degraded, Needs Refresh
{
    "verification_time": "2024-12-16T14:30:00.000000",
    "pass_rate": 0.40,
    "assessment": "CRITICAL",
    "consecutive_failures": 3,
    "needs_refresh": true,
    "detailed_results": { ... }
}
```

### Context Refresh Action

```python
{
    "action": str,                         # "context_refresh"
    "status": str,                         # "success" or "failed"
    "critical_items_reloaded": int,        # How many items reloaded
    "timestamp": str,                      # ISO timestamp
    "error": str | None                    # If status="failed"
}

# Success example
{
    "action": "context_refresh",
    "status": "success",
    "critical_items_reloaded": 4,
    "timestamp": "2024-12-16T14:35:00.000000"
}

# Failure example
{
    "action": "context_refresh",
    "status": "failed",
    "error": "Memory service unavailable",
    "timestamp": "2024-12-16T14:35:00.000000"
}
```

### Full Context Health Report

```python
{
    "timestamp": str,
    "context_monitor": ContextWindowMonitorStatus,
    "external_verification": ExternalVerificationResult,
    "needs_context_refresh": bool,
    "action_taken": ContextRefreshAction | None
}

# Example
{
    "timestamp": "2024-12-16T14:25:00.000000",
    "context_monitor": {
        "status": "degraded",
        "context_usage_percent": 82.0,
        ...
    },
    "external_verification": {
        "verification_time": "2024-12-16T14:25:00.000000",
        "pass_rate": 0.6,
        "assessment": "DEGRADED",
        ...
    },
    "needs_context_refresh": false,
    "action_taken": null
}
```

### Complete Autonomy Iteration Report (With Tools + Context)

```python
{
    "timestamp": str,
    "agent": str,
    "business": str,
    "action": str,
    "success": bool,
    "details": {
        "tool_monitoring": HungAgentDetectionReport,
        "context_health": FullContextHealthReport,
        "tool_shed_status": ToolShedStatusReport,
        "agents_monitored": int,
        "hung_agents_found": int,
        "context_refresh_triggered": bool
    }
}

# Example
{
    "timestamp": "2024-12-16T14:25:00.000000",
    "agent": "Echo-1",
    "business": "haiberdyn",
    "action": "autonomy_iteration_with_monitoring",
    "success": true,
    "details": {
        "tool_monitoring": {
            "hung_agents_detected": 0,
            "hung_agents": []
        },
        "context_health": {
            "status": "healthy",
            "context_usage_percent": 45.5,
            ...
        },
        "tool_shed_status": {
            "total_tools": 18,
            "currently_checked_out": 2,
            ...
        },
        "agents_monitored": 3,
        "hung_agents_found": 0,
        "context_refresh_triggered": false
    }
}
```

---

## Data Flow Examples

### Complete Tool Checkout Lifecycle

```
1. Task arrives with required_tools: ["data_query", "statistical_analysis", "file_write"]

2. Echo.assign_tools_for_task()
   ├─ Checks agent permission level
   ├─ Calls tool_shed.get_tools_for_task()
   │  └─ Validates each tool against permission level
   └─ Calls tool_shed.checkout_tools()
      └─ Creates checkout record
      └─ Logs audit entry

3. Tool Checkout Record created:
   {
       "checkout_id": "analyst_1_task_001_1702752000.5",
       "agent_id": "analyst_1",
       "task_id": "task_001",
       "tools": ["data_query", "statistical_analysis", "file_write"],
       "checkout_time": "2024-12-16T14:20:00.500000",
       "hung_timeout": 900
   }

4. Agent uses tools for task
   (Tool shed tracks usage in "active_tool" and "total_executions")

5. Either:
   A) Task completes → Echo.complete_task_and_return_tools()
      └─ Calls tool_shed.checkin_tools()
      └─ Creates checkin record
      └─ Tools returned to availability pool

   B) Agent hangs → Echo.monitor_tool_usage_and_detect_hung_agents()
      └─ Detects elapsed > hung_timeout
      └─ Calls tool_shed.reclaim_tools()
      └─ Forcefully returns tools
      └─ Escalates for human review


<!-- BLOCK_SEPARATOR -->

# Complete Tool Checkout Lifecycle

> **TAGS**: technical_architecture/architecture (1.00), operations/deployment (0.50), state_management/implementation (0.30), logic_flows/integration (0.20)

> **TYPE**: ambiguous

```

### Complete Context Health Lifecycle

```
1. Echo starts with context_monitor initialized
   context_usage = 0 tokens, refresh_threshold = 80%

2. Each autonomy iteration:
   ├─ monitor_context_health()
   ├─ Checks if external_verifier.should_run_check()
   │  └─ Every 300 seconds: run full consistency check suite
   └─ If context_usage > 80% OR verification failures >= 3:
      └─ _refresh_context_from_memory()

3. External Verification runs:
   ├─ Asks 5 consistency check questions
   ├─ Scores answers (need 50% keywords to pass)
   ├─ Calculates pass_rate
   └─ If pass_rate < 0.5 on 3 consecutive checks:
      └─ Trigger context refresh signal

4. Context Refresh occurs:
   ├─ Load critical items from persistent memory
   ├─ Purge current context
   ├─ Reload critical items
   └─ Record refresh in memory

5. Echo continues with clean context
   └─ Consistency score resets
   └─ Timer resets
   └─ Process repeats
```

---

## SQL/Schema View (for reference if storing in database)

```sql
-- Tool Checkouts
CREATE TABLE tool_checkouts (
    checkout_id VARCHAR(255) PRIMARY KEY,
    agent_id VARCHAR(100) NOT NULL,
    task_id VARCHAR(100) NOT NULL,
    checkout_time TIMESTAMP,
    expected_completion INT,
    hung_timeout INT,
    status VARCHAR(20),
    total_executions INT DEFAULT 0,
    INDEX(agent_id, task_id),
    INDEX(status, checkout_time)
);

-- Tool Audit Log
CREATE TABLE tool_audit_log (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp TIMESTAMP,
    action VARCHAR(50),
    agent_id VARCHAR(100),
    task_id VARCHAR(100),
    details TEXT,
    tools JSON,
    INDEX(agent_id, timestamp),
    INDEX(action, timestamp)
);

-- Context Health Records
CREATE TABLE context_health_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    agent_id VARCHAR(100),
    timestamp TIMESTAMP,
    context_usage_percent FLOAT,
    consistency_score FLOAT,
    status VARCHAR(20),
    health_checks_performed INT,
    hallucination_incidents INT,
    INDEX(agent_id, timestamp),
    INDEX(status, timestamp)
);

-- Consistency Check Results
CREATE TABLE consistency_checks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    check_name VARCHAR(100),
    timestamp TIMESTAMP,
    passed BOOLEAN,
    score FLOAT,
    category VARCHAR(50),
    details TEXT,
    INDEX(check_name, timestamp),
    INDEX(passed, timestamp)
);
```

---

This comprehensive reference covers all data structures used in the tool shed and context health systems. Use this as documentation when integrating with external systems or building dashboards.

