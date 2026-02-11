<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/operations/PHASE_B1_PREPROD_DEPLOYMENT.md
PROCESSED: 2026-01-17T04:30:18.496739
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.70), security/testing (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Phase B.1 Pre-Production Deployment Guide

**Purpose**: Deploy Phase B.1 Vector Embeddings to pre-prod environment for PM testing

**Status**: Ready for Deployment
**All Tests**: 116/116 Passing ✅

---

## Quick Deployment Checklist

### Pre-Deployment Verification (5 min)
- [x] All 116 tests passing
- [x] Code committed to main branch
- [x] No breaking changes to Phase A functionality
- [x] Documentation complete
- [ ] **Deploy to pre-prod** (next)

### Deployment Steps (15 min)

#### 1. Pull Latest Code to Pre-Prod
```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory
git pull origin main
```

#### 2. Verify Virtual Environment
```bash
source venv/bin/activate
pip list | grep -E "faiss|sentence-transformers|whoosh"
```

Expected output:
```
faiss-cpu          (or faiss-gpu)
sentence-transformers
whoosh
```

#### 3. Run Pre-Prod Test Suite
```bash
source venv/bin/activate
python3 -m pytest tests/ -v --tb=short
```

Expected: All 116 tests pass in < 90 seconds

#### 4. Start Memory Service
```bash
# Terminal 1: Start memory service on port 8000
source venv/bin/activate
python3 api_server.py
```

Expected output:
```
INFO:     Started server process [PID]
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

#### 5. Verify Semantic Endpoints (New)
```bash
# Terminal 2: Test new semantic endpoints
curl -X POST http://localhost:8000/api/semantic/stats
```

Expected response:
```json
{
  "vector_store": {
    "available": true,
    "total_entries": 0,
    "model": "all-MiniLM-L6-v2",
    "embedding_dim": 384
  },
  "whoosh_indexer": {
    "available": true,
    "total_indexed": 0
  }
}
```

---

## Pre-Prod Testing Plan for PM

### Test Scenario 1: Add Commitments via API
```bash
curl -X POST http://localhost:8000/api/semantic/add-commitment \
  -H "Content-Type: application/json" \
  -d '{
    "id": "commit-1",
    "statement": "We will deliver feature X by Friday",
    "domain": "delivery",
    "agent_id": "echo-1",
    "customer_id": "customer-x",
    "status": "active",
    "confidence": 0.95,
    "timestamp": "2025-12-18T12:00:00Z"
  }'
```

Expected: `{"success": true, "message": "Commitment added to semantic index"}`

### Test Scenario 2: Semantic Search
```bash
curl -X POST http://localhost:8000/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "delivery feature",
    "limit": 10,
    "vector_weight": 0.6,
    "keyword_weight": 0.4
  }'
```

Expected: Hybrid search results ranked by relevance score

### Test Scenario 3: Domain-Filtered Search
```bash
curl -X POST http://localhost:8000/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "feature",
    "domain": "delivery",
    "limit": 5
  }'
```

Expected: Results filtered to "delivery" domain only

### Test Scenario 4: Check Index Statistics
```bash
curl -X GET http://localhost:8000/api/semantic/stats
```

Expected: Index statistics with entry counts

---

## New Endpoints in Pre-Prod

### 1. Add Commitment to Semantic Index
**POST** `/api/semantic/add-commitment`

Request:
```json
{
  "id": "unique-id",
  "statement": "Text of commitment",
  "domain": "operational",
  "agent_id": "echo-1",
  "customer_id": "cust-1",
  "status": "active",
  "confidence": 0.95,
  "timestamp": "2025-12-18T12:00:00Z"
}
```

Response:
```json
{
  "success": true,
  "message": "Commitment added to semantic index",
  "id": "unique-id"
}
```

### 2. Hybrid Semantic Search
**POST** `/api/semantic/search`

Request:
```json
{
  "query": "search query text",
  "limit": 10,
  "domain": "operational",  // optional
  "vector_weight": 0.6,     // optional (default)
  "keyword_weight": 0.4     // optional (default)
}
```

Response:
```json
{
  "query": "search query text",
  "results": [
    {
      "id": "commit-1",
      "statement": "...",
      "combined_score": 0.85,
      "vector_score": 0.88,
      "keyword_score": 0.78,
      "domain": "operational"
    }
  ]
}
```

### 3. Get Semantic Index Statistics
**GET** `/api/semantic/stats`

Response:
```json
{
  "vector_store": {
    "available": true,
    "total_entries": 1000,
    "model": "all-MiniLM-L6-v2",
    "embedding_dim": 384,
    "index_size_mb": 3.8
  },
  "whoosh_indexer": {
    "available": true,
    "total_indexed": 1000,
    "index_size_mb": 1.2
  }
}
```

---

## Architecture Overview

### Data Flow: Commitment Ingestion
```
Commitment Created
    ↓
CommitmentStore.store_commitment()
    ├→ Save to JSONL (persistent storage)
    ├→ Index in Whoosh (keyword search)
    └→ Index in FAISS (semantic search)
    ↓
Ready for Hybrid Search Queries
```

### Data Flow: Semantic Search
```
Query: "delivery feature"
    ↓
SemanticRAG.hybrid_search()
    ├→ Vector Search (FAISS L2 distance)
    │   └→ 10 nearest neighbors by embedding similarity
    ├→ Keyword Search (Whoosh full-text)
    │   └→ Matching terms, phrase queries
    └→ Score Fusion (0.6 * vector + 0.4 * keyword)
    ↓
Ranked Results (highest combined_score first)
```

---

## Performance Characteristics

### Embeddings
- **Model**: all-MiniLM-L6-v2
- **Dimensions**: 384
- **Speed**: ~50-100 embeddings/second on CPU
- **Size**: ~22 MB model file

### FAISS Index
- **Metric**: L2 distance (Euclidean)
- **Index Type**: IndexFlatL2 (exact search, no quantization)
- **Memory**: ~1.5 MB per 1000 embeddings
- **Search**: O(n) nearest neighbor search

### Whoosh Index
- **Size**: ~1 MB per 1000 commitments
- **Features**: Full-text search, phrase queries, term queries

---

## Monitoring & Observability

### Key Metrics to Monitor
1. **Vector Index Size**: MB/1000 commitments
2. **Search Latency**: ms per query
3. **Memory Usage**: Vector store RAM consumption
4. **Index Hit Rate**: % of queries returning results
5. **Error Rate**: Failed embedding operations

### Logging
All operations logged via existing logger:
```json
{
  "timestamp": "ISO-8601",
  "event": "semantic_rag_search",
  "status": "success",
  "query": "query text",
  "results": 5
}
```

### Health Check Endpoint
```bash
curl http://localhost:8000/api/health
```

---

## Rollback Plan

If issues occur in pre-prod:

### Quick Rollback (5 min)
```bash
# Stop service
pkill -f "python3 api_server.py"

# Revert to Phase A (semantic disabled)
git checkout HEAD~1
source venv/bin/activate
python3 api_server.py
```

**Impact**: Hybrid search unavailable, keyword search still works

### Full Rollback (10 min)
```bash
# If database corruption suspected
rm -rf memory.json memory/index
git checkout main
python3 api_server.py

# Recreates fresh indexes on startup
```

---

## Scaling Considerations

### Single Node Performance
- 1000 commitments: ~1.5 MB vector index
- 10,000 commitments: ~15 MB vector index
- 100,000 commitments: ~150 MB vector index

### Search Performance (CPU)
- Query latency: 5-50ms depending on index size
- Throughput: 20-100 queries/second

### Storage
- Embeddings: ~1.5 KB per commitment (384 floats)
- Metadata: ~500 B per commitment
- Whoosh index: ~1 KB per commitment
- **Total**: ~3 KB per commitment

---

## Success Criteria

✅ **Pre-Prod Deployment Successful When:**

1. All 116 tests pass
2. Memory service starts without errors
3. Semantic endpoints respond correctly
4. Add commitment endpoint works
5. Search endpoint returns ranked results
6. Statistics endpoint shows non-zero index counts
7. Hybrid search scores between 0-1
8. No error logs for 5 minutes of operation
9. PM can test both keyword and semantic search
10. Performance metrics acceptable (< 100ms search latency)

---

## Support & Debugging

### Common Issues

**Issue**: FAISS module not found
- **Cause**: venv not activated
- **Fix**: `source venv/bin/activate`

**Issue**: Whoosh index lock error
- **Cause**: Multiple processes accessing index
- **Fix**: `rm -rf memory/index/MAIN_*WRITELOCK`

**Issue**: Out of memory
- **Cause**: Large embeddings accumulated
- **Fix**: Clear index with `rm -rf memory/index vector_index` and restart

**Issue**: Slow search results
- **Cause**: Large dataset, consider IndexFlatL2 vs HNSW
- **Fix**: Contact development team for index optimization

---

## Next Steps

### Phase B.2 (Development Environment)
- Implement advanced indexing (HNSW for faster search)
- Add batch embedding operations
- Implement index optimization/pruning
- Add semantic clustering

### Post-Deployment
1. Monitor pre-prod for 24 hours
2. Collect performance baselines
3. Get PM feedback
4. Begin Phase B.2 development
5. Plan Phase C (Cross-modal RAG)

---

**Deployment Ready**: ✅ All systems verified

**Estimated Pre-Prod Runtime**: Ready immediately for testing


