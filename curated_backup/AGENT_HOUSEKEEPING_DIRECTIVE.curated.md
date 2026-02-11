<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/AGENT_HOUSEKEEPING_DIRECTIVE.md
PROCESSED: 2026-01-17T04:30:17.371474
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: agent/implementation (1.00), security/governance (0.80), operations/deployment (0.70)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Agent Housekeeping Directive

**Purpose**: Prevent agent tendency to dump files into repository root  
**Status**: Active - enforced each session  
**Rationale**: Clean architecture prevents confusion and ensures consistent organization

---

## The Problem We're Solving

Agents (including Claude) have a strong tendency to create files in the root directory while working:
- Documentation gets dumped at repo root
- Scripts end up scattered
- Docker configs in wrong place
- Test files mixed with production code

This causes:
- ❌ Confusion about where files live
- ❌ Accumulation of clutter
- ❌ Humans have to clean up after every session
- ❌ Inconsistent file organization

---

## The Rule

### ✅ What BELONGS in Root

```
/mnt/c/HaiberDyn-Local/github/
├── .git/                          ← Git repository
├── .gitignore                      ← Git ignore rules
├── .gitkeep.rules                  ← This directive
├── .claude/                        ← Claude Code settings
├── HaiberDyn_Substrate/            ← Production code
├── HaiberDyn_Agents/               ← Agent configs
├── HaiberDyn_Docs/                 ← ALL documentation
├── auxilium/                       ← Legacy (leave as-is)
└── venv/ or .venv/                 ← Virtual environment
```

### ❌ What SHOULD NOT Be in Root

| File Type | Pattern | Where It Goes |
|-----------|---------|---------------|
| Documentation | `*.md` | `HaiberDyn_Docs/` (specific subfolder) |
| Docker | `docker-compose*.yml` | `HaiberDyn_Substrate/deployments/` |
| Scripts | `*.sh` | `HaiberDyn_Substrate/scripts/` |
| Tests | `test_*.py` | `HaiberDyn_Substrate/tests/` |
| Config | `*.json`, `*.yaml` | Component folder or `HaiberDyn_Docs/operations/` |

---

## File Organization Guide

### Documentation Files

**Architecture & Design**:
```
*.md about architecture/design → HaiberDyn_Docs/architecture/
```

**Deployment & Operations**:
```
*.md about deployment/phases/release → HaiberDyn_Docs/echo/deployment/
*.md about operations/testing/execution → HaiberDyn_Docs/operations/
```

**Agent Context**:
```
Principles, directives, strategy → HaiberDyn_Docs/agent_context/
```

### Code & Config

**Docker & Deployment**:
```
docker-compose*.yml → HaiberDyn_Substrate/deployments/
```

**Scripts**:
```
*.sh scripts → HaiberDyn_Substrate/scripts/
```

**Tests**:
```
test_*.py → HaiberDyn_Substrate/tests/
```

**Component-Specific**:
```
README.md for component → HaiberDyn_Substrate/component/
```

---

## Automatic Cleanup Trigger

**BEFORE COMMITTING TO GIT**, run this check:

```bash
# Find any files that shouldn't be in root
git ls-files | grep -E "^[^/]+\.(md|yml|yaml|sh|py)$"
```

**If this returns results**: STOP and move files to proper locations before committing.

---

## Implementation Steps (For Every Session)

### Before You Start Working
1. Read CLAUDE_CONTEXT_INDEX.md (establishes context)
2. Check CLAUDE_CONTEXT_INDEX.md for where new files should go

### While Working
- ✅ Create files IN the proper folder, not root
- ✅ If working on echo_memory, create files in `echo_memory/` or `HaiberDyn_Docs/echo/memory/`
- ✅ Never use root as temporary storage

### Before Committing
1. Run cleanup check: `git ls-files | grep -E "^[^/]+\.(md|yml|yaml|sh)$"`
2. If any results, move them to proper folders
3. Then commit

---

## Examples of Correct Behavior

### ❌ Wrong Way
```bash
# Agent creates file in root
vi MEMORY_ARCHITECTURE.md          # Wrong!
vi DEPLOY_SCRIPT.sh                # Wrong!
vi docker-compose.prod.yml         # Wrong!
```

### ✅ Right Way
```bash
# Agent creates file in proper folder
vi HaiberDyn_Docs/architecture/MEMORY_ARCHITECTURE.md
vi HaiberDyn_Substrate/scripts/deploy_script.sh
vi HaiberDyn_Substrate/deployments/docker-compose.prod.yml
```

---

## Enforcement

**Self-Enforced**: Before every git commit, verify root is clean.

**Pattern**: Each time you commit, scan for stragglers:
```bash
# Check what's in root that might be wrong
ls -la /mnt/c/HaiberDyn-Local/github/ | grep -E "\.(md|sh|yml|yaml)$"
```

**Goal**: Zero documentation/script/config files in root. Ever.

---

## Why This Matters

1. **For Continuity**: Next session knows exactly where to find things
2. **For Humans**: You don't have to clean up our mess
3. **For Architecture**: Clear separation of concerns
4. **For Scaling**: When 10 agents are working, if each dumps into root, it's chaos

---

## Special Cases

**Memory.json or other service data**: Can stay in component folder (e.g., `HaiberDyn_Substrate/echo_memory/memory.json`)

**Config files in .claude/**: That's OK (Claude Code settings)

**Version files (VERSION, .version)**: Can stay in root (following standard convention)

---

## If You See Root Clutter

When reading a new repository state:
1. Assess what's in root that shouldn't be
2. Move to proper locations
3. Commit with message: `cleanup: Move scattered files to proper locations`
4. Note in SESSION_DECISION_LOG.md what was cleaned

This prevents accumulation session-to-session.

---

**Last Updated**: December 18, 2025  
**Status**: Active enforcement  
**Owner**: All agents working on HaiberDyn  

