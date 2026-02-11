<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/NAMESPACE_PREVENTION.md
PROCESSED: 2026-01-17T16:55:25.093081
NOTE: Original source file may no longer exist at this location.
-->

# Namespace Prevention Rules

> **TAGS**: technical_architecture/implementation (1.00), operations/testing (0.70), logic_flows/requirements (0.30)

> **TYPE**: detail

# Namespace Prevention Rules

## Issue
The underscore-separated namespace (HaiberDyn_Substrate, HaiberDyn_Polaris) created fragmentation and duplication.

## Correct Namespace
```
HaiberDyn/Substrate/
├── agent_task_system/       (Core task model & orchestration)
├── Admin/                   (Existing)
├── Agent/                   (Existing)
├── Memory/                  (Existing)
└── validate_substrate.py    (Validation suite)

HaiberDyn/Polaris/
├── polaris_server/          (MCP handler & memory server)
└── polaris_demo.py          (Demonstration)
```

## Import Style
```python
# ✅ CORRECT
from HaiberDyn.Substrate.agent_task_system import Task, TaskManager
from HaiberDyn.Polaris.polaris_server import PolarisMemoryServer

# ❌ NEVER USE
from HaiberDyn_Substrate.agent_task_system import ...
from HaiberDyn_Polaris.polaris_server import ...
```

## Prevention Checklist
- [x] Deleted HaiberDyn_Substrate/ directory
- [x] Deleted HaiberDyn_Polaris/ directory
- [x] Updated all imports in code files
- [x] Updated all imports in test files
- [x] Updated all imports in demo files
- [x] Verified Substrate validation still passes
- [x] Verified Polaris demo still passes
- [ ] Add .gitignore rule: `HaiberDyn_*/`
- [ ] Update CONTRIBUTING.md with namespace guidelines
- [ ] Document in README

## Testing
Both validation suites pass with new namespace:
- ✓ Substrate: 10/10 validations
- ✓ Polaris: 15/15 demonstration steps

