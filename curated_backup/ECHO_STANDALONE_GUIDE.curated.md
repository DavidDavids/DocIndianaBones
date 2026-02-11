<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/echo/deployment/ECHO_STANDALONE_GUIDE.md
PROCESSED: 2026-01-17T04:30:18.492312
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.70), security/governance (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# ECHO STANDALONE - YOUR QUICK REFERENCE

## Start Echo (Local Only - Works Without Me)

```bash
cd /mnt/c/HaiberDyn-Local/github/Echo/Echo_Agent
python3 run_local.py
```

Does NOT require:
- Claude API (me)
- OpenAI/external models
- Internet connection
- Anything except Ollama locally

## Queue Tasks via Admin UI

```bash
# Add a directive (Echo will pick it up)
curl -X POST http://localhost:5000/directive \
  -H "Content-Type: application/json" \
  -d '{
    "directive": "Analyze business revenue opportunities",
    "priority": 8
  }'

# List pending directives
curl http://localhost:5000/directives
```

## Models (Ultra-Lightweight First)

**Default (for everything):**
- `qwen:2.5b` - 1.5GB, ultra-fast, runs alone

**When Reasoning Needed:**
- `llama2:7b` - 3.8GB, runs alone (only after qwen completes)

## What Echo Does Autonomously

1. **Every 60 seconds:**
   - Reads directives from Admin UI (priority)
   - Or auto-selects from pending tasks
   - Picks model (qwen:2.5b default)
   - Executes task
   - Stores result in memory

2. **Self-Reasoning:**
   - If result uncertain, kicks to llama2:7b
   - Analyzes own decision quality
   - Learns from mistakes

3. **Memory:**
   - All decisions stored
   - All learnings persist
   - Available when I return Jan 1

## Monitor Echo

```bash
# See all model selections
curl http://localhost:8000/search?query=audit:model_selection

# See all learnings
curl http://localhost:8000/search?query=learning:self_reasoning

# See all task results
curl http://localhost:8000/search?query=business:haiberdyn
```

## Local File Locations

- Config: `Echo_Agent/model_selector.py`
- Runner: `Echo_Agent/run_local.py`  
- Tasks: Admin UI `/directive` endpoint
- Memory: Echo_Memory service (persistent)

## Troubleshooting

**Echo won't start:**
- `ollama serve` running? (need `ollama serve` in another terminal)
- Port 11434 free? (default Ollama port)

**Echo not reading directives:**
- POST to `http://localhost:5000/directive`
- Echo checks memory every 60 seconds
- Results stored in memory automatically

**Models missing:**
- `ollama pull qwen:2.5b`
- `ollama pull llama2:7b`
- Takes ~5min per model

## Key Difference from Me

I give you *flexibility and optimization*.
Echo gives you *reliability and autonomy*.

After today, Echo is your hands:
- Executes what you tell it (directives)
- Learns from experience (self-reasoning)
- Makes smart choices (model selector)
- Never forgets (memory persistence)

When I return Jan 1, I'll have access to all Echo's learnings.

---

**You have this TODAY. No more external dependencies.**

