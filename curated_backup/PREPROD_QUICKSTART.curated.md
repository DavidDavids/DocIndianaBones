<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/PREPROD_QUICKSTART.md
PROCESSED: 2026-01-17T04:30:17.440115
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), memory/deployment (0.80), admin/documentation (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Phase B.1 Pre-Prod Quick Start - 5 Minutes to Testing

**Goal**: Get Phase B.1 running for user testing NOW

---

## 1. Start Services (2 minutes)

```bash
cd /mnt/c/HaiberDyn-Local/github

# Start all containers in background
docker-compose -f docker-compose.preprod.yml up -d

# Verify all services healthy
docker-compose -f docker-compose.preprod.yml ps
```

---

## 2. Verify Services Running (1 minute)

```bash
# Memory API (should return 200)
curl -I http://localhost:7701/api/health

# Admin UI (should return 200)
curl -I http://localhost:7702/

# Both working? Proceed!
```

---

## 3. Open Web UI (1 minute)

**Admin Dashboard**: http://localhost:7702
- **Login**: admin / haiberdyn2025
- You're now in the admin interface

**API Docs**: http://localhost:7701/docs
- Interactive API testing if you prefer

---

## 4. Quick Test (1 minute)

### In Admin UI:
1. Click **Agents** tab
2. Click **"Create New Agent"**
3. Enter name: `TestAgent-001`
4. Click **Create**

✅ **Agent created! Ready for memory testing.**

---

## 5. Test Semantic Search (Optional - 2 minutes)

### Add a commitment:
```bash
curl -X POST http://localhost:7701/api/commitments \
  -H "Content-Type: application/json" \
  -d '{
    "statement": "We will deliver the product by March 31st",
    "domain": "delivery",
    "agent_id": "TestAgent-001",
    "status": "active",
    "confidence": 0.95
  }'
```

### Search semantically:
```bash
curl -X POST http://localhost:7701/api/semantic/search \
  -H "Content-Type: application/json" \
  -d '{"query": "delivery deadline"}'
```

✅ **Should find the commitment even though query uses different words!**

---

## That's It! 🎉

You now have:
- ✅ Memory API running (port 7701)
- ✅ Admin Web UI running (port 7702)
- ✅ Agent ready for testing (interactive CLI)
- ✅ Phase B.1 semantic search working

---

## Next: Follow Comprehensive Testing Guide

For full testing steps, features, and verification:

**Read**: `COMPREHENSIVE_USER_TESTING_GUIDE.md`

This includes:
- Store and search commitments
- Test semantic vs keyword
- Test memory persistence
- Bulk load testing
- Natural language Q&A
- Performance metrics

---

## Common Commands

```bash
# View logs
docker-compose -f docker-compose.preprod.yml logs -f haiberdyn-memory

# Stop services
docker-compose -f docker-compose.preprod.yml down

# Restart services
docker-compose -f docker-compose.preprod.yml restart

# Interactive agent shell
docker-compose -f docker-compose.preprod.yml exec haiberdyn-agent python echo.py --interactive

# Check service stats
docker stats haiberdyn-memory haiberdyn-admin
```

---

## That's all! Start testing! 🚀


