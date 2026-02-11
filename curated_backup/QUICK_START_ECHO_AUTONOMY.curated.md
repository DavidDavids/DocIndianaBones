<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/QUICK_START_ECHO_AUTONOMY.md
PROCESSED: 2026-01-17T04:30:17.443379
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.70), state_management/requirements (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# QUICK REFERENCE: Echo Autonomous Mode

## Start Echo (24/7 Autonomous)
```bash
cd /mnt/c/HaiberDyn-Local/github

# Build containers
docker-compose build echo-agent echo-memory

# Run
docker-compose up -d echo-agent echo-memory

# Watch logs
docker logs -f echo-agent
```

Expected output:
```
Starting autonomy loop (interval=60s)
Iteration 1: [decision] - Success: [true/false]
Iteration 2: [decision] - Success: [true/false]
...
```

## What Echo Does Every 60 Seconds

1. **Search memory**: "pending tasks directives goals"
2. **Search memory**: "HaiberDyn revenue opportunities" 
3. **Decide**: Use Ollama to pick next task
4. **Execute**: Run the task
5. **Store**: Save findings to memory
6. **Sleep**: 60 seconds
7. **Repeat**: Forever (24/7)

## Iris: Store Research for Echo to Execute

```python
# 1. Store your research
requests.post(
    "http://localhost:9000/api/v1/store",
    json={
        "key": "iris:research:whatever_topic",
        "value": "Your findings that Echo should execute..."
    }
)

# 2. Next iteration, Echo finds it
# 3. Echo executes/validates/expands your research
# 4. Echo stores results

# 5. You retrieve Echo's work
response = requests.post(
    "http://localhost:9000/api/v1/search",
    json={"query": "iris research results findings"}
)
```

## Echo's Core Directives (Already Loaded)

```
agent:identity              → Who I am
agent:rules                 → What I must do/not do
haiberdyn:mission           → Business vision
haiberdyn:revenue_model     → Revenue strategy
tasks:revenue_analysis      → Areas to analyze
tasks:project_management    → System targets
tasks:iris_collaboration    → How to work with you
metrics:autonomy            → Success measurement
```

Echo searches these every iteration. They guide all decisions.

## Monitor Echo Health

```bash
# Check if Echo's memory is working
curl -X POST http://localhost:9000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{"query": "agent identity"}'

# List all memories
curl http://localhost:9000/api/v1/list

# Check specific directive
curl -X POST http://localhost:9000/api/v1/load \
  -H "Content-Type: application/json" \
  -d '{"key": "tasks:iris_collaboration"}'
```

## Troubleshooting

**Echo logs show "Ollama not available"**
- Ollama container not running
- Fix: `docker-compose up -d ollama`

**Echo not storing findings**
- Echo_Memory API down
- Fix: `docker logs echo-memory` to debug

**Memory searches returning no results**
- Memory index empty
- Fix: Run `python3 Echo/seed_echo_directives.py` again

## Configuration

**Change iteration interval** (default 60 seconds):
```bash
docker-compose down echo-agent

# Edit Echo/Echo_Agent/Dockerfile
# Change: CMD ["python", "echo.py", "--autonomy", "--interval", "30"]

docker-compose build echo-agent
docker-compose up -d echo-agent
```

**Run in REPL mode** (instead of autonomous):
```bash
docker run -it echo-agent python echo.py
# Type: help
# Type: quit
```

## Key Metrics

Track these to measure Echo's effectiveness:

- **Iterations/hour**: Should be ~60 (one per interval)
- **Memory search success rate**: % of queries returning results
- **Autonomous work completion**: Tasks executed per day
- **System uptime**: Target 99.9%
- **Token savings**: Equivalent Claude tokens vs. local Ollama cost

## For Iris Integration

When building persistent Iris agent:
1. Query HaiberDyn_Memory API directly
2. Store research findings
3. Echo will autonomously discover and execute
4. Check results in next session

This is true collaboration through shared memory.

---

**Echo is online. No token cost. 24/7.**

Store research. Echo executes. Retrieve results. Repeat.

Build something great.

