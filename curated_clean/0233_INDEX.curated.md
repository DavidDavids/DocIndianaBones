<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/INDEX.md
PROCESSED: 2026-01-17T16:55:24.934860
NOTE: Original source file may no longer exist at this location.
-->

# ToolShed Documentation Index

> **TAGS**: tools/documentation (1.00), technical_architecture/implementation (0.30), operations/governance (0.20)

> **TYPE**: ambiguous

# ToolShed Documentation Index

**Complete reference for the capability-based tool access control system**

---

## 📋 Quick Navigation

### For Getting Started
- **[README.md](./README.md)** - Complete overview, integration checklist, next steps
- **[VISUAL_REFERENCE.md](./VISUAL_REFERENCE.md)** - Flowcharts, examples, quick lookup tables

### For Understanding the Design
- **[PERMISSION_ARCHITECTURE.md](./PERMISSION_ARCHITECTURE.md)** - Design rationale, why this approach
- **[ARCHITECTURE_SUMMARY.md](./ARCHITECTURE_SUMMARY.md)** - Three phases, examples, future evolution

### For Implementation
- **[IMPLEMENTATION_GUIDE.md](./IMPLEMENTATION_GUIDE.md)** - Step-by-step code examples, tool templates
- **[AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md)** - Definitive tool-to-agent mapping table

### Session Documentation
- **[SESSION_TOOLSHED_CAPABILITY_ARCHITECTURE.md](../../../SESSION_TOOLSHED_CAPABILITY_ARCHITECTURE.md)** - Full session summary at repo root

### Code
- **[__init__.py](./__init__.py)** - Core implementation (CapabilityTags, Tool, AgentInstance, ToolRegistry)

---

## 🎯 By Use Case

### "I need to understand the whole system"
1. Start: [README.md](./README.md) - 5 min overview
2. Then: [ARCHITECTURE_SUMMARY.md](./ARCHITECTURE_SUMMARY.md) - Complete vision
3. Reference: [VISUAL_REFERENCE.md](./VISUAL_REFERENCE.md) - As needed

### "I want to implement a new tool"
1. Copy: [IMPLEMENTATION_GUIDE.md](./IMPLEMENTATION_GUIDE.md#tool-registration-template) - Tool template
2. Reference: [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md) - Which agents will use it?
3. Code: Use CapabilityTags from [__init__.py](./__init__.py)

### "I'm troubleshooting a permission issue"
1. Check: [VISUAL_REFERENCE.md](./VISUAL_REFERENCE.md#permission-check-flowchart) - Is permission being denied?
2. Verify: [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md) - Does agent have right capabilities?
3. Test: [IMPLEMENTATION_GUIDE.md](./IMPLEMENTATION_GUIDE.md#permission-check-logic) - Run permission check

### "I need to add approval workflows"
1. Read: [ARCHITECTURE_SUMMARY.md](./ARCHITECTURE_SUMMARY.md#future-evolution) - Phase 2 requirements
2. Reference: [PERMISSION_ARCHITECTURE.md](./PERMISSION_ARCHITECTURE.md#phase-2-next) - What's needed
3. Code: Modify request_elevation() method in [__init__.py](./__init__.py)

### "I'm creating a new agent type"
1. Reference: [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md) - Existing agent types
2. Decide: Which capabilities should this agent have?
3. Update: [__init__.py](./__init__.py) - Add to agent_type_capabilities dictionary

---

## 📚 Document Descriptions

### README.md
**Purpose:** First stop for complete overview  
**Length:** ~400 lines  
**Key Sections:**
- Context: Why ToolShed matters
- The Challenge: Old vs new approach
- The Solution: Capability tags
- Four Files: Documentation overview
- Implementation Flow: 5-step example
- Why This Design Wins: Benefits analysis

**Read this if:** You need to understand the big picture

---

### PERMISSION_ARCHITECTURE.md
**Purpose:** Design rationale and deep dive  
**Length:** ~300 lines  
**Key Sections:**
- Problem Statement: What we're solving
- Core Concept: Capability tags explained
- Data Model: Tool and Agent dataclasses
- Permission Check Logic: How decisions are made
- Tag Namespaces: 20 standard tags
- Implementation Phases: Phase 1, 2, 3
- Comparison with Alternatives: Why we chose this

**Read this if:** You want to understand the design choices

---

### AGENT_TOOL_MAPPING.md
**Purpose:** Authoritative mapping of agents to tools  
**Length:** ~250 lines  
**Key Sections:**
- Overview: Agent hierarchy (8 types)
- Agent Type Definitions: Detailed breakdown
  - Psychologist Agent
  - Consensus Agent
  - Iris (Strategic)
  - Echo (Coordination)
  - Researcher, Coder, Planner (Execution)
  - Task Agent (Generic)
- Tool Breakdown by Access Level
- Memory Tool Status: Completed/Pending
- Tool Implementation Status: Checklist
- Dependency Injection Pattern: How tools are injected

**Read this if:** You need to know what tools each agent can use

---

### IMPLEMENTATION_GUIDE.md
**Purpose:** Step-by-step code examples  
**Length:** ~400 lines  
**Key Sections:**
- Quick Start: 4 examples
  - Register tools with tags
  - Create agent instances
  - Execute tools
  - Request elevations
- Example Implementations: 3 tool categories
  - Research tools (web_search, web_fetch, summarize_text)
  - Code execution tools (execute_command, write_file)
  - Governance tools (analyze_behavior, verify_constraint)
- Permission Matrix at a Glance: Tables
- Phase Implementation: What to build when
- Implementation Checklist: All tools and tests

**Read this if:** You need to write code

---

### ARCHITECTURE_SUMMARY.md
**Purpose:** Complete vision integration and future evolution  
**Length:** ~300 lines  
**Key Sections:**
- Context: Why ToolShed matters
- The Challenge & Solution: Old vs new
- Three Enumerations: What we built
- Agent Type → Capability Mapping: Table
- Implementation: Four files created
- How It Works: Example flow
- Permission Check Algorithm: Core logic
- Permission Examples: 4 real scenarios
- Why This Design Wins: 3 perspectives (current, future, team)
- Next: Integration checklist

**Read this if:** You're making integration decisions

---

### VISUAL_REFERENCE.md
**Purpose:** Quick lookup guide with visuals  
**Length:** ~300 lines  
**Key Sections:**
- Three Enumerations: ASCII boxes with all tags
- Agent Type Mapping: Box diagram
- Permission Check Flowchart: Decision tree
- Example: Researcher executing web_search
- Example: Coder trying to delete system file
- Tool Registration Template: Copy-paste code
- Permission Matrix: Quick reference table

**Read this if:** You need quick answers or visual learning

---

## 🔗 Cross-References

### Capability Tags
Defined in: [VISUAL_REFERENCE.md](./VISUAL_REFERENCE.md#1️⃣-capability-tags-agents-have-these)  
Listed in: [__init__.py](./__init__.py) - CapabilityTags class  
Used in: All tool definitions

### Agent Types
Defined in: [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md#agent-type-definitions)  
Mapped to: [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md#agent-type-definitions) - Required tools  
Initialized in: [__init__.py](./__init__.py) - agent_type_capabilities dictionary

### Tools
List: [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md#tool-implementation-status)  
Examples: [IMPLEMENTATION_GUIDE.md](./IMPLEMENTATION_GUIDE.md#example-implementations)  
Checklist: [IMPLEMENTATION_GUIDE.md](./IMPLEMENTATION_GUIDE.md#implementation-checklist)

### Permission Logic
Algorithm: [VISUAL_REFERENCE.md](./VISUAL_REFERENCE.md#permission-check-flowchart)  
Code: [__init__.py](./__init__.py) - Tool.can_execute() method  
Examples: [VISUAL_REFERENCE.md](./VISUAL_REFERENCE.md#example-researcher-executing-web_search)

---

## 📊 Implementation Status

| Component | Status | File |
|-----------|--------|------|
| CapabilityTags | ✅ Implemented | `__init__.py` |
| Tool dataclass | ✅ Implemented | `__init__.py` |
| AgentInstance | ✅ Implemented | `__init__.py` |
| ToolRegistry | ✅ Implemented | `__init__.py` |
| Phase 1 Permission Logic | ✅ Implemented | `__init__.py` |
| Tool Definitions | ⏳ Pending | `tools_memory.py`, `tools_tasks.py` |
| Executor Integration | ⏳ Pending | `executor.py` |
| Approval Workflows (Phase 2) | 📋 Designed | `PERMISSION_ARCHITECTURE.md` |
| Policy Engine (Phase 3) | 📋 Designed | `ARCHITECTURE_SUMMARY.md` |

---

## 🚀 Getting Started

### For Architects (Understand the system)
1. [README.md](./README.md) (5 min)
2. [ARCHITECTURE_SUMMARY.md](./ARCHITECTURE_SUMMARY.md) (10 min)
3. [PERMISSION_ARCHITECTURE.md](./PERMISSION_ARCHITECTURE.md) (15 min)
⏱️ **Total: 30 minutes**

### For Implementers (Write the code)
1. [IMPLEMENTATION_GUIDE.md](./IMPLEMENTATION_GUIDE.md) (10 min)
2. [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md) (10 min)
3. Start implementing tools using templates
⏱️ **Total: 20 minutes + coding**

### For Troubleshooters (Debug permissions)
1. [VISUAL_REFERENCE.md](./VISUAL_REFERENCE.md#permission-check-flowchart) (2 min)
2. Check agent capabilities in [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md)
3. Verify tool tags in [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md#agent-type-definitions)
⏱️ **Total: 5 minutes**

---

## 💡 Pro Tips

**Tip 1: Start with tags, not tool names**
- Don't think "Which tools can this agent execute?"
- Instead think "What capabilities does this agent have?"
- Tools will follow naturally from that

**Tip 2: Use forbidden_tags for hard boundaries**
- Don't allow "but only if..." logic
- Use forbidden_tags to prevent whole categories
- Example: CODER can never get ADMIN_ACCESS, period

**Tip 3: Keep elevation_tags minimal**
- Some tools need no elevation (fully in base_tags)
- Some need elevation (elevation_tags populated)
- Rarely do tools need both base AND elevation to work
- Design tools so elevation is clear

**Tip 4: Reference the visual flowchart**
- Permission logic can be confusing
- [VISUAL_REFERENCE.md](./VISUAL_REFERENCE.md#permission-check-flowchart) shows decision tree
- Follow the flowchart when debugging

**Tip 5: Check agent_type_capabilities dict**
- When creating new agent type, update [__init__.py](./__init__.py)
- Don't hardcode capabilities in multiple places
- Registry is single source of truth

---

## 📞 Questions? Check Here First

### "What tags does Researcher agent have?"
→ [AGENT_TOOL_MAPPING.md](./AGENT_TOOL_MAPPING.md) - Researcher Agent section

### "Can Coder agent execute web_search?"
→ [VISUAL_REFERENCE.md](./VISUAL_REFERENCE.md) - Permission matrix table

### "How do I add a new tag?"
→ [__init__.py](./__init__.py) - Add to CapabilityTags class

### "What does forbidden_tags do?"
→ [PERMISSION_ARCHITECTURE.md](./PERMISSION_ARCHITECTURE.md#data-model) - Tool definition section

### "How do I implement approval for elevation?"
→ [ARCHITECTURE_SUMMARY.md](./ARCHITECTURE_SUMMARY.md#future-evolution) - Phase 2 section

---

## 📖 Reference Architecture

```
HaiberDyn Agent Hierarchy
│
├─ Governance Layer
│  ├─ Psychologist Agent    → {INTERNAL, GOVERNANCE, MEMORY}
│  └─ Consensus Agent       → {INTERNAL, GOVERNANCE, MEMORY}
│
├─ Strategic Layer
│  └─ Iris                  → {INTERNAL, MEMORY}
│
├─ Coordination Layer
│  └─ Echo                  → {INTERNAL, EXECUTION, MEMORY}
│
└─ Execution Layer
   ├─ Researcher            → {PUBLIC, MEMORY, NETWORK}
   ├─ Coder                 → {PUBLIC, EXECUTION, FILESYSTEM}
   ├─ Planner               → {PUBLIC, MEMORY}
   └─ Task                  → {PUBLIC}

All request tools via ToolRegistry
All execute tools via Tool.can_execute(agent) check
All tools registered with base/elevation/forbidden tags
```

---

**Last Updated:** December 21, 2025  
**Status:** Complete and ready for implementation  
**Next Steps:** See [README.md](./README.md#next-integration-checklist)

