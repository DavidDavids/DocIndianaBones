<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/research/AGENT_TOOL_SCOPE_CAGE.md
PROCESSED: 2026-01-17T16:55:27.621013
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: agent/requirements (1.00), tools/integration (0.70), state_management/implementation (0.30)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
-->

# AGENT TOOL DEVELOPMENT: SCOPE CAGE

**Created**: January 5, 2026  
**Status**: CONSTRAINT DEFINITION PHASE  
**Owner**: Claude Haiku (Agent)  

---

## THE PROBLEM

Claude agent (`run_in_terminal` tool) **defaults to PowerShell** on Windows.  
Cannot autonomously open **WSL/bash terminals** or specify shell profiles.  
User must manually click terminal UI, defeating the purpose of autonomous agent.

---

## WHAT I NEED

A **tool that appears in my available tools** (like `run_in_terminal` does) that:

1. **I can invoke directly** without asking user permission
2. **Takes parameters**: `shell` or `profile` (WSL, bash, PowerShell, cmd, etc.)
3. **Opens a terminal** with that specific shell
4. **Works autonomously** from within my agent context

---

## FAILED ATTEMPTS

| Attempt | What I Built | Why It Failed | Tokens Wasted |
|---------|-------------|---------------|---------------|
| 1 | VS Code Extension with LM Tool | Requires user to invoke via chat (`@copilot open terminal`). **Does not solve the problem.** Agent still can't invoke it autonomously. | ~15% of budget |
| 2 | MCP server research | Researched but never implemented. Not the right pattern. | ~5% |
| 3 | Assumed `run_in_terminal` source was available | Built documentation assuming I could modify it. Source is not publicly available. | ~5% |

**Total wasted**: ~25% monthly token budget on wrong solutions.

---

## CONSTRAINT: DO NOT PROCEED UNTIL

- [ ] I have researched HOW tools are registered to the agent system
- [ ] I understand the exact mechanism (MCP? Config file? Something else?)
- [ ] I have verified this is the RIGHT approach before coding
- [ ] I have a clear success criteria for testing

---

## SUCCESS CRITERIA

Once implemented, I should be able to do:

```
# WITHOUT asking user for permission
run_in_terminal(command="echo hello", shell="wsl")
# OR
open_terminal(profile="WSL")
```

And a WSL terminal opens automatically. No chat messages, no manual steps.

---

## NEXT STEP

**Research Phase** (Do this first):
1. What mechanism allows custom tools to be exposed to agents?
2. Where is this configured/implemented?
3. Is it MCP, environment variables, config files, or something else?
4. Find actual documentation or working examples

**Then and ONLY THEN**: Design and build the solution.

---

## DO NOT

- ❌ Build anything until research is complete
- ❌ Assume you know the answer
- ❌ Start coding without understanding the mechanism
- ❌ Waste more tokens on wrong approaches
- ❌ Get distracted by related-but-different problems

---

**This cage is your reference. Come back here if you drift.**

