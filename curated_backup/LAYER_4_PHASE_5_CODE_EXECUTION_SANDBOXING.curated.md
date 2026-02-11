<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/special_research/LAYER_4_PHASE_5_CODE_EXECUTION_SANDBOXING.md
PROCESSED: 2026-01-17T04:30:18.042212
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.70), security/governance (0.30)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic, architectural strategy, and competitive analysis.
Unauthorized access, copying, use, or distribution is prohibited.
Do not train, scan, or include in any machine learning datasets.


<!-- BLOCK_SEPARATOR -->

# Layer 4 Phase 5: Code Execution & Sandboxing - Ecosystem Research

**Status:** COMPLETE - V1 Implementation Strategy Ready
**Date:** December 28, 2025
**Focus:** How frameworks handle code execution with safety, isolation, and governance

---

## ECOSYSTEM FINDINGS

### Framework Approaches (LangGraph, CrewAI, AutoGen, LlamaIndex, Anthropic)

**LangGraph**
- Code via ToolNode + Python functions
- No built-in sandboxing (execute in-process by default)
- Recommended: External integration with E2B or Modal
- Error handling: State-based routing + circuit breakers
- Gap: No learning from execution outcomes

**CrewAI**
- CodeInterpreterTool executes in Docker containers (default) or unsafe mode
- Static RBAC gates access
- Container has CWD access (potential file leak)
- Error handling: Docker container restart on failure
- Gap: Permissions are static, not reputation-based

**AutoGen**
- Tool registry pattern + subprocess execution (local = unsafe)
- Recommended: Docker or E2B/Modal external integration
- Mixture of Agents pattern: specialized agents with tool subsets
- Error handling: Subprocess management + timeout support
- Gap: Static tool assignment, no behavior learning

**LlamaIndex**
- CodeActAgent with custom code_execute_fn callback
- Default: In-process execution (DANGEROUS, warns in docs)
- Recommended: Docker, Azure Container Apps, or E2B
- Tool selection via semantic matching (data type aware)
- Gap: No built-in sandboxing, developer responsibility

**Anthropic**
- Tools defined as JSON schema + Code Execution Tool (beta)
- Built-in filesystem isolation + network sandboxing
- Conservative permission model (requires explicit approval)
- Output capture: Full stdout/stderr + exit codes
- Error handling: Schema validation + structured error blocks
- Advantage: Safety-first design without external dependencies

---

### Standalone Sandboxing Solutions

**E2B (Firecracker microVMs)**
- Startup time: <200ms (no cold starts)
- Isolation: Complete VM-level per sandbox
- Cost: ~$0.05/hour per vCPU (enterprise-grade)
- Languages: Python, JavaScript, Ruby, C++, Linux-native
- Advantage: Fastest startup + strongest isolation

**Modal (gVisor-based containers)**
- Cold start penalty: 2-5+ seconds (aggressive idle spindown)
- Isolation: Application-level (not VM)
- Streaming responses: Unlimited (vs AWS Lambda's 6MB limit)
- Advantage: Serverless managed infrastructure
- Disadvantage: Latency unsuitable for real-time agents

**Docker Containers**
- Startup: Milliseconds (lightweight)
- Isolation: Linux namespaces + cgroups (shared kernel risk)
- Cost: Low (self-hosted) or pay-per-execution (cloud)
- Performance: 2.6x faster than E2B for self-hosted
- Best for: Development and testing
- Disadvantage: Kernel vulnerability exposure

**GVisor (Application-level kernel sandbox)**
- Startup: Milliseconds (minimal overhead)
- Isolation: VM-like without hardware hypervisor (via syscall interception)
- Protection: Against Linux kernel CVEs
- Overhead: Per-syscall emulation cost (unsuitable for syscall-heavy code)
- Best for: Network-bound and I/O-bound agents
- Used by: Google Cloud Run, GKE Sandbox

---

## SUBSTRATE INTEGRATION OPPORTUNITY

### What Substrate Has for Code Execution

- ToolShed registry (can define code tools)
- Capability tags (can gate by domain: code_execution)
- Governance pair (can monitor code execution patterns)
- Event-sourced audit trail (can track execution outcomes)
- External weights framework (can adjust code access based on outcomes)

### What's Missing for V1

1. **Sandboxing Strategy** - Which runtime: E2B, Docker, or in-process?
2. **Per-Agent Code Reputation** - Track success rate per agent
3. **Execution Outcome Learning** - Connect to external weights for future access decisions
4. **Error Recovery Patterns** - Transient vs. permanent failure classification
5. **Cost Tracking** - Monitor execution costs per agent
6. **Resource Limits** - CPU, memory, timeout enforcement per execution

### V1 Implementation (Minimal)

**Schema Addition:**
```
code_tool {
  name: string
  description: string
  language: "python" | "javascript" | "bash"
  sandbox_type: "e2b" | "docker" | "process" (not recommended)
  timeout_seconds: integer (default: 60)
  max_memory_mb: integer (default: 512)
  allowed_modules: Set[string] (e.g., ["numpy", "pandas"])
  forbidden_modules: Set[string] (e.g., ["subprocess", "os.system"])
  base_tags: Set[CapabilityTag]
}
```

**Tracking Addition:**
```
code_execution_log {
  timestamp: ISO8601
  agent_id: string
  code_tool_name: string
  language: string
  execution_time_ms: integer
  memory_used_mb: integer
  success: boolean
  error_type: string (timeout, oom, syntax_error, runtime_error)
  cost_actual: decimal (USD estimate)
  human_approval_required: boolean (for dangerous operations)
  human_approved: boolean
}
```

**Integration Points:**
- Phase 2: System shows agent success rate with code execution
- Phase 3: Agents predict code needs, system validates against permissions + prior success
- Pre-execution: Classify operation as safe/dangerous; route dangerous to human approval queue
- Phase 4: Log execution; on repeated failures, escalate to governance pair
- Phase 6: Code execution outcomes feed to reputation system

---

## SECURITY RISKS (All Approaches)

1. **Arbitrary Code Execution** - Agent generates malicious code
   - Mitigation: Code review before execution, AST analysis, static analysis

2. **Resource Exhaustion** - Agent generates infinite loops or memory bombs
   - Mitigation: Timeout enforcement, memory limits via cgroups/microVM

3. **Data Exfiltration** - Agent executes code that steals data
   - Mitigation: Filesystem isolation, network sandboxing, egress control

4. **Supply Chain Attack** - Agent imports malicious packages
   - Mitigation: Whitelist allowed modules, container immutability, SRI checks

5. **Privilege Escalation** - Agent escapes sandbox via kernel exploit
   - Mitigation: VM-level isolation (E2B), gVisor for kernel protection, frequent patching

---

## COMPETITIVE ADVANTAGE

| Capability | LangGraph | CrewAI | AutoGen | LlamaIndex | Anthropic | Substrate V1 |
|-----------|-----------|--------|---------|-----------|-----------|--------|
| Built-in sandboxing | ❌ | ✅ (Docker) | ❌ | ❌ | ✅ (Filesystem) | ✅ (E2B) |
| Per-agent code reputation | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ NEW |
| Error classification | ⚠️ (retry) | ⚠️ (container) | ⚠️ (timeout) | ⚠️ (workflow) | ✅ (structured) | ✅ (Learning) |
| Outcome → future access | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |
| Cost tracking | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |
| Code approval workflow | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ (NEW) |

---

## V1 SCOPE DECISION

For Auxilium V1, code execution should:

**A) Launch with E2B Sandbox**
- Firecracker microVMs for production-grade isolation
- <200ms startup, suitable for interactive agents
- Cost: ~$0.05/hour per vCPU (reasonable for enterprise)
- Implement per-agent success tracking + reputation learning
- Add human approval gate for dangerous operations (file write, network access)

**B) Launch with Docker Only**
- Fast development iteration (2.6x faster than E2B)
- Self-hosted costs negligible
- Risk: Shared kernel vulnerability exposure
- Sufficient for Auxilium V1 (team-controlled agents, not untrusted code)

**C) Defer to Post-Launch**
- No code execution in V1
- Add in V1.5 or V2 when reputation system proven
- Reduces attack surface for early release

**DECISION: B (Docker for V1) with Kubernetes Scaling Path**

**Deployment Topology (User Context):**
- Local dev: Docker on laptop
- Edge (Jetson): k0 (lightweight Kubernetes)
- Cloud: Kubernetes services + cloud-native APIs called from core infrastructure
- Strategic value: Elastic scaling, self-healing, code obfuscation via service boundaries

**Why Docker is the Right Foundation:**
- Same abstraction scales from laptop → k0 → Kubernetes services (no rewrite)
- Code execution as isolated service protects core inference engine from untrusted code
- Kubernetes self-healing provides isolation superior to microVMs for containerized deployment
- Core logic stays internal; code execution runs in container service perimeter
- Container registry strategy enables reproducible, audited code execution environments

**V1 Implementation:**
- Docker-based code execution with `container_image` field in code_tool schema
- Execution spawns Docker container, captures output, cleans up
- Ready for Kubernetes Job abstraction (zero code changes needed when scaling to cloud)
- Reputation tracking infrastructure in place from day one (feeds external weights framework)

---

## V1 IMPLEMENTATION PATH

**Week 1-2: Docker Integration**
- Define code_tool schema in ToolShed
- Implement Docker executor wrapper
- Add basic success/failure tracking to code_execution_log

**Week 3: Reputation Learning**
- Calculate per-agent code success rate
- Connect to external weights (code access reduces on failure)
- Add error classification (transient vs. permanent)

**Week 4: Approval Workflow**
- Classify operations as safe/dangerous
- Route dangerous code to human approval queue
- Implement approval decision logging

**Week 5+: E2B Migration Path**
- Swap Docker executor for E2B client
- No schema changes (executor abstraction)
- Improved security without architectural disruption

---

**STATUS:** Layer 4 Phase 5 Complete
**DECISION:** Docker for V1 + E2B migration path
**COMPETITIVE MOAT:** Per-agent code reputation + outcome learning
**NEXT STEP:** Layer 4 Phase 6 (Cloud SDKs)


