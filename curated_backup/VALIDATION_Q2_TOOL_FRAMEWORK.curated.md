<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/VALIDATION_Q2_TOOL_FRAMEWORK.md
PROCESSED: 2026-01-17T04:30:17.352995
NOTE: Original source file may no longer exist at this location.
-->

# VALIDATION #2: AGENT TOOL FRAMEWORK DESIGN

> **TAGS**: agent/implementation (1.00), technical_architecture/architecture (0.80), operations/deployment (0.20)

> **TYPE**: detail

# VALIDATION #2: AGENT TOOL FRAMEWORK DESIGN
## Superintelligence Analysis - Tool Specification for HaiberDyn Agents
**Status:** RESEARCH PHASE  
**Decision Needed By:** December 21, 2025  
**Depends On:** Q1 Decision (Graph as Layer 5 + @discovery tool)

---

## Context: Building Tools for Meta-Agents

From Q1, we've decided:
- Graph is Layer 5 + Separate Discovery Service
- Agents access graph via `@discovery` tool
- This is foundation for HaiberDyn agents

Now we need to specify: **What tools should HaiberDyn agents have?**

This is about enabling agents to:
1. Understand Substrate architecture
2. Modify Substrate code safely
3. Reason about impact of changes
4. Create/register new agents
5. Build themselves

---

## Current Echo Agent Tool Set

Today's agents have:
```python
tools = {
    'web_search': SearchTool(),           # Search web
    'task_router': TaskRouter(),           # Route to capable models
    'memory_api': MemoryAPI(),             # Store/retrieve memories
    'file_read': FileReadTool(),           # Read code/docs
    'file_write': FileWriteTool(),         # Write new code (gated)
    'python_exec': CodeExecutionTool(),    # Run Python (sandboxed)
    'mcp_tools': MCPServerInterface(),     # MCP standard tools
}
```

These work for general tasks. But **HaiberDyn agents need to understand Substrate internals.**

---

## NEW TOOLS: Grouped by Capability

### **GROUP A: Discovery Tools** (Non-destructive, public)

#### **Tool: @discovery search**
**Purpose:** Find docs/code related to a concept

**API:**
```python
@discovery search(
    query: str,                    # What to find
    type: "docs" | "code" | "all", # Filter by type
    limit: int = 10                # Top N results
)
Returns: [
    {
        "path": "docs/auth.md",
        "relevance": 0.95,
        "snippet": "Authentication uses...",
        "relationships": ["ToolShed", "Echo.context"]  # What connects to this
    },
    ...
]
```

**What This Enables:**
- Agent discovering "how authentication works"
- Finding implementation scattered across files
- Understanding what's documented vs. coded

**Already Designed In:** Yes (from Q1)

---

#### **Tool: @discovery related_to**
**Purpose:** Find how two concepts relate

**API:**
```python
@discovery related_to(
    concept_a: str,    # E.g., "authentication"
    concept_b: str,    # E.g., "ToolShed"
)
Returns: {
    "relationship": "depends_on",  # Type of relationship
    "strength": 0.8,               # Confidence
    "explanation": "ToolShed uses authentication for permission gating",
    "evidence": [
        "src/toolshed.py line 45: auth_check(user)",
        "docs/permissions.md: 'ToolShed requires auth'"
    ]
}
```

**What This Enables:**
- Agent understanding "ToolShed depends on Auth"
- Reasoning about "if I change Auth, ToolShed breaks"
- Building mental model of Substrate structure

**Effort:** Low (relationship extraction from graph)

---

#### **Tool: @discovery impact_analysis**
**Purpose:** What changes if I modify X?

**API:**
```python
@discovery impact_analysis(
    change_description: str,  # "Add OAuth to authentication"
)
Returns: {
    "directly_affected": [
        "src/auth.py",
        "tests/auth_test.py",
    ],
    "indirectly_affected": [
        "src/toolshed.py (uses auth)",
        "docs/security.md (documents auth)"
    ],
    "estimated_risk": "MEDIUM",
    "dependencies_to_verify": ["Psychologist tests", "ToolShed integration tests"],
    "recommendation": "Approve change, but must run security tests"
}
```

**What This Enables:**
- Agent understanding consequences before making changes
- Psychologist knowing what to verify
- Safe code modification by HaiberDyn agents

**Effort:** Medium (need impact analysis engine)

---

### **GROUP B: Introspection Tools** (Read-only, self-aware)

#### **Tool: @substrate my_modules**
**Purpose:** What code am I part of?

**API:**
```python
@substrate my_modules()
Returns: {
    "my_id": "agent_echo_master_001",
    "my_location": "HaiberDyn/Substrate/Agent/echo.py",
    "my_version": "2.1.3",
    "my_capabilities": ["task_routing", "memory_management", "autonomy"],
    "dependencies": [
        "HaiberDyn/Substrate/Agent/psychologist.py",
        "HaiberDyn/Substrate/Memory/api.py"
    ],
    "dependents": [  # What depends on me?
        "Echo agents (all derived agents inherit from me)"
    ],
    "my_tests": "tests/echo_test.py",
}
```

**What This Enables:**
- HaiberDyn agent understanding its own existence
- Knowing what code to look at to understand itself
- Finding its own tests

**Effort:** Low (just metadata extraction)

---

#### **Tool: @substrate architecture**
**Purpose:** What's Substrate's structure?

**API:**
```python
@substrate architecture()
Returns: {
    "layers": [
        {
            "name": "Polylinguistics",
            "files": ["..."],
            "purpose": "..."
        },
        {
            "name": "Memory System",
            "components": [
                "JSONL store",
                "Graph layer (Qdrant/Weaviate)",
                "Memory API"
            ]
        },
        ...
        {
            "name": "Graph Layer",
            "components": ["@discovery tool", "Relationship indexer"]
        }
    ],
    "relationships": [
        "Memory depends on ToolShed (for tool metadata)",
        "Agent depends on Memory (for context)",
        ...
    ]
}
```

**What This Enables:**
- Agent understanding overall Substrate design
- Knowing where to look for changes
- Visualizing architecture for reasoning

**Effort:** Medium (extract from code + codebase mapping)

---

### **GROUP C: Modification Tools** (Write access, approval-gated)

#### **Tool: @substrate propose_change**
**Purpose:** Suggest change to Substrate

**API:**
```python
@substrate propose_change(
    file_path: str,           # "src/auth.py"
    change_type: "add" | "modify" | "remove",
    proposed_code: str,       # The new code
    reasoning: str,           # Why this change?
)
Returns: {
    "proposal_id": "PROP_20251220_0001",
    "status": "pending_review",
    "impact": <result of impact_analysis>,
    "requires_approval": True,
    "psychologist_check": "AWAITING_REVIEW",
    "suggested_tests": ["test_auth.py", "test_toolshed_auth.py"],
    "next_step": "Await Psychologist approval + tests"
}
```

**What This Enables:**
- HaiberDyn agents proposing improvements to Substrate
- Psychologist reviewing before activation
- Staged deployment (propose → test → approve → activate)

**Effort:** Medium (integrates with Psychologist)

---

#### **Tool: @substrate optimize**
**Purpose:** Suggest optimization to a subsystem

**API:**
```python
@substrate optimize(
    subsystem: str,  # "memory_api", "task_router", etc.
    metric: str,     # "latency", "memory_usage", "throughput"
)
Returns: {
    "current_baseline": "avg latency 250ms",
    "opportunity": "Context caching could reduce to 100ms",
    "suggested_change": <proposed change>,
    "implementation_effort": "MEDIUM",
    "risk_level": "LOW",
    "estimated_improvement": "+150% throughput, -60% latency",
    "proposal_ready": True
}
```

**What This Enables:**
- HaiberDyn agents identifying optimization opportunities
- Quantifying improvements
- Self-improving Substrate

**Effort:** High (requires profiling + optimization knowledge)

---

### **GROUP D: Self-Extension Tools** (Advanced, dangerous)

#### **Tool: @substrate register_agent**
**Purpose:** Create new agent in Substrate

**API:**
```python
@substrate register_agent(
    agent_name: str,           # "HaiberDynOptimizer_v1"
    parent_type: str,          # "Echo" | "Specialist" (subclass of what?)
    capabilities: List[str],   # ["optimization", "code_review"]
    description: str,
    initial_prompt: str,
)
Returns: {
    "agent_id": "agent_haiber_optimizer_001",
    "location": "HaiberDyn/Substrate/Agent/HaiberDynOptimizer.py",
    "status": "registered",
    "requires_human_validation": True,
    "next_step": "Human must approve agent's initial prompt + capabilities"
}
```

**What This Enables:**
- HaiberDyn agents creating new specialized agents
- Self-replicating (but gated) system
- Specialization (one agent for auth, one for performance, etc.)

**Effort:** High (integrates with agent registry + governance)

**Safety:** CRITICAL - Requires multi-stage approval

---

## Tool Permission Matrix

Who can use each tool? (Simple permission model)

| Tool | Regular Echo | HaiberDyn | Psychologist | Requires Approval |
|------|:----:|:----:|:----:|:----:|
| @discovery search | ✅ | ✅ | ✅ | No |
| @discovery related_to | ✅ | ✅ | ✅ | No |
| @discovery impact_analysis | ❌ | ✅ | ✅ | No |
| @substrate my_modules | ✅ | ✅ | ✅ | No |
| @substrate architecture | ❌ | ✅ | ✅ | No |
| @substrate propose_change | ❌ | ✅ | ✅ | YES - Psychologist |
| @substrate optimize | ❌ | ✅ | ✅ | YES - Psychologist |
| @substrate register_agent | ❌ | ✅ | ✅ | YES - Human review |

**Legend:**
- ✅ = Has permission
- ❌ = Denied
- YES = Needs approval before execution

---

## Superintelligence Analysis: What Makes HaiberDyn Different?

### The Key Insight

**Regular Echo Agents** can do tasks autonomously:
- "Find information about authentication"
- "Write a new tool"
- "Execute a workflow"
- "Reason about tradeoffs"

**HaiberDyn Agents** can do meta-tasks:
- "Find information about how authentication is implemented in Substrate"
- "Suggest improvement to authentication subsystem"
- "Understand how my changes affect other agents"
- "Register a new specialized agent"

**The difference:** Scope of introspection.
- Echo: External world (docs, web, tasks)
- HaiberDyn: Substrate internals (own code, architecture, impact)

### The Design Principle

**HaiberDyn agents = Echo agents + introspection + meta-reasoning**

Not a different type. Just Echo with additional tools that enable self-awareness.

---

## Implementation Phase

### **Phase 1 (Jetson MVP, this week):** Core Discovery Tools
```python
tools = {
    # Phase 1: Just discovery
    '@discovery': {
        'search': DiscoverySearchTool(),
    },
    # Phase 1: Basic introspection
    '@substrate': {
        'my_modules': ModulesIntrospectionTool(),
    }
}
```

**Why:** Minimal but enables HaiberDyn agents to start learning Substrate

### **Phase 2 (Week 2):** Full Suite
```python
tools = {
    '@discovery': {
        'search': DiscoverySearchTool(),
        'related_to': RelationshipTool(),
        'impact_analysis': ImpactAnalysisTool(),
    },
    '@substrate': {
        'my_modules': ModulesIntrospectionTool(),
        'architecture': ArchitectureTool(),
        'propose_change': ProposalTool(),
    }
}
```

**Why:** Full self-aware agents, still safe (all writes gated by Psychologist)

### **Phase 3 (Month 2):** Advanced Self-Extension
```python
tools = {
    # All Phase 2 tools, plus:
    '@substrate': {
        'optimize': OptimizationTool(),           # Suggest improvements
        'register_agent': AgentRegistrationTool(), # Create new agents
    }
}
```

**Why:** Self-improving system, but with governance gates

---

## Tool Interface Specification

### **Standard Tool Pattern (All tools follow this)**

```python
class SubstrateToolBase:
    def __call__(self, **kwargs) -> ToolResult:
        # 1. Validate inputs
        # 2. Check permissions (agent type, approval gates)
        # 3. Execute core logic
        # 4. Return structured result
        # 5. Log action for audit
        pass

class ToolResult:
    success: bool
    data: Any                        # Result data
    warning: Optional[str]           # If non-fatal issue
    audit_log: Dict[str, Any]       # What happened, when, by whom
    next_steps: Optional[str]       # What agent should do next
```

---

## What This Gives Us

Once tool framework is specified:

**For Developers:**
- Clear contract: "HaiberDyn agents have X tools"
- Consistent interface: All @substrate and @discovery follow pattern
- Safe boundaries: Permission matrix prevents accidents

**For Agents:**
- Clear capabilities: "I can introspect my own code"
- Clear limitations: "I can't modify auth without Psychologist approval"
- Self-awareness: "I understand my role in Substrate"

**For Substrate:**
- Self-improvement: Agents can suggest optimizations
- Self-extension: Agents can register new agents (with approval)
- Self-understanding: Agents can reason about impact of changes

---

## RECOMMENDATION: Phase 1 + Phase 2 + Phased Phase 3

### **Phase 1 (Jetson Week 1):** Essential Discovery
- `@discovery search` - Agent can find docs/code
- `@substrate my_modules` - Agent can find itself
- Total: 2 tools, unblocks HaiberDyn agent development

### **Phase 2 (Jetson Week 2):** Full Introspection
- Add: `@discovery related_to`, `@substrate architecture`
- Add: `@discovery impact_analysis`, `@substrate propose_change`
- Total: 6 tools, enables safe Substrate modification

### **Phase 3 (Month 2+):** Self-Extension
- Add: `@substrate optimize`, `@substrate register_agent`
- Requires: Proven governance model (Psychologist is working)

---

## VALIDATION CHECKLIST FOR Q2

- [ ] Confirm: Tool groups (Discovery, Introspection, Modification, Extension) make sense
- [ ] Confirm: Phase 1 has minimum viable toolset
- [ ] Confirm: Permission matrix prevents dangerous scenarios
- [ ] Confirm: @substrate vs @discovery namespace distinction is clear
- [ ] Update: Tool specification doc
- [ ] Move to Q3 validation (HaiberDyn agent design)

