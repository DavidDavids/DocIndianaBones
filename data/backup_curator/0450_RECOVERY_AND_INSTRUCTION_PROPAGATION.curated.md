<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/RECOVERY_AND_INSTRUCTION_PROPAGATION.md
PROCESSED: 2026-01-17T16:55:27.087661
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: operations/implementation (1.00), memory/requirements (0.80), security/monitoring (0.20)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Recovery and Instruction Propagation

## Context
The repository recently recovered from a destructive reset that removed the `HaiberDyn-Authority` instruction stack. To stabilize the workspace, Copilot custom instructions plus supporting files were copied back into every dependent `.github` folder (including the `confucius` and `HaiberDyn-Terminal-4-vscode` workspaces) so that future agents can read the recovery guidance even when `HaiberDyn-Authority` is not the active working directory.

## Actions Taken
1. Confirmed the set of authoritative files that must travel with the instructions:
   - `HaiberDyn-Authority/.github/copilot-instructions.md`
   - `HaiberDyn-Authority/RESEARCH_METHODOLOGY_BROAD_TO_NARROW.md`
   - `HaiberDyn-Authority/PROJECT_STATUS.md`
   - `HaiberDyn-Authority/TASK_LOG.md`
   - `HaiberDyn-Authority/ACTIVE_PLAN.md`
   - `HaiberDyn-Authority/USER_INPUT_LOG.jsonl`
   - `HaiberDyn-Authority/HIF/Potential-Review/DECISION_EVALUATION_PROTOCOL.md`
   - `CLAUDE_DECISION_STATE.json`
2. Copied that set to each target `.github` directory (confucius + HaiberDyn-Terminal-4-vscode) using the same path structure, ensuring the instructions would remain available even if the authority folder was not loaded.
3. Audited the mirrored `copilot-instructions.md` files and identified a broken reference to `copilot-instructions-FUNCTIONAL.md`. Both copies were updated to point at the actual filename (`copilot-instructions.md`) so the subagent injection instructions no longer link to a missing document.

## Validation Notes
- All references in `copilot-instructions.md` now point to files that exist in this workspace (`HaiberDyn-Authority/...`, `CLAUDE_DECISION_STATE.json`, etc.).
- The only difference between the authoritative and mirrored copies is their absolute path contexts; any future change to one copy must be propagated to the other(s) immediately.

## Propagation Procedure for Future Repairs
1. Collect the master instruction set from `HaiberDyn-Authority` (the `.github` file plus the supporting markdown/data files listed above).
2. Copy the files into every external `.github` folder that will host Copilot/Claude agents, keeping the internal relative structure unchanged.
3. Run a quick verification pass: confirm each mirrored instruction still references valid files, rerun `git status` to ensure no leftovers, and record the action in this document so the next collaborator understands why the copy exists.

## Next Steps
- If additional support files are added (e.g., new decision protocols), add them to the list above and replicate the copy process.
- Keep this document pinned near the project root so future sessions can quickly understand the recovery context without digging through git history.

