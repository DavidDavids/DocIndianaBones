<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/COMPREHENSIVE_USER_TESTING_GUIDE.md
PROCESSED: 2026-01-17T04:30:17.393165
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: logic_flows/implementation (1.00), operations/deployment (0.60), memory/requirements (0.40)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# HaiberDyn Phase B.1 - Comprehensive User Testing Guide

**Purpose**: Complete testing of semantic memory storage and retrieval system

**Ready**: ✅ Phase B.1 deployed to pre-prod
**Test Duration**: 30 minutes to 2 hours (depending on depth)
**Testers**: Product Managers, End Users, QA

---

## Part 1: Environment Setup (5 minutes)

### 1.1 Start Pre-Prod Services
```bash
cd /mnt/c/HaiberDyn-Local/github

# Start all services (Memory API, Admin UI, Agent)
docker-compose -f docker-compose.preprod.yml up -d

# Verify services are healthy
docker-compose -f docker-compose.preprod.yml ps
```

**Expected Output**:
```
CONTAINER ID   STATUS             PORTS                  NAMES
...            Up (healthy)       0.0.0.0:7701->8000    haiberdyn-memory
...            Up                 0.0.0.0:7702->5000    haiberdyn-admin
...            Up                 N/A                    haiberdyn-agent
```

### 1.2 Verify Services Are Responding
```bash
# Memory API health check
curl -s http://localhost:7701/api/health | jq '.'

# Admin UI health check (should return 200)
curl -I http://localhost:7702/ | head -1
```

**Expected**:
- Memory API: `{"status": "healthy", ...}`
- Admin UI: `HTTP/1.1 200 OK`

### 1.3 Access Web Interfaces

**Admin Web UI**: http://localhost:7702
- Login with: `admin` / `haiberdyn2025`
- You should see: Dashboard, Agents, Memories, Backups, Users

**Memory API Documentation**: http://localhost:7701/docs
- Interactive API testing interface
- Can test all endpoints directly

---

## Part 2: Semantic Memory Testing (Create Agent)

### 2.1 Create an Agent via Admin UI

1. Navigate to **Agents** tab in Admin UI
2. Click **"Create New Agent"**
3. Fill in:
   - **Agent Name**: `TestAgent-PM-001`
   - **Description**: `Testing semantic memory storage and retrieval`
   - **Model**: `qwen2.5:7b` (or available model)
4. Click **"Create Agent"**

**Expected**: Agent created successfully, you see agent ID in response

### 2.2 Verify Agent Creation

Command line verification:
```bash
curl -s http://localhost:7701/api/agents | jq '.agents[] | {name, id, status}'
```

**Expected**:
```json
{
  "name": "TestAgent-PM-001",
  "id": "agent-abc123...",
  "status": "active"
}
```

---

## Part 3: Test Memory Storage (Add Commitments)

### 3.1 Store Commitment via Web Form (Easy Path)

1. In Admin UI, go to **Memories** tab
2. Click **"Add Commitment"**
3. Fill in the form:

**Example Commitment 1**:
- **Statement**: "We will deliver the Q1 feature by March 31st"
- **Domain**: `delivery`
- **Agent**: `TestAgent-PM-001`
- **Status**: `active`
- **Confidence**: `0.95`

Click **"Save"**

**Expected**: Commitment saved, ID displayed

### 3.2 Store Additional Commitments (API Path - Semantic Testing)

These are for testing semantic similarity:

```bash
# Commitment 2: Shipping/Logistics
curl -X POST http://localhost:7701/api/commitments \
  -H "Content-Type: application/json" \
  -d '{
    "statement": "We will ship the product by end of month",
    "domain": "delivery",
    "agent_id": "TestAgent-PM-001",
    "status": "active",
    "confidence": 0.90,
    "timestamp": "'$(date -u +"%Y-%m-%dT%H:%M:%SZ")'",
    "metadata": {"type": "shipping"}
  }'

# Commitment 3: Implementation
curl -X POST http://localhost:7701/api/commitments \
  -H "Content-Type: application/json" \
  -d '{
    "statement": "Engineering team will implement user authentication next sprint",
    "domain": "engineering",
    "agent_id": "TestAgent-PM-001",
    "status": "active",
    "confidence": 0.88,
    "timestamp": "'$(date -u +"%Y-%m-%dT%H:%M:%SZ")'",
    "metadata": {"type": "implementation"}
  }'

# Commitment 4: Support/Service
curl -X POST http://localhost:7701/api/commitments \
  -H "Content-Type: application/json" \
  -d '{
    "statement": "Customer support team will respond to tickets within 24 hours",
    "domain": "support",
    "agent_id": "TestAgent-PM-001",
    "status": "active",
    "confidence": 0.92,
    "timestamp": "'$(date -u +"%Y-%m-%dT%H:%M:%SZ")'",
    "metadata": {"type": "support"}
  }'

# Commitment 5: Timeline
curl -X POST http://localhost:7701/api/commitments \
  -H "Content-Type: application/json" \
  -d '{
    "statement": "Project timeline extended to Q2 due to resource constraints",
    "domain": "planning",
    "agent_id": "TestAgent-PM-001",
    "status": "active",
    "confidence": 0.85,
    "timestamp": "'$(date -u +"%Y-%m-%dT%H:%M:%SZ")'",
    "metadata": {"type": "timeline"}
  }'
```

**Expected**: Each returns: `{"success": true, "id": "commit-xxx"}`

---

## Part 4: Test Semantic Search (The Magic!)

### 4.1 Keyword Search (Traditional)

**Search For**: "delivery"
```bash
curl -X POST http://localhost:7701/api/search \
  -H "Content-Type: application/json" \
  -d '{"query": "delivery", "limit": 10}'
```

**Expected**: Returns only exact/near-exact keyword matches:
- "deliver the Q1 feature"
- "ship the product"
- Might miss "timeline extended" (not keyword match)

### 4.2 Semantic Search (NEW - Phase B.1)

**Same Query, Semantic Understanding**: "delivery"
```bash
curl -X POST http://localhost:7701/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "delivery",
    "limit": 10
  }'
```

**Expected**: Hybrid results including semantic matches:
- "deliver the Q1 feature" (keyword match)
- "ship the product" (keyword match)
- "project timeline extended" (semantic: related to delivery planning)
- "implement user authentication" (semantic: related milestone)

**Notice**: Results include conceptually related commitments, not just keyword matches!

### 4.3 Test Semantic Similarity

**Query**: "shipping timeline" - Notice how it understands the relationship

```bash
curl -X POST http://localhost:7701/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "shipping timeline",
    "limit": 5
  }'
```

**Expected**: Results ranked by semantic relevance:
1. "ship the product by end of month" (exact semantic match)
2. "deliver the Q1 feature by March 31st" (delivery + timeline)
3. "project timeline extended" (timeline semantic)
4. Others by relevance

### 4.4 Test Domain Filtering

**Query**: "delivery" (domain: "delivery" only)

```bash
curl -X POST http://localhost:7701/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "delivery",
    "domain": "delivery",
    "limit": 10
  }'
```

**Expected**: Only delivery domain results:
- "deliver the Q1 feature"
- "ship the product"
- (NOT engineering, support, planning)

### 4.5 Test Confidence Filtering

**Query**: High confidence commitments only

```bash
curl -X POST http://localhost:7701/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "commitment",
    "min_confidence": 0.90,
    "limit": 10
  }'
```

**Expected**: Only commitments with confidence >= 0.90

---

## Part 5: Test Hybrid Score Fusion

### 5.1 Compare Search Methods

**Method 1**: Keyword Only
```bash
curl -X POST http://localhost:7701/api/search \
  -H "Content-Type: application/json" \
  -d '{"query": "future plans", "limit": 5}' | jq '.results[].statement'
```

**Method 2**: Semantic Only
```bash
curl -X POST http://localhost:7701/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "future plans",
    "vector_weight": 1.0,
    "keyword_weight": 0.0,
    "limit": 5
  }' | jq '.results[].statement'
```

**Method 3**: Hybrid (60% vector, 40% keyword)
```bash
curl -X POST http://localhost:7701/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "future plans",
    "vector_weight": 0.6,
    "keyword_weight": 0.4,
    "limit": 5
  }' | jq '.results[] | {statement, combined_score, vector_score, keyword_score}'
```

**Expected**: Each method returns different results:
- Keyword: Only exact phrase matches
- Semantic: Conceptually related
- Hybrid: Best of both, scored fairly

---

## Part 6: Test Memory Persistence

### 6.1 Store Memory and Restart Service

**Step 1**: Add a commitment with a unique phrase
```bash
curl -X POST http://localhost:7701/api/commitments \
  -H "Content-Type: application/json" \
  -d '{
    "statement": "UNIQUE_TEST_ID_12345: This should persist after restart",
    "domain": "testing",
    "agent_id": "TestAgent-PM-001",
    "status": "active",
    "confidence": 1.0,
    "timestamp": "'$(date -u +"%Y-%m-%dT%H:%M:%SZ")'"
  }'
```

**Step 2**: Verify it's stored
```bash
curl -X POST http://localhost:7701/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{"query": "UNIQUE_TEST_ID_12345"}' | jq '.results | length'
```

**Expected**: Returns `1` (found it)

**Step 3**: Restart the memory service
```bash
docker-compose -f docker-compose.preprod.yml restart haiberdyn-memory
```

**Step 4**: Wait for healthy status
```bash
# Wait for health check to pass
sleep 10
curl -s http://localhost:7701/api/health
```

**Step 5**: Search again
```bash
curl -X POST http://localhost:7701/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{"query": "UNIQUE_TEST_ID_12345"}' | jq '.results | length'
```

**Expected**: Still returns `1` (memory persisted across restart)

---

## Part 7: Bulk Load Test (Stress Test)

### 7.1 Load 100 Commitments

```bash
for i in {1..100}; do
  curl -X POST http://localhost:7701/api/commitments \
    -H "Content-Type: application/json" \
    -d '{
      "statement": "Commitment number '$i': Task '$((RANDOM % 10))' by date '$((RANDOM % 30))'/12",
      "domain": "'$(echo "delivery support engineering planning" | tr ' ' '\n' | shuf -n1)'",
      "agent_id": "TestAgent-PM-001",
      "status": "active",
      "confidence": '$((RANDOM % 100 | awk "{print \$1/100}"))',
      "timestamp": "'$(date -u +"%Y-%m-%dT%H:%M:%SZ")'"
    }' \
    2>/dev/null &

  # Throttle to avoid overwhelming the API
  if [ $((i % 10)) -eq 0 ]; then
    echo "Loaded $i commitments..."
    sleep 1
  fi
done

wait
echo "Bulk load complete!"
```

### 7.2 Verify Load and Performance

```bash
# Check total stored
curl -s http://localhost:7701/api/semantic/stats | jq '.vector_store.total_entries'

# Test search latency (time the response)
time curl -X POST http://localhost:7701/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{"query": "task", "limit": 10}' > /dev/null
```

**Expected**:
- Total entries: ~100+
- Search latency: < 100ms (usually 10-50ms)

---

## Part 8: Natural Language Q&A Testing

### 8.1 Test via Agent CLI

**Open Interactive Agent**:
```bash
docker-compose -f docker-compose.preprod.yml exec haiberdyn-agent python echo.py --interactive
```

**Ask Natural Language Questions**:
```
> What deliverables did we commit to?
```

**Behind the Scenes**:
1. Question converted to embedding
2. Semantic search finds relevant commitments
3. Agent uses results to answer naturally

**Expected**: Agent mentions delivery commitments in response

### 8.2 Ask Follow-up Questions

```
> Which tasks are in the support domain?

> What commitments have high confidence?

> Tell me about our timeline changes
```

**Expected**: Agent answers based on semantic understanding of stored commitments

---

## Part 9: Admin Web UI Features

### 9.1 Memories Dashboard

Navigate to **Memories** tab:
- See all stored commitments
- Filter by domain, status, agent
- See semantic search relevance scores
- View commit dates and confidence

### 9.2 Search Interface

In Admin UI:
- Use regular search (keyword)
- Switch to semantic search
- Compare results visually
- View similarity scores

### 9.3 Bulk Operations

- Export all memories (JSON/CSV)
- View index statistics
- Clear old memories
- Backup/restore

---

## Part 10: Performance Testing

### 10.1 Search Response Time

For each query type, note response time:

**Keyword Search**:
```bash
time curl -X POST http://localhost:7701/api/search \
  -H "Content-Type: application/json" \
  -d '{"query": "task", "limit": 20}' > /dev/null 2>&1
```

**Semantic Search**:
```bash
time curl -X POST http://localhost:7701/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{"query": "task", "limit": 20}' > /dev/null 2>&1
```

**Expected**:
- Keyword: ~5-10ms
- Semantic: ~15-50ms (vector embedding overhead)
- Both well under 100ms (acceptable for interactive use)

### 10.2 Concurrent Requests

Test with multiple simultaneous searches:

```bash
# Run 10 searches in parallel
for i in {1..10}; do
  curl -X POST http://localhost:7701/api/semantic/search \
    -H "Content-Type: application/json" \
    -d '{"query": "task '$i'", "limit": 5}' &
done
wait
```

**Expected**: All complete successfully, no errors

---

## Test Success Criteria

✅ **Phase B.1 Testing Complete When**:

1. ✅ Services start without errors
2. ✅ Agent can be created via Admin UI
3. ✅ Commitments can be stored via UI and API
4. ✅ Keyword search finds exact matches
5. ✅ Semantic search finds conceptually related commitments
6. ✅ Domain filtering works correctly
7. ✅ Results survive service restart
8. ✅ Bulk load test handles 100+ commitments
9. ✅ Search latency < 100ms consistently
10. ✅ Admin UI displays results correctly
11. ✅ Agent can answer questions using memories
12. ✅ Hybrid scoring combines vector + keyword results

---

## Troubleshooting

### Service Won't Start
```bash
docker-compose -f docker-compose.preprod.yml logs haiberdyn-memory
```

### Memory API not responding (7701)
```bash
curl -v http://localhost:7701/api/health
```

### Admin UI not loading (7702)
```bash
docker-compose -f docker-compose.preprod.yml logs haiberdyn-admin
```

### Search returning no results
- Verify commitments exist: `curl http://localhost:7701/api/commitments`
- Check if FAISS index is available: `curl http://localhost:7701/api/semantic/stats`

### High search latency (>500ms)
- Check memory service logs
- Monitor CPU/RAM: `docker stats haiberdyn-memory`
- Try smaller limit (e.g., 5 instead of 20)

---

## Next Steps After Testing

1. **Document Findings**: Note any issues/improvements
2. **Collect Metrics**: Response times, result quality
3. **User Feedback**: What works well? What needs improvement?
4. **Report to Dev**: Any bugs or feature requests
5. **Prepare Phase B.2**: Advanced indexing, batch operations

---

## Support

For issues during testing:
1. Check logs: `docker-compose -f docker-compose.preprod.yml logs`
2. Review API docs: http://localhost:7701/docs
3. Test with curl before checking UI
4. Restart services: `docker-compose -f docker-compose.preprod.yml restart`

**Good luck testing! 🚀**


