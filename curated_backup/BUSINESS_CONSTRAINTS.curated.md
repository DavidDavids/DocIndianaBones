<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/BUSINESS_CONSTRAINTS.md
PROCESSED: 2026-01-17T04:30:17.379983
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), state_management/integration (0.40)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.


<!-- BLOCK_SEPARATOR -->

# BUSINESS_CONSTRAINTS.md
**System of Record for Economic Reality**
**Last Updated:** December 18, 2025
**Owner:** David Davids (Founder)

---

## Financial Reality (Non-Negotiable)

### Current State
- **Funded by:** Personal savings (laid off 2+ years, living on reserves)
- **Monthly burn rate:** Minimal (personal living + basic equipment)
- **Available for tech:** $0 (no funding, no revenue yet)
- **Equipment budget:** Already spent: ~$11.5K (laser cutter + accessories)
- **Cloud budget:** $0/month (cannot afford)
- **Hardware available:** 1 laptop (current development)
- **Jetson AGX:** Arriving soon (already ordered, cost sunk)

### Revenue Strategy
- **Primary:** Laser-cut products (see: `business-plan.md`)
- **Timeline:** 12-18 months to $120K/year revenue ($10K/month)
- **Model:** Made-to-order (zero inventory risk)
- **Margins:** 60-70% gross margin on products
- **Initial focus:** 4 niches (memorial, family signs, cosplay/LARP, metal armor)

### What This Means For Technology

✅ **ALLOWED:**
- Open-source software (zero cost)
- Local-only deployment (no cloud)
- Single-machine development (laptop first)
- Free/cheap tools (SQLite, not Redis)
- Gradual scaling (only pay when revenue supports)

❌ **NOT ALLOWED:**
- Cloud subscriptions (AWS, GCP, Azure)
- Paid software licenses
- External infrastructure
- Anything requiring ongoing $$$ costs
- "Nice to have" overhead

---

## Scaling Path (Enabling Future Growth)

### Phase 1: Single Laptop (Current)
**Timeline:** Now - 3 months
**Infrastructure:** 1 laptop
**Cost:** $0/month
**Agents:** Local Echo + TaskAgents (file-based memory)
**Revenue:** $0 (development phase)

### Phase 2: Jetson AGX (Q1 2026)
**Timeline:** 3-6 months
**Infrastructure:** Jetson AGX (already purchased)
**Cost:** $0/month (amortized over 3 years)
**Agents:** Local orchestrator + specialized agents on Jetson
**Revenue:** $5-15K/month (product sales growing)
**New capability:** Local GPU inference (Ollama qwen/mistral)

### Phase 3: Small VPS (Q2 2026)
**Timeline:** 6-9 months
**Infrastructure:** Jetson + $10-20/month DO droplet (backup/failover)
**Cost:** $10-20/month (~2-3% of revenue)
**Agents:** Distributed (Jetson primary, cloud backup)
**Revenue:** $20-40K/month (scaling products)
**New capability:** Multi-region deployment, cloud failover

### Phase 4: Scaling (Q3+ 2026)
**Timeline:** 9+ months
**Infrastructure:** Jetson + small Kubernetes cluster ($50-100/month)
**Cost:** $50-100/month (~1-2% of revenue)
**Agents:** Horizontally scaled, self-healing
**Revenue:** $80K-120K+/month
**New capability:** Multi-tenant SaaS for agent framework

---

## What This Means RIGHT NOW

### Stack Constraints (Phase 1)
- **Database:** SQLite (file-based, zero external deps)
- **Vector search:** Qdrant (runs locally, no external deps)
- **Memory storage:** JSONL files + in-memory cache (pure Python)
- **Inference:** Ollama local models (qwen, mistral)
- **Orchestration:** Simple Python loops (not K3s, not Docker Swarm)
- **Monitoring:** File-based logs + simple metrics (not Prometheus)
- **API:** FastAPI (already used in Echo, zero new cost)

### What's Blocked Until Revenue
- ❌ Kubernetes deployment
- ❌ Multi-machine coordination
- ❌ Cloud failover
- ❌ Distributed caching
- ❌ Advanced monitoring
- ❌ Load balancing

### What's Enabled RIGHT NOW
- ✅ Local agents (Python processes)
- ✅ File-based memory (SQLite + JSONL)
- ✅ Fast inference (Ollama on laptop)
- ✅ Simple orchestration (single-machine coordinator)
- ✅ HTTP API (FastAPI for control)
- ✅ Testing (pytest on local files)

---

## Decision: Redis is NOT Happening Yet

**Why Redis was proposed:** High-performance caching layer for HOT memory

**Why it's wrong for Phase 1:**
- Requires separate server process (always running)
- Memory overhead (Redis uses 10-20MB minimum)
- One more thing to manage (another startup/failure point)
- $0 budget vs. $5-10/month licensing/hosting
- Laptop can't afford constant background process

**Phase 1 Alternative:** In-memory dict + SQLite for persistence
- Same performance (laptop has plenty of RAM)
- Zero external dependencies
- Simpler deployment
- Cost: $0

**Phase 2 Alternative:** Upgrade to Redis when revenue supports it
- At $5K/month revenue, $10/month Redis is affordable
- Jetson AGX can run Redis locally
- Switches to Qdrant for distributed caching

---

## Implication for Agent Ecosystem

**Current approach (Phase 1):**
- Agents run as Python processes on laptop
- Memory: SQLite (WARM tier) + in-memory dicts (HOT tier)
- Archive: gzip'd JSONL files (COLD tier)
- Coordination: Central orchestrator process
- No external services needed

**Result:** Fully functional agent system on $0/month laptop

---

## Key Principle

**Technology decisions serve the revenue model, not the reverse.**

We're not building a "cloud-native" system first. We're building a "locally-native" system that CAN SCALE to cloud when revenue justifies it.

Every infrastructure decision must be: "Does this enable revenue generation in the next 12 months?"

If not, it's deferred to Phase 2+.

