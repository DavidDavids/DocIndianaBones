<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/VISUAL_REFERENCE.md
PROCESSED: 2026-01-17T04:30:17.458011
NOTE: Original source file may no longer exist at this location.
-->

# ToolShed Permission Model: Visual Reference

> **TAGS**: security/architecture (1.00), technical_architecture/integration (0.80), operations/implementation (0.20)

> **TYPE**: ambiguous

# ToolShed Permission Model: Visual Reference

**Quick lookup guide for the capability-based permission system**

---

## The Three Enumerations (Your Request)

### 1️⃣ Capability Tags (agents have these)

```
┌─ Safety/Scope ─────────────────────────┐
│  SAFE          ✓ No system damage      │
│  UNSAFE        ✗ Could harm system     │
│  SANDBOXED     ✓ Restricted execution  │
│  DESTRUCTIVE   ✗ Irreversible ops      │
│  NETWORK_ISO   ✓ No external network   │
└────────────────────────────────────────┘

┌─ Access Level ─────────────────────────┐
│  PUBLIC        ✓ Public data only      │
│  INTERNAL      ✓ System memory access  │
│  RESTRICTED    ✗ Sensitive ops         │
└────────────────────────────────────────┘

┌─ Domain ───────────────────────────────┐
│  MEMORY        Memory operations       │
│  EXECUTION     Code/command exec       │
│  FILESYSTEM    File operations         │
│  NETWORK       Network operations      │
│  GOVERNANCE    System monitoring       │
└────────────────────────────────────────┘

┌─ Specific Capabilities ────────────────┐
│  WEB_ACCESS    External HTTP requests  │
│  CODE_EXEC     Run code/bash           │
│  FILE_WRITE    Write files             │
│  GIT_OPS       Version control         │
│  ADMIN_ACCESS  System administration   │
└────────────────────────────────────────┘

┌─ Elevation/Audit ──────────────────────┐
│  ELEVATED      Needs approval          │
│  RATE_LIMITED  Throttled access        │
│  LOGGED        Audit required          │
└────────────────────────────────────────┘
```

### 2️⃣ Requestable Tool Tags (elevation_tags)

Tools specify which tags agents can request:

```
Tool: web_search
  base_tags: {SAFE, PUBLIC, SANDBOXED}
  elevation_tags: {WEB_ACCESS, RATE_LIMITED}  ← Researcher can request these
  forbidden_tags: None

Tool: execute_command
  base_tags: {SAFE, SANDBOXED}
  elevation_tags: {CODE_EXECUTION}            ← Coder can request
  forbidden_tags: {ADMIN_ACCESS}              ← But NEVER this

Tool: analyze_behavior
  base_tags: {INTERNAL, GOVERNANCE, MEMORY}
  elevation_tags: None                        ← Psychologist has all base
  forbidden_tags: None
```

### 3️⃣ Never-Allowed Tags (forbidden_tags)

Tools specify absolute blocklists:

```
Tool: execute_command
  forbidden_tags: {ADMIN_ACCESS, DESTRUCTIVE}
  ↓
  Even Psychologist cannot execute if blocked_capabilities includes ADMIN_ACCESS

Tool: delete_memory_entry
  forbidden_tags: {DESTRUCTIVE}
  ↓
  No agent can execute (not even governance, unless explicitly allowed later)

Tool: store_memory
  forbidden_tags: None
  ↓
  All agents who have MEMORY capability can execute
```

---

## Agent Type → Capability Mapping at a Glance

```
┌─ GOVERNANCE LAYER (Full system access) ────────────────────────┐
│                                                                   │
│  Psychologist:  {INTERNAL, GOVERNANCE, SAFE, MEMORY, LOGGED}   │
│  Consensus:     {INTERNAL, GOVERNANCE, SAFE, MEMORY, LOGGED}   │
│                                                                   │
│  Can execute: All governance tools, all memory tools            │
│  Cannot execute: Nothing (unless explicitly forbidden)          │
└─────────────────────────────────────────────────────────────────┘

┌─ STRATEGIC LAYER (Internal, audited) ──────────────────────────┐
│                                                                   │
│  Iris:          {INTERNAL, SAFE, MEMORY, LOGGED}               │
│                                                                   │
│  Can execute: All internal tools, memory tools                 │
│  Cannot execute: External tools (no PUBLIC)                    │
└─────────────────────────────────────────────────────────────────┘

┌─ COORDINATION LAYER (Orchestration) ───────────────────────────┐
│                                                                   │
│  Echo:          {INTERNAL, SAFE, MEMORY, EXECUTION, LOGGED}    │
│                                                                   │
│  Can execute: Coordinate tasks, execute code, memory ops       │
│  Cannot execute: Web access (no PUBLIC), governance only       │
└─────────────────────────────────────────────────────────────────┘

┌─ EXECUTION LAYER (External, scoped) ───────────────────────────┐
│                                                                   │
│  Researcher:    {PUBLIC, SAFE, SANDBOXED, MEMORY, NETWORK}     │
│    ↓ Can request: WEB_ACCESS, RATE_LIMITED                    │
│    ↓ Cannot have: EXECUTION, ADMIN_ACCESS                      │
│                                                                   │
│  Coder:         {PUBLIC, SAFE, SANDBOXED, EXECUTION, FS}       │
│    ↓ Can request: CODE_EXECUTION, FILE_WRITE                   │
│    ↓ Cannot have: ADMIN_ACCESS, DESTRUCTIVE                    │
│                                                                   │
│  Planner:       {PUBLIC, SAFE, SANDBOXED, MEMORY}              │
│    ↓ Can request: ELEVATED (for approval)                      │
│    ↓ Cannot have: EXECUTION, NETWORK                           │
│                                                                   │
│  Task:          {PUBLIC, SAFE, SANDBOXED}                      │
│    ↓ Can request: WEB_ACCESS, CODE_EXECUTION                   │
│    ↓ Cannot have: INTERNAL, ADMIN_ACCESS                       │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

---

## Permission Check Flowchart

```
┌─────────────────────────────────────┐
│ Agent tries to execute Tool         │
└──────────────┬──────────────────────┘
               │
               ▼
        ┌──────────────────┐
        │ Get agent_caps = │
        │ base ∪ requested │
        └────────┬─────────┘
                 │
                 ▼
        ┌──────────────────────────┐
        │ tool.base_tags ⊆ caps?   │
        └────────┬─────────┬───────┘
                 │         │
              YES│         │NO
                 │         └─→ ❌ DENY
                 │
                 ▼
        ┌──────────────────────────────┐
        │ If elevation_tags exists:    │
        │ elevation_tags ⊆ caps?       │
        └────────┬─────────┬──────────┘
                 │         │
              YES│         │NO
                 │         └─→ ⏳ CAN REQUEST ELEVATION
                 │
                 ▼
        ┌──────────────────────────────┐
        │ If forbidden_tags exists:    │
        │ forbidden ∩ caps = ∅?        │
        └────────┬─────────┬──────────┘
                 │         │
              YES│         │NO
                 │         └─→ ❌ DENY (hard block)
                 │
                 ▼
        ┌──────────────────────────────┐
        │ If agent.blocked exists:     │
        │ base_tags ∩ blocked = ∅?     │
        └────────┬─────────┬──────────┘
                 │         │
              YES│         │NO
                 │         └─→ ❌ DENY (agent blocked)
                 │
                 ▼
        ┌──────────────────────────────┐
        │ ✅ ALLOW - Execute Tool     │
        └──────────────────────────────┘
```

---

## Example: Researcher Executing web_search

```
Agent: Researcher
  base_capabilities: {PUBLIC, SAFE, SANDBOXED, MEMORY, NETWORK, LOGGED}
  requested_capabilities: None (initially)
  blocked_capabilities: None

Tool: web_search
  base_tags: {SAFE, PUBLIC, SANDBOXED}
  elevation_tags: {WEB_ACCESS, RATE_LIMITED}
  forbidden_tags: None

Check:
  1. base ⊆ caps? {SAFE, PUBLIC, SANDBOXED} ⊆ {PUBLIC, SAFE, SANDBOXED, MEMORY, NETWORK, LOGGED} ✓
  2. elevation ⊆ caps? {WEB_ACCESS, RATE_LIMITED} ⊆ ... ✗
     → CAN REQUEST ELEVATION for {WEB_ACCESS, RATE_LIMITED}
  3. forbidden ∩ caps = ∅? None ∩ ... = ∅ ✓
  4. blocked ∩ base = ∅? None ∩ {SAFE, PUBLIC, SANDBOXED} = ∅ ✓

Result: ✅ CAN EXECUTE (but should request elevation first)

After requesting elevation:
  requested_capabilities: {WEB_ACCESS, RATE_LIMITED}
  
Re-check:
  2. elevation ⊆ caps? {WEB_ACCESS, RATE_LIMITED} ⊆ {PUBLIC, SAFE, SANDBOXED, MEMORY, NETWORK, LOGGED, WEB_ACCESS, RATE_LIMITED} ✓

Result: ✅ CAN EXECUTE (full permission)
```

---

## Example: Coder Trying to Delete System File

```
Agent: Coder
  base_capabilities: {PUBLIC, SAFE, SANDBOXED, EXECUTION, FILESYSTEM, LOGGED}
  requested_capabilities: {CODE_EXECUTION}
  blocked_capabilities: {ADMIN_ACCESS}

Tool: delete_system_file (hypothetical)
  base_tags: {INTERNAL, DESTRUCTIVE}
  elevation_tags: None
  forbidden_tags: {ADMIN_ACCESS}

Check:
  1. base ⊆ caps? {INTERNAL, DESTRUCTIVE} ⊆ {PUBLIC, SAFE, SANDBOXED, EXECUTION, FILESYSTEM, LOGGED, CODE_EXECUTION} ✗
     → MISSING INTERNAL and DESTRUCTIVE

Result: ❌ CANNOT EXECUTE (base tags missing)

Even if DESTRUCTIVE were granted, forbidden tags would block:
  3. forbidden ∩ caps = ∅? {ADMIN_ACCESS} ∩ ... ✗ (blocked_capabilities includes ADMIN_ACCESS)
  
Result: ❌ CANNOT EXECUTE (hard block)
```

---

## Tool Registration Template

```python
# Copy this template for new tools

tool_name = Tool(
    name="TOOL_NAME",
    implementation=async_impl_function,
    description="What this tool does",
    parameters={"param1": "type", "param2": "type"},
    
    # Capability tags
    base_tags={
        # What agent must have to execute
        CapabilityTags.SAFE,
        CapabilityTags.PUBLIC,
        CapabilityTags.SANDBOXED,
    },
    
    elevation_tags={
        # What agent can request elevation for
        CapabilityTags.WEB_ACCESS,
        CapabilityTags.RATE_LIMITED,
    } if tool_needs_elevation else None,
    
    forbidden_tags={
        # What agent can NEVER have
        CapabilityTags.ADMIN_ACCESS,
        CapabilityTags.DESTRUCTIVE,
    } if tool_has_hard_limits else None
)

get_registry().register(tool_name)
```

---

## Permission Matrix Quick Reference

| Agent | Base Caps | Can Request | Cannot Have | Use Case |
|-------|-----------|-------------|-------------|----------|
| **Psychologist** | INTERNAL, GOVERNANCE, MEMORY | - | - | Monitor all agents |
| **Consensus** | INTERNAL, GOVERNANCE, MEMORY | - | - | Enforce constraints |
| **Iris** | INTERNAL, MEMORY | - | - | Strategic reasoning |
| **Echo** | INTERNAL, EXECUTION, MEMORY | - | - | Orchestrate tasks |
| **Researcher** | PUBLIC, MEMORY, NETWORK | WEB_ACCESS | INTERNAL, EXECUTION | Research topics |
| **Coder** | PUBLIC, EXECUTION, FILESYSTEM | CODE_EXECUTION | ADMIN_ACCESS | Write/test code |
| **Planner** | PUBLIC, MEMORY | ELEVATED | EXECUTION, NETWORK | Decompose tasks |
| **Task** | PUBLIC, SAFE | WEB_ACCESS, CODE_EXEC | INTERNAL, ADMIN | Generic work |

---

**Use this document as a reference when:**
- Adding new tools (what tags to use?)
- Creating new agents (what capabilities to assign?)
- Troubleshooting permissions (why can't agent X execute tool Y?)
- Approving elevations (which tags is agent requesting?)

