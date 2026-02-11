<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/MEMORY_TEST_PLAN.md
PROCESSED: 2026-01-17T04:30:17.424102
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/implementation (1.00), operations/testing (0.80), technical_architecture/architecture (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Memory Test Plan - Fresh Start

## Setup Complete ✓
- **Memory Store**: Cleared and empty
- **Agent Created**: `agent-8143bebd`
- **Docker Containers**: All running
- **Filter**: Ready with new logging

## Test Steps

### 1. Configure Filter in WebUI
1. Go to http://localhost:5000
2. Login as admin (password: admin)
3. Find the Echo Memory filter in the Pipes section
4. Set **AGENT_ID** = `agent-8143bebd`
5. Ensure **ENABLE_AUTO_MEMORY** = True
6. Ensure **ENABLE_INTELLIGENT_MEMORY** = True

### 2. Test Through WebUI Chat
1. Go to http://localhost:3000 (Open WebUI)
2. Start a new chat
3. **Send Message 1**: "Hi, my name is David"
   - Expected: Filter inlet injects any existing memories
   - Expected: Filter outlet extracts "David" as user name
   - Check logs for: `[Echo Memory] Stored fact: user.name = ...`

4. **Send Message 2**: "What do you know about me?"
   - Expected: Filter inlet searches for memories about "me" or "David"
   - Expected: Model should respond with injected memory context

### 3. Monitor Logs
Run this to watch memory activity:
```bash
docker logs -f echo-memory 2>&1 | grep -E "(api_request|api_response|store_operation|index_search)"
```

### 4. Verify Memory Was Stored
After the chat, run:
```bash
curl -s http://localhost:9000/api/v1/list | jq '.data.keys'
```

Expected to see keys like:
- `user.name` 
- Maybe other extracted facts

### 5. Test Recall
```bash
curl -s -X POST http://localhost:9000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{"query": "David"}' | jq '.data.matches'
```

Expected: Should find user.name with David's info

## Key Questions to Answer
1. Did filter inlet() execute? (Check for memory injection in response)
2. Did outlet() execute? (Check logs for "Stored fact")
3. What name pattern was extracted? (Should be "David" not "An" or "Qwen")
4. Can we recall it? (Search should find it)

## Filter Pattern Patterns Being Used
- User names: "my name is X" / "I'm X" / "I am X" / "call me X"
- Preferences: "I like/love/prefer/enjoy X"
- Goals: "I'm working on X" / "My goal is X"

## If Issues Occur
- Check if agent_id is properly set in filter valves
- Verify the name pattern extraction regex works for "my name is David"
- Check if memory store is receiving the store request
- Verify search with agent_id works properly

