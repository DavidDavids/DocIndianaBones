<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/.claude/copilot_instructions.md
PROCESSED: 2026-01-17T16:55:22.628551
NOTE: Original source file may no longer exist at this location.
-->

# Claude Code Copilot Instructions for HaiberDyn Repository

> **TAGS**: operations/implementation (1.00), tools/deployment (0.80), security/governance (0.20)

> **TYPE**: detail

# Claude Code Copilot Instructions for HaiberDyn Repository

## Large File Prevention Policy

**CRITICAL: GitHub rejects files >100MB**

This repository has had multiple large file cleanup operations. This must NOT happen again.

### Before ANY Commit

**Check file sizes in the staging area:**
```bash
git diff --cached --stat
```

**If ANY file is >100MB:**
1. **STOP IMMEDIATELY**
2. **Ask the user:** "I'm about to commit files larger than 100MB. GitHub will reject this. What should I do?"
3. **Wait for user decision** before proceeding
4. Common large file patterns to watch:
   - `consolidation_output/` - processing artifacts (typically 28MB+)
   - `*.jsonl` files (SUBSTRATE_BRAIN.jsonl, etc.) - data files (typically 24MB+)
   - `profiler_results/` - profiler outputs (typically 13MB+)
   - `*_shard_*.md` - large markdown shards (typically 8MB+)
   - `BACKUPS/` - backup directories (can accumulate large files)

### Current .gitignore Status

The following patterns are ignored and should NOT be committed:
- `consolidation_output/`
- `CONSOLIDATION_*.md`
- `CONSOLIDATED_*.md`
- `SUBSTRATE_BRAIN.jsonl`
- `SUBSTRATE_BRAIN_REVIEW.jsonl`
- `**/*_shard_*.md`
- `**/profiler_results/`
- `profiler_report.json`
- `BACKUPS/`

### History of Large File Issues

This is **NOT the first cleanup** - we've had to repair git history before due to large files. The Dec 27, 2025 cleanup removed 140MB+ of large files after a soft reset and re-commit strategy.

## Git Configuration - SSH Remote & Authentication

**IMPORTANT: This repository uses SSH for git operations, NOT HTTPS.**

### SSH Remote Configuration

When pushing or pulling, ensure the remote is set to SSH:

```bash
git remote set-url origin git@github.com:DavidDavids/HaiberDyn.git
```

**Never use HTTPS remote** (`https://github.com/...`) as it requires complex credential helpers and will fail.

### SSH Authentication Socket (REQUIRED FOR ALL GIT OPERATIONS)

The user has set up a persistent SSH authentication socket for seamless git operations.

**BEFORE ANY GIT PUSH/PULL/OPERATION, ALWAYS RUN:**

```bash
export SSH_AUTH_SOCK=~/.ssh/ssh-auth-sock
```

This ensures git can access the unlocked SSH key for authentication.

**This must be the FIRST line before any `git push`, `git pull`, or git operations.**

### Action Required

**Do not be a silent assistant.** If you see large files about to be committed, flag it to the user. Let them decide.

