<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/echo/operations/README.md
PROCESSED: 2026-01-17T16:55:28.688131
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), security/security (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# Local Instructions - File Organization Guide

## Active Files (READ THESE)

### 1. SYSTEM_INSTRUCTIONS.md ⭐ START HERE
**Purpose**: Entry point for every conversation
**Contains**: Golden rules, current focus, key commands, decision log
**Action**: Read first in every new conversation

### 2. ECHO_MEMORY_STATUS.md 
**Purpose**: Current architecture and active issues
**Contains**: Services, auth, relational context, storage model, current issues, next steps
**Action**: Reference for Echo Memory work

### 3. COPILOT_LOCAL_OPERATIONS.md
**Purpose**: Operational procedures for development
**Contains**: Repository layout, deployment separation, local procedures
**Action**: Reference for operational questions

### 4. agent_refresh.md
**Purpose**: Long-term vision and roles
**Contains**: Ultimate vision, core roles (David, models, Echo)
**Action**: Reference when decisions need strategic context

---

## Additional Documentation (User-Facing)

### Deployment and Usage Guides
- [Docker Deployment Strategy](../docs/DOCKER_DEPLOYMENT_STRATEGY.md)
- [Docker Guide](../docs/DOCKER_GUIDE.md)
- [Echo Quick Start](../docs/ECHO_QUICK_START.md)

---

## Archive Folder Files (LEGACY - Not Current)

These files exist but are NOT actively maintained. They document past phases or future planning:

### Past Implementation Status
- `ARCHIVE/AGENT_AUTHENTICATION_COMPLETE.md` - Authentication implemented (Dec 2025)
- `ARCHIVE/FEATURE_STATUS_INTERNAL.md` - Status snapshot (Dec 14)
- `ARCHIVE/USER_MANAGEMENT.md` - User management implemented

### Publication & Release Planning
- `ARCHIVE/PUBLICATION_READINESS_AUDIT.md` - Pre-publication audit (future reference)
- `ARCHIVE/V1_EXECUTION_PLAN.md` - v1.0 pre-publication plan
- `ARCHIVE/GITHUB_BACKUP_PLAN.md` - GitHub organization planning

### Infrastructure & Deployment
- `ARCHIVE/production_switchover_plan.local.md` - Letta → Echo switchover
- `ARCHIVE/OPERATIONS_DASHBOARD_SPEC.md` - Operations UI redesign spec
- `ARCHIVE/OPERATIONS_DASHBOARD_SPEC.md` - Dashboard spec for future

### Ephemeral Documentation
- `ARCHIVE/agent_catchup.md` - Daily catchup (Dec 15) - **DELETE AFTER REVIEW**
- `ARCHIVE/webui_echo_pipeline.local.md` - Consolidated into ECHO_MEMORY_STATUS.md
- `ARCHIVE/QUICKSTART_AUTH.md` - Authentication flow (outdated, auth simplified)
- `ARCHIVE/QUICKSTART_NATURAL_LANGUAGE.md` - Old quickstart guide
- `ARCHIVE/CONNECTOR_FEATURES.md` - Filter features (consolidated into ECHO_MEMORY_STATUS.md)
- `ARCHIVE/UI_IMPROVEMENTS.md` - Old improvements list (Dec 15)

---

## Why This Organization?

1. **Active files are easy to find** - Only 4 files to review on conversation start
2. **Legacy docs are preserved** - Available for reference, not cluttering workflow
3. **Clear deprecation path** - Archive folder shows what's obsolete
4. **Easier maintenance** - Small active set means real-time updates actually happen

---

## When to Update Active Files

### SYSTEM_INSTRUCTIONS.md
- After each major decision
- When workflow changes
- Monthly review of decision log

### ECHO_MEMORY_STATUS.md
- After each bug fix or feature completion
- When issues change status
- When architecture decisions are made

### COPILOT_LOCAL_OPERATIONS.md
- When operational procedures change
- When repository structure changes
- When deployment process updates

### agent_refresh.md
- When strategic direction changes
- Rarely (long-term document)

---

## Action Items

- [ ] Move legacy files to `ARCHIVE/` subdirectory
- [ ] Delete `agent_catchup.md` (ephemeral, updated daily - no permanent value)
- [ ] Update this file quarterly to reflect organizational changes


