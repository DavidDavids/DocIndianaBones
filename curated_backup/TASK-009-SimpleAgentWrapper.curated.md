<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/TASK-009-SimpleAgentWrapper.md
PROCESSED: 2026-01-17T04:30:17.451404
NOTE: Original source file may no longer exist at this location.
-->

# TASK-009: Create Researcher Agent Wrapper

> **TAGS**: agent/implementation (1.00), technical_architecture/integration (0.80), operations/deployment (0.20)

> **TYPE**: detail

# TASK-009: Create Researcher Agent Wrapper

**Complexity:** SIMPLE CODE ONLY
**Real Time:** 10-15 minutes of GPT-4o execution
**What:** Create a thin wrapper around existing echo.py substrate

## The ONLY Thing to Do

The substrate already has:
- `echo.py` - autonomy loop (✅ exists)
- `tool_shed.py` - tool invocations (✅ exists)
- `context_health.py` - drift detection (✅ exists)
- `memory_http_client.py` - memory engine (✅ exists)

You are NOT building these. You are wrapping them.

## Exact Code to Write

File: `HaiberDyn_Substrate/agents/researcher_agent.py`

**DO THIS EXACTLY:**

```python
# Proprietary header (copy from echo.py)

from HaiberDyn_Substrate.echo_agent.echo import Echo
from HaiberDyn_Substrate.echo_agent.tool_shed import ToolShed

class ResearcherAgent:
    """Thin wrapper around Echo for research tasks"""

    def __init__(self):
        self.echo = Echo()
        self.tools = ToolShed()
        self.agent_role = "Researcher"
        self.agent_mission = "Gather and synthesize information"

    async def research_topic(self, topic: str) -> dict:
        """
        Use existing autonomy loop to research topic.

        This invokes the echo.py autonomy loop which handles:
        - Context loading
        - Memory retrieval
        - Tool invocation
        - Result reporting
        """
        prompt = f"Research the topic: {topic}. Use web_search tool. Synthesize findings."

        # Call the existing autonomy loop
        result = await self.echo.run_autonomy_loop(
            goal=prompt,
            agent_role=self.agent_role,
            agent_mission=self.agent_mission,
            allowed_tools=["web_search", "web_fetch", "summarize"]
        )

        return result
```

**That's it. 20 lines of code.**

## What You're NOT Doing

❌ Creating your own autonomy loop (it exists)
❌ Building your own memory engine (it exists)
❌ Implementing tool invocation (it exists)
❌ Writing your own state management (it exists)

## What You ARE Doing

✅ Naming the wrapper
✅ Calling the existing Echo autonomy loop
✅ Specifying the agent role/mission
✅ Listing allowed tools

## Verification

**This code must:**
- Import Echo successfully (verify: `from HaiberDyn_Substrate.echo_agent.echo import Echo` works)
- Import ToolShed successfully
- Instantiate without errors
- Call the autonomy loop method that already exists in echo.py
- That's all. No tests needed. No extra code.

## Commit

```bash
git add HaiberDyn_Substrate/agents/researcher_agent.py
git commit -m "feat: TASK-009 - Add ResearcherAgent wrapper"
```

---

**Time Expected:** 5 minutes max (read this, write 20 lines, commit)

If you're doing anything more complex, you're doing it wrong.

