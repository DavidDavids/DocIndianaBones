<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/echo/operations/COPILOT_LOCAL_OPERATIONS.md
PROCESSED: 2026-01-17T04:30:18.493132
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), security/governance (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Copilot Local Operations Guide (Do Not Commit)

## IMPORTANT: Start Here on Every Conversation
- Read `CONTEXT_MAINTENANCE_INSTRUCTIONS.md` - How to maintain context
- Read `ECHO_MEMORY_STATUS.md` - Current architecture and known issues
- Other files in `local_instructions/` are authoritative - chat summaries may be stale

## Purpose
These instructions define how Copilot should manage:
- Echo_Memory (code repo)
- Echo_Agent (private code repo)
- Project-Nexus (production deployment repo)

This file must never be committed to GitHub.


<!-- BLOCK_SEPARATOR -->

# 1. Repository Layout Rules

## Move Project-Nexus into HaiberDyn-Local/github
- Move the production deployment repo from OneDrive into:
  ~/HaiberDyn-Local/github/Project-Nexus
- Remove ideation docs from Project-Nexus.
- Keep only:
  - docker-compose.yml
  - env files
  - deployment scripts
  - WebUI config
  - service definitions

## Echo_Memory and Echo_Agent
- These remain pure code repos.
- Each must have:
  - docker-compose.dev.yml (dev only)
  - tests
  - local instructions
  - no production compose


<!-- BLOCK_SEPARATOR -->

# 2. Docker Deployment Separation

## Development / Testing
- Use docker-compose.dev.yml inside each code repo.
- Dev containers must:
  - use bind mounts
  - use ephemeral volumes
  - expose non-production ports
  - be torn down after testing

## Production
- Only Project-Nexus/docker-compose.yml is used.
- No dev compose files allowed in Project-Nexus.


<!-- BLOCK_SEPARATOR -->

# 3. Letta → Echo Migration Plan

## Copilot must:
1. Read Project-Nexus/docker-compose.yml
2. Identify the Letta service block
3. Generate replacement blocks for:
   - Echo_Memory
   - Echo_Agent
4. Update WebUI integration to call Echo instead of Letta
5. Write the migration plan to:
   local_instructions/production_switchover_plan.local.md
6. Do NOT modify production compose until validated


<!-- BLOCK_SEPARATOR -->

# 4. Echo_Memory Mount Requirements

Echo_Memory must expose:
- /app/state
- /app/config
- /app/logs

Consumers (like Project-Nexus) decide:
- where memory persists
- how it is mounted
- how it is backed up


<!-- BLOCK_SEPARATOR -->

# 5. Git Ignore Rules

Add to .gitignore:
COPILOT_LOCAL_OPERATIONS.md
local_instructions/
*.local.md
*.private.md
*.internal.md
docker-compose.dev.yml
notes/
scratch/
tmp/


<!-- BLOCK_SEPARATOR -->

# 6. Next Steps for Copilot

After reading this file, Copilot must:
- Move Project-Nexus into HaiberDyn-Local/github
- Create dev compose files for Echo_Memory and Echo_Agent
- Clean Project-Nexus
- Generate the Letta → Echo migration plan
- Prepare WebUI → Echo pipeline documentation
- Ensure all local-only files remain uncommitted


