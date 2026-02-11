<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/operations/TASK_AUTOMATION_SETUP.md
PROCESSED: 2026-01-17T04:30:18.498797
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), tools/deployment (0.70), ai_compatibility/testing (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Task Automation Setup Guide

**Status:** Ready for deployment
**Automation Type:** GitHub Issues → GPT-4o Queue
**Zero-Monitoring:** Yes - fully automated

---

## 🎯 What This Does

Completely automates the workflow between Claude Code and GPT-4o:

1. **I (Claude Code) break down work** into executable tasks
2. **Create GitHub Issues** automatically (no copy/paste)
3. **GitHub Actions** formats and acknowledges the task
4. **You copy task** to GPT-4o (still required, but one-time)
5. **GPT-4o executes** and posts results as comment
6. **GitHub marks complete** when labeled
7. **I verify and plan** next task automatically
8. **Zero monitoring** - everything runs in background

**Key**: No popups, no interaction required except when ready to review results.

---

## 📋 One-Time Setup (5 minutes)

### Step 1: Get GitHub Personal Access Token (PAT)

```bash
# In browser, go to:
https://github.com/settings/tokens?type=beta

# OR: Settings → Developer settings → Personal access tokens → Tokens (classic)

# Create new token with:
✓ repo (full control)
✓ workflow (read/write)
✓ gist
✓ admin:repo_hook
✓ admin:org_hook

# Copy token (you'll only see it once)
```

### Step 2: Add Token to Environment

```bash
# Add to your shell profile (~/.bashrc, ~/.zshrc, etc.)
export GH_TOKEN="your_token_here"

# Or set for current session:
export GH_TOKEN="your_token_here"

# Verify:
gh auth status
```

### Step 3: Enable Actions in GitHub

1. Go to your repo: https://github.com/DavidDavids/HaiberDyn
2. Click **Settings**
3. Click **Actions** (left sidebar)
4. Ensure "Allow all actions and reusable workflows" is enabled
5. Save

### Step 4: Verify Setup

```bash
# Test creating a task
python task-creator.py "Test Task" "This is a test task to verify setup"

# Should see: ✅ Task created: https://github.com/DavidDavids/HaiberDyn/issues/XXX
```

---

## 🚀 How to Use (Once Setup)

### Scenario 1: I Create a Simple Task

```
Me: I'm breaking down tool execution work into 3 tasks.
    TASK-1: Implement tool registry
    TASK-2: Wire tool execution loop
    TASK-3: Add error handling

[I run internally]
python task-creator.py "Implement tool registry" "..."
python task-creator.py "Wire tool execution loop" "..."
python task-creator.py "Add error handling" "..."

GitHub Actions automatically:
✓ Creates issues
✓ Labels them gpt4o-task + pending
✓ Posts task details
✓ Moves to processing status
```

### Scenario 2: You Get Task Notification

GitHub sends you notification:
```
🔔 New Issue: Implement tool registry
    Status: processing (pending)
    Labels: gpt4o-task, pending
```

### Scenario 3: You Execute Task

1. **Open the GitHub issue**
2. **Copy task details** (GitHub provides formatted version)
3. **Paste into GPT-4o** (VSCode Copilot chat)
4. **GPT-4o executes** and returns code/results
5. **You post comment** on GitHub issue with results:
   ```
   ## Results

   ✅ Completed successfully

   ### Files Modified:
   - HaiberDyn_Substrate/echo_agent/tools/registry.py

   ### Testing:
   ```
   (paste test output)
   ```

   ### Notes:
   (Any observations or blockers)
   ```
6. **Add label** `completed` to issue (click label button)

### Scenario 4: I Verify Automatically

GitHub notifies me:
```
Issue #123 labeled "completed"
Status: "in-review"
```

I fetch issue details:
1. Read results from comment
2. Verify code quality/acceptance criteria
3. Post next task OR approve for merge

```
Me: "Results look good. Moving to agent-development branch.
    Next task: TASK-2 - Wire tool execution loop
    [creates new issue]"
```

---

## 📊 Workflow Visualization

```
┌─────────────────────────────────────────────────────────────────┐
│ CLAUDE CODE (Planning & Verification)                           │
├─────────────────────────────────────────────────────────────────┤
│ 1. Break down work into discrete tasks                          │
│ 2. Run: python task-creator.py "Title" "Description"            │
│ 3. GitHub Actions processes automatically                       │
│ 4. YOU get notified                                             │
└────────────┬────────────────────────────────────────────────────┘
             │
             ↓ (GitHub Issue Created + Labeled)
┌─────────────────────────────────────────────────────────────────┐
│ YOU (Copy-Paste Once Per Task)                                  │
├─────────────────────────────────────────────────────────────────┤
│ 1. See issue notification                                       │
│ 2. Copy task details from GitHub                                │
│ 3. Paste into GPT-4o (VSCode Copilot)                           │
│ 4. Return to GitHub when done                                   │
│ 5. Post results as comment                                      │
│ 6. Add "completed" label                                        │
└────────────┬────────────────────────────────────────────────────┘
             │
             ↓ (Issue Labeled "completed")
┌─────────────────────────────────────────────────────────────────┐
│ GITHUB ACTIONS (Automatic Status Updates)                       │
├─────────────────────────────────────────────────────────────────┤
│ • Updates issue status                                          │
│ • Posts verification request                                    │
│ • Tags issue as "in-review"                                     │
└────────────┬────────────────────────────────────────────────────┘
             │
             ↓ (Results Available for Review)
┌─────────────────────────────────────────────────────────────────┐
│ CLAUDE CODE (Review & Next Planning)                            │
├─────────────────────────────────────────────────────────────────┤
│ 1. Fetch completed issue comments                               │
│ 2. Verify results meet acceptance criteria                      │
│ 3. Plan next task                                               │
│ 4. Loop back to step 1                                          │
└─────────────────────────────────────────────────────────────────┘

YOU ONLY INTERACT ONCE PER TASK (copy-paste)
NO MONITORING NEEDED
NO PERMISSION POPUPS
```

---

## 🛠️ Commands Reference

### Create Single Task

```bash
python task-creator.py "Task Title" "Detailed description with instructions"
```

### Create Multiple Tasks from File

Create `my-tasks.json`:
```json
[
  {
    "title": "Implement tool registry",
    "description": "Create the tool registry system...",
    "labels": ["gpt4o-task", "pending"]
  },
  {
    "title": "Wire execution loop",
    "description": "Connect tool execution to query endpoint...",
    "labels": ["gpt4o-task", "pending"]
  }
]
```

Then run:
```bash
python task-creator.py my-tasks.json
```

### Monitor Tasks

```bash
# View all pending tasks
gh issue list --label gpt4o-task --label pending

# View processing tasks
gh issue list --label gpt4o-task --label processing

# View completed tasks
gh issue list --label gpt4o-task --label completed

# Get details of specific task
gh issue view 123 --comments
```

---

## 🔒 Security & Privacy

### What's Protected

✅ Tasks are GitHub-private (not public)
✅ Results stay in private repo
✅ Token in environment (not in code)
✅ Workflows are not committed (in .gitignore)
✅ All automation artifacts are local-only

### Best Practices

```bash
# ✅ DO: Store token in environment
export GH_TOKEN="gh_..."

# ❌ DON'T: Hardcode token in scripts
# ❌ DON'T: Commit token to git
# ❌ DON'T: Store in plain text files

# Revoke token if compromised
https://github.com/settings/tokens
```

---

## 📈 Expected Workflow Efficiency

**Before (Manual):**
- You babysit each task
- Copy code to clipboard
- Wait for response
- Monitor for completion
- 26-hour marathons

**After (Automated):**
```
Task creation:     1 min (I write + run script)
Your interaction:  2 min per task (copy → paste → post results)
Review cycle:      Batch (review 5 tasks at once)
Total overhead:    ~5 hours per day → ~1 hour per day
```

**No monitoring. No popups. Just results.**

---

## 🐛 Troubleshooting

### "gh: command not found"

```bash
# Install GitHub CLI
brew install gh  # macOS
sudo apt install gh  # Ubuntu
# Or download from https://github.com/cli/cli/releases
```

### "Error: authentication required"

```bash
# Re-authenticate
gh auth login

# Or set token
export GH_TOKEN="your_token"
```

### Issue not created

```bash
# Test authentication
gh auth status

# Test token permissions
gh api user

# Check repo access
gh repo view
```

### GitHub Actions not running

1. Check repo settings → Actions → enabled
2. Check `.github/workflows/task-executor.yml` exists
3. Push workflow file to repo:
   ```bash
   git add .github/workflows/task-executor.yml
   git commit -m "Enable task automation workflow"
   git push
   ```

---

## 📝 Next Steps

1. **Complete Setup** (5 minutes):
   - Get PAT token
   - Set GH_TOKEN env var
   - Test `task-creator.py`

2. **After Production Testing**:
   - I start using task automation
   - You review results batch-style
   - Zero interruption workflow

3. **Future Enhancements**:
   - Auto-merge verified tasks
   - Slack notifications instead of GitHub
   - Result persistence to knowledge base
   - MCP servers for agent-to-agent

---

## ⚡ TL;DR

1. Get PAT: https://github.com/settings/tokens
2. Set `export GH_TOKEN="token_here"`
3. Test: `python task-creator.py "Test" "Test task"`
4. Done. Ready to use.

When I break down work:
- I automatically create GitHub issues
- You copy task → paste to GPT-4o → post results → label complete
- GitHub tracks status
- I verify and continue
- No babysitting needed

---

**Setup Time:** 5 minutes
**Per-Task Overhead:** ~2 minutes (copy/paste)
**Monitoring:** None (fully automated)
**Status:** Ready to deploy

