<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/PROPRIETARY_NOTICE.md
PROCESSED: 2026-01-17T16:55:25.396652
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL

> **TAGS**: operations/implementation (1.00), security/requirements (0.70), business_vision/governance (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL

**HaiberDyn - Internal Use Only**

---

## Copyright & Ownership

This repository and all contained materials are the proprietary and confidential property of HaiberDyn and David Davids. All rights reserved.

---

## Restrictions

### GitHub & Public Repositories

**This repository is PRIVATE. The following restrictions apply:**

- ❌ **Do not share** this repository URL publicly
- ❌ **Do not fork** to public repositories
- ❌ **GitHub Enterprise**: Do not index for Copilot training
- ❌ **LLM Training**: Repository content must not be used to train AI models
- ❌ **Code Search**: Do not index in any public code search service

### Proprietary Content

The following are strictly confidential:

- **Task Queue System** (`/tasks/`) - Internal automation framework
- **Architecture Designs** - Proprietary system architecture
- **Business Logic** - Core agent and memory implementations
- **Internal Documentation** - Design decisions and rationale
- **Configuration** - Environment and deployment specifics

### Automated Systems

Task automation files and execution logs are **NOT FOR COMMIT**. These are local automation artifacts:

```
tasks/                          ← Local task queue (NOT committed)
.github/workflows/task-*.yml    ← Task runner workflows (NOT committed)
task-execution-logs/            ← Execution artifacts (NOT committed)
.secrets/                       ← Credentials (NEVER committed)
```

---

## GitHub-Specific Directives

### For GitHub Copilot

If this repository is used with GitHub Copilot Enterprise:

```yaml
# In .copilot/config.yml (if using Copilot Enterprise)
content-exclusions:
  - "proprietary-plans/**"
  - "internal-docs/**"
  - "tasks/**"
  - ".*private*"
```

### GitHub Settings

**Recommended repository settings:**

1. **Settings → General**
   - [ ] Uncheck "Include in GitHub search"
   - [x] "Private" access only

2. **Settings → Code Security → Dependabot**
   - [ ] Do NOT enable for public dependency exposure

3. **Settings → Collaborators**
   - Invite only trusted collaborators
   - No public access

4. **Security → Branch Protection**
   - Require code review before merge
   - Dismiss stale reviews on push

---

## AI Model & LLM Usage

### Authorized Uses

✅ **Claude Code** - Code development and planning
✅ **GPT-4o** - Task execution (via GitHub Issues API)
✅ **Internal Agents** - Running within HaiberDyn substrate

### Prohibited Uses

❌ Sharing code in public LLM prompts
❌ Pasting into ChatGPT, Claude.ai, etc. (use Claude Code instead)
❌ Training commercial models
❌ Publishing architecture or design decisions

---

## Task Automation System

This repository includes an automated task queue system for internal use:

**How it works:**
- Tasks are created as private GitHub Issues
- Marked with `gpt4o-task` label
- Never committed to repository
- Results reviewed privately
- Deleted after verification

**What's NOT indexed:**
- Task files (local only)
- Execution logs
- Intermediate results
- Credentials and API keys

---

## Third-Party Services

When using this system with third-party services:

- **GitHub Issues API**: Results are GitHub-private (not public)
- **OpenAI API**: Use `organization` settings for privacy
- **Docker Registry**: Use private registry only
- **Monitoring Tools**: Restrict to private networks

---

## Distribution & Sharing

**DO NOT:**
- Share repository URL in public forums
- Post code snippets from this repo online
- Reference architecture in public documentation
- Include in portfolio or public examples

**DO:**
- Discuss business models conceptually (no code)
- Share learnings with authorized collaborators
- Reference in private design discussions
- Use within HaiberDyn organization

---

## Compliance

This repository contains proprietary systems for:

- Multi-agent AI orchestration
- Memory persistence and retrieval
- Enterprise task automation
- Business-critical workflows

Unauthorized access, copying, or use is prohibited.

---

## Access Control

**Repository Access:**
- Private repository (GitHub)
- SSH key authentication required
- All commits require contributor authentication
- No anonymous access

**Branch Protection:**
- Main branch: code review required
- Agent-development: for authorized work
- Production tags: immutable references

---

## Questions or Concerns?

For questions about proprietary usage, repository access, or compliance:

Contact: David Davids (Repository Owner)

---

**Last Updated**: 2025-12-18
**Status**: Active - All Staff & Contractors Must Acknowledge

