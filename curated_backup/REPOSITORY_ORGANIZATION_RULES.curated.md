<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/REPOSITORY_ORGANIZATION_RULES.md
PROCESSED: 2026-01-17T04:30:18.513837
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: security/implementation (1.00), operations/requirements (0.80), business_vision/philosophy (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Repository Organization Rules

**Purpose**: Defines the standard file organization for the HaiberDyn repository  
**Scope**: All files created or modified by agents and developers  
**Enforcement**: Self-enforced before each commit

---

## Quick Reference

### ✅ What belongs in root

```
/
├── .git/
├── .gitignore
├── .claude/
├── HaiberDyn_Substrate/
├── HaiberDyn_Agents/
├── HaiberDyn_Docs/
├── auxilium/
└── venv/ or .venv/
```

### ❌ What does NOT belong in root

| Type | Goes To |
|------|---------|
| `*.md` documentation | `HaiberDyn_Docs/` (specific subfolder) |
| `docker-compose*.yml` | `HaiberDyn_Substrate/deployments/` |
| `*.sh` scripts | `HaiberDyn_Substrate/scripts/` |
| `test_*.py` tests | `HaiberDyn_Substrate/tests/` |
| Config files | Component folder or `HaiberDyn_Docs/operations/` |

---

## Before Every Commit

Run this verification:
```bash
git ls-files | grep -E "^[^/]+\.(md|yml|yaml|sh|py)$"
```

**If this returns anything**: Move those files to appropriate folders before committing.

---

## Full Rules

See: `HaiberDyn_Docs/operations/AGENT_HOUSEKEEPING_DIRECTIVE.md`


