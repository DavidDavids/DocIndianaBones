<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/operations/IMMEDIATE_ACTION.md
PROCESSED: 2026-01-17T16:55:28.757733
NOTE: Original source file may no longer exist at this location.
-->

# IMMEDIATE ACTION - Copy & Paste to Copilot (GPT-4o)

> **TAGS**: agent/implementation (1.00), operations/requirements (0.50), technical_architecture/architecture (0.30)

> **TYPE**: detail

# IMMEDIATE ACTION - Copy & Paste to Copilot (GPT-4o)

**This is your work for the next 1-2 weeks while Claude handles planning.**

---

## COPY THE TEXT BELOW AND PASTE INTO COPILOT

(Set model to GPT-4o before pasting)

---

You are building autonomous agents in Python for HaiberDyn.

**Your task:** Implement 8 agent development tasks from this file:
`/mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/automation/TASKSET_AGENTS_CODING.md`

**What you're building:**
- BaseAgent (foundation all agents inherit from)
- ResearcherAgent (gathers and synthesizes information)
- CoderAgent (writes and tests Python code)
- PlannerAgent (breaks down complex goals)
- Agent communication system (agents talk to each other)
- GitHub integration (agents execute tasks from GitHub queue)
- Unit tests (70%+ coverage)
- Documentation (guides, examples, architecture)

**Hardware needed:** Just your current Python setup (no Docker, K8s, or databases)

**Work location:** `/mnt/c/HaiberDyn-Local/github/`

**Execution order (can parallelize A002-A004):**

1. **TASK-A001: BaseAgent Class** (8-10 hours)
   - Read the task in TASKSET_AGENTS_CODING.md
   - Create: `HaiberDyn_Substrate/agents/base_agent.py`
   - Implement all methods listed
   - Verify acceptance criteria
   - Commit: `git add -A && git commit -m "feat: TASK-A001 - BaseAgent class"`

2. **TASK-A002: ResearcherAgent** (10-12 hours - can parallel with A003/A004)
   - Create: `HaiberDyn_Substrate/agents/researcher_agent.py`
   - Implement web search, fetch, summarize capabilities
   - Test with sample research task
   - Commit: `git add -A && git commit -m "feat: TASK-A002 - ResearcherAgent"`

3. **TASK-A003: CoderAgent** (12-14 hours - can parallel with A002/A004)
   - Create: `HaiberDyn_Substrate/agents/coder_agent.py`
   - Implement code writing, execution, testing
   - Safe code execution with timeout
   - Commit: `git add -A && git commit -m "feat: TASK-A003 - CoderAgent"`

4. **TASK-A004: PlannerAgent** (8-10 hours - can parallel with A002/A003)
   - Create: `HaiberDyn_Substrate/agents/planner_agent.py`
   - Implement task decomposition, dependency analysis
   - Commit: `git add -A && git commit -m "feat: TASK-A004 - PlannerAgent"`

5. **TASK-A005: Agent Communication** (6-8 hours)
   - Create: `agent_registry.py`, `message_queue.py`, `task_handoff.py`
   - Enable agents to discover and message each other
   - Commit: `git add -A && git commit -m "feat: TASK-A005 - Agent communication"`

6. **TASK-A006: GitHub Integration** (6-8 hours)
   - Create: `github_task_executor.py`
   - Connect agents to existing GitHub task queue
   - Route tasks to appropriate agents
   - Post results back to GitHub
   - Commit: `git add -A && git commit -m "feat: TASK-A006 - GitHub integration"`

7. **TASK-A007: Unit Tests** (10-12 hours)
   - Create: `tests/test_*.py` files
   - Test all agent implementations
   - Test multi-agent workflows
   - Achieve 70%+ code coverage
   - Run: `pytest HaiberDyn_Substrate/agents/tests/`
   - Commit: `git add -A && git commit -m "test: TASK-A007 - Unit tests for agents"`

8. **TASK-A008: Documentation** (4-6 hours)
   - Create: README.md, AGENT_GUIDE.md, examples/
   - Document all agents and usage patterns
   - Docstrings in all classes
   - Type hints throughout
   - Commit: `git add -A && git commit -m "docs: TASK-A008 - Agent documentation"`

**Testing as you go:**
```bash
cd /mnt/c/HaiberDyn-Local/github
pytest HaiberDyn_Substrate/agents/tests/
```

**Total effort:** 64-80 hours (~8-10 full workdays)

**Success:** All 8 agents working, all tests passing, all code committed.

**Begin with TASK-A001 now. Code it. Test it. Ship it.**

---

## END OF TEXT TO PASTE

---

That's it. Paste that whole thing above into Copilot with gpt-4o model selected.

You'll have working agents by end of next week. 🚀

