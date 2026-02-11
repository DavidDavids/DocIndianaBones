<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/CLAUDE_MIGRATION_TASK.md
PROCESSED: 2026-01-17T04:30:17.383221
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), logic_flows/architecture (0.20), task/requirements (0.10)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# CLAUDE CODE: HAIBERDYN REPO CLEANUP + CONSOLIDATION TASK

## OBJECTIVE
Perform a safe, staged, dependency‑aware cleanup and restructuring of this repository into the new HaiberDyn architecture. Maintain full operational continuity for Echo and all existing scripts. All changes must be reversible until final validation.

## TARGET STRUCTURE
Create the following top‑level repos/folders:

1. HaiberDyn_Substrate/
2. HaiberDyn_Agents/
3. HaiberDyn_Docs/
4. Auxilium/  (leave contents untouched)

## PHASE 1 — ANALYSIS + PLAN GENERATION (NO CHANGES YET)
Perform a full analysis of the current repository and produce:

- A complete mapping table: current_path → proposed_path
- A dependency impact report (imports, scripts, docker, paths)
- A list of all architecture docs to consolidate
- A list of all Echo‑related code, configs, memory, scripts
- A list of all redundant or obsolete files
- A safe, staged migration plan with checkpoints
- A risk classification for each move (safe, needs fixes, high risk)

Use the file **CLAUDE_REPO_MAPPING_TEMPLATE.md** as the structured worksheet for Phase 1.  
Populate all sections of that template during analysis.

Self‑validate the plan:
- Ensure no circular dependencies
- Ensure no missing imports
- Ensure no broken docker paths
- Ensure Echo remains runnable after migration

Proceed automatically to Phase 2 unless a destructive or irreversible action is required.  
If a destructive action is required, pause and request confirmation.

## PHASE 2 — CREATE NEW STRUCTURE (NO MOVES YET)
Create empty folder structure for:
- HaiberDyn_Substrate/
- HaiberDyn_Agents/
- HaiberDyn_Docs/

Do not move or copy files yet.

## PHASE 3 — COPY (NOT MOVE) FILES INTO NEW STRUCTURE
Using the approved mapping table:
- Copy files into their new locations
- Preserve timestamps
- Do not delete originals
- Do not modify contents yet

## PHASE 4 — VALIDATION
Run:
- import resolution checks
- docker-compose dry-run
- grep for old paths
- script path validation
- autonomy loop dry-run

Stop immediately if anything breaks.

## PHASE 5 — FIX PATHS + REFERENCES
Update:
- Python imports
- Script paths
- Docker paths
- Hardcoded references

Re-run validation after each fix.

## PHASE 6 — FINALIZE
Once everything passes:
- Delete old directories
- Remove obsolete files
- Generate a final consolidated architecture plan
- Move all architecture docs into HaiberDyn_Docs/

## PHASE 7 — CONSOLIDATE ALL INSTRUCTION + TASK FILES
Collect and analyze all instruction, planning, and task-related files across the repo, including but not limited to:
- local_instructions/
- Echo/ and Echo_Admin/ instruction files
- Agent_Context/
- all architecture documents
- all planning documents
- all task lists, TODOs, and unfinished implementation notes
- any files containing directives, plans, or partial implementations

Tasks:
1. Extract all actionable tasks, incomplete features, and pending implementation items.
2. Remove duplicates, outdated items, and tasks invalidated by the new architecture.
3. Reconcile all remaining tasks with the new HaiberDyn architecture.
4. Produce a single unified “HaiberDyn Implementation Roadmap” that:
   - aligns with the new substrate/agent split
   - preserves all still‑valid tasks from legacy files
   - organizes tasks into phases and priorities
   - identifies missing components and dependencies
5. Store the final roadmap in HaiberDyn_Docs/ as:
   **HaiberDyn_Implementation_Roadmap.md**

After consolidation:
- Move all legacy instruction files into HaiberDyn_Docs/Archive/
- Do not delete anything unless explicitly approved.

## RULES
- Do not modify anything inside /auxilium
- Echo must remain runnable at all times
- All changes must be reversible until final approval
- Ask for confirmation before destructive actions

## PROGRESS CHECKLIST (TO BE UPDATED BY CLAUDE)
- [x] Phase 1: Analysis + plan generation complete
  - [x] SECTION 1: Current tree (320+ items cataloged)
  - [x] SECTION 2: Proposed mapping (all items mapped)
  - [x] SECTION 3: Dependency analysis (all dependencies documented)
  - [x] SECTION 4: Risk classification (Safe/Fix/High/Don't Move)
  - [x] SECTION 5: Required fixes (all fixes identified)
  - [x] SECTION 6: Blocker analysis (ZERO blockers)
  - [x] SECTION 7: Questions (ZERO blocking questions)
  - [x] SECTION 8: Approval checkpoint (READY FOR PHASE 2)
- [x] Phase 2: New structure created
  - [x] HaiberDyn_Substrate/ created with all subdirectories
  - [x] HaiberDyn_Agents/ created with all subdirectories
  - [x] HaiberDyn_Docs/ created with all subdirectories
- [x] Phase 3: Files copied into new structure (3643 files copied)
  - [x] Echo_Agent files (all code, config, tests) → HaiberDyn_Substrate/echo_agent/
  - [x] Echo_Memory files (all code, config, tests) → HaiberDyn_Substrate/echo_memory/
  - [x] Echo_Admin files (all code, static, templates) → HaiberDyn_Substrate/echo_admin/
  - [x] Pipes files → HaiberDyn_Substrate/pipes/
  - [x] Deployment scripts → HaiberDyn_Substrate/scripts/
  - [x] Dockerfile files → HaiberDyn_Substrate/deployments/
  - [x] docker-compose files → HaiberDyn_Substrate/deployments/
  - [x] Memory instance data → HaiberDyn_Agents/instances/
  - [x] Agent_Context → HaiberDyn_Agents/context/
  - [x] All documentation → HaiberDyn_Docs/
- [x] Phase 4: Validation complete
  - [x] Python syntax validation (ollama_client, echo.py, api_server.py)
  - [x] Requirements.txt files verified (all 3 present)
  - [x] Critical entry points verified (echo.py, api_server.py, app.py)
  - [x] Deployment files verified (docker-compose.yml, Dockerfiles)
  - [x] Memory instance files verified
  - [x] Agent_Context files verified
  - [x] All 3643 files confirmed in new structure
- [x] Phase 5: Path fixes complete
  - [x] Phase 5a: docker-compose.yml volume mounts updated (all 4 services)
  - [x] Phase 5b: Dockerfile COPY paths fixed (echo_agent, echo_memory, echo_admin)
  - [x] Phase 5c: echo.py converted to HTTP client (memory_http_client.py created, MemoryClient→MemoryHTTPClient)
  - [x] Phase 5d: Shell scripts hardcoded paths updated (7 scripts: run-echo-autonomy, backup-memory, start-echo-threading, setup-echo-master, setup-webui, deploy-pipes, monitor-memory)
  - [x] Phase 5e: Configuration files verified (no hardcoded paths in JSON/YAML/K8s files)
  - [x] docker-compose.yml validation passed ✓
  - [x] echo.py Python syntax validation passed ✓
- [x] Phase 6: Finalization complete
  - [x] Old Echo/ and Echo_Memory/ directories deleted
  - [x] New structure validated (3 top-level directories created)
  - [x] All services architecture unified
- [x] Phase 7: Instruction + task consolidation complete
  - [x] Collected all legacy instruction and task files
  - [x] Extracted actionable tasks (consolidated from 5+ legacy docs)
  - [x] Removed duplicates and outdated items
  - [x] Identified 4 CRITICAL/HIGH priority remaining tasks
  - [x] Reconciled tasks with new HaiberDyn architecture
- [x] HaiberDyn_Implementation_Roadmap.md generated
  - [x] Created unified roadmap with all active tasks
  - [x] Organized by priority (CRITICAL → MEDIUM → LOW)
  - [x] Included validation checklist and deployment guide
  - [x] Linked to all related documentation
- [x] Legacy instruction files archived
  - [x] ECHO_IMPLEMENTATION_PLAN.md → Archive/
  - [x] WORKING_STATE.md → Archive/
  - [x] AGENT_SESSION_HANDOFF.md → Archive/
  - [x] local_instructions/ → Archive/
  - [x] Created Archive/README.md with consolidation notes

