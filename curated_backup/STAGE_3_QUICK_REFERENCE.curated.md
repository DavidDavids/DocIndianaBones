<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/STAGE_3_QUICK_REFERENCE.md
PROCESSED: 2026-01-17T04:30:18.514987
NOTE: Original source file may no longer exist at this location.
-->

# Stage 3 Architectural Decision Quick Reference

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.70), security/requirements (0.30)

> **TYPE**: ambiguous

# Stage 3 Architectural Decision Quick Reference

**Purpose:** Use this checklist when conducting Stage 3 architecture review for any product  
**Status:** Ready for Auxilium Gate 3  
**Last Updated:** December 19, 2025

---

## Quick Checklist (Gate 3 Approval Requires All ✓)

### ✓ A. Architecture Style DECIDED
- [ ] N-tier / Web-Queue-Worker / Microservices / Event-driven / Hybrid
- [ ] **Justification written?** (Why this style fits the domain)

### ✓ B. Compute Services DECIDED
- [ ] Web tier: App Service / Functions / AKS / Containers / VMs / Other?
- [ ] Background/Async: Functions / Service Bus+Worker / Other?
- [ ] Data tier: SQL / NoSQL / Hybrid?
- [ ] **All components assigned?** (No "undecided")

### ✓ C. Architecture Patterns IDENTIFIED
- [ ] 3-5 critical patterns listed (Circuit Breaker, API Gateway, Saga, Cache-Aside, etc.)
- [ ] **Each pattern justified?** (Why critical for this product)

### ✓ D. Data Architecture SPECIFIED
- [ ] Single vs. Polyglot decision made
- [ ] If polyglot: SQL for _____, NoSQL for _____, Cache for _____, Search for _____
- [ ] **Replication/Backup strategy documented?**

### ✓ E. 3rd-Party Tools JUSTIFIED
- [ ] Each external dependency explained: Why this tool?
- [ ] Why not Substrate? Why not build ourselves?
- [ ] **All dependencies mapped?**

### ✓ F. Deployment Topology CHOSEN
- [ ] Cloud-only / On-premises / Hybrid?
- [ ] Single region / Multi-region / Geographic distribution?
- [ ] **Network topology & DR strategy documented?**

### ✓ G. Well-Architected Pillars RANKED
- [ ] Reliability: Priority (1/2/3), Target SLA _____, Recovery strategy _____
- [ ] Security: Priority (1/2/3), Auth _____, Encryption _____
- [ ] Cost: Priority (1/2/3), Budget $_____, Cost drivers _____
- [ ] Operational Excellence: Priority (1/2/3), Metrics _____, Alerting _____
- [ ] Performance: Priority (1/2/3), Latency _____, Throughput _____
- [ ] **Trade-offs explicit?** (Why rank Reliability #1 over Cost, for example)

### ✓ H. Technology Stack CHOSEN
- [ ] Backend language: Python / C# / Go / Other?
- [ ] Frontend: React / Vue / Other?
- [ ] CI/CD: GitHub Actions / Azure Pipelines / Other?
- [ ] Database: SQL Server / PostgreSQL / Cosmos / Other?
- [ ] **Each choice justified?**

### ✓ I. Performance Targets SET
- [ ] Expected load: _____ requests/sec
- [ ] Peak load: _____ concurrent users / events
- [ ] Scaling approach: Vertical / Horizontal / Hybrid?
- [ ] Caching strategy: HTTP / App / Database query?
- [ ] **Bottleneck expectations identified?** (What to optimize first)

### ✓ J. Spikes IDENTIFIED
- [ ] List tools/approaches needing validation: _____
- [ ] For each spike: Time/effort estimate + acceptance criteria
- [ ] **MVP-blocking vs. Phase 2 classification done?**

---

## Azure Decision Trees (for Category Selection)

### Architecture Style → Use When:
- **N-tier:** Traditional business logic, monolithic, low change frequency
- **Web-Queue-Worker:** Simple domain, background processing, variable load
- **Microservices:** Complex domain, frequent updates, multiple teams
- **Event-driven:** Real-time, IoT, streaming data, pub-sub patterns
- **Hybrid:** Multiple styles justified (rare, document the split)

### Compute Service → Choose By:
1. **Do I need full control?** → Virtual Machines (IaaS)
2. **Am I managing infrastructure?** → Too much complexity? → Try managed service
3. **Is this mostly web application?** → Azure App Service (PaaS, easiest)
4. **Are these async/event jobs?** → Azure Functions (FaaS, serverless)
5. **Is this containerized microservice?** → Azure Container Apps (serverless) or AKS (managed Kubernetes)
6. **Is this distributed, stateful logic?** → Azure Service Fabric
7. **Am I batch processing?** → Azure Batch
8. **Can't fit the above?** → Reconsider architecture or document custom approach

### Data Architecture → Choose By:
- **Relational, transactional data (users, orders, settings)?** → SQL (Server, PostgreSQL)
- **Schemaless, high-write-volume (logs, events, snapshots)?** → NoSQL (MongoDB, Cosmos)
- **Frequently read, infrequently updated (prices, cache)?** → Cache layer (Redis)
- **Full-text search needed?** → Search engine (Elasticsearch, Azure AI Search, Whoosh)
- **Event log for audit trail?** → Append-only store (Event Sourcing)
- **All of above?** → Polyglot (design replication strategy)

---

## Common Decision Patterns (Real Examples)

### Pattern: Async Market Data Fetch + User Alerts
- **Style:** Web-Queue-Worker (voice request = web tier, fetch = queue, alert generation = worker)
- **Compute:** App Service (web) + Functions (async fetch) or Service Bus + Worker
- **Pattern:** Event-driven (market update event triggers alerts), Circuit Breaker (external API failures)
- **Data:** SQL (alert definitions), Cosmos (market snapshots), Redis (cache current prices)
- **3rd-party:** Voice API (Twilio), Market data provider, Payments (Stripe)
- **Deployment:** Single region + failover (post-MVP)
- **Pillars:** Reliability #1 (alerts must work), Cost #2 (minimize compute), Perf #3 (latency OK if consistent)

### Pattern: Dashboard for Analytics
- **Style:** N-tier (simple domain, one read path)
- **Compute:** App Service (web tier) + read replicas of database
- **Pattern:** Cache-Aside (dashboard queries cache), Materialized View (pre-computed aggregates)
- **Data:** SQL primary, read replica, Redis cache
- **3rd-party:** APM for dashboards (Application Insights)
- **Deployment:** Single region initially
- **Pillars:** Cost #1 (minimize read load), Performance #2 (dashboard speed), Reliability #3

### Pattern: High-Frequency Trading Engine
- **Style:** Event-driven (every price tick = event)
- **Compute:** Service Fabric or AKS (stateful services for order books, stream processing)
- **Pattern:** Event Sourcing (full audit), CQRS (separate trade submission from reporting)
- **Data:** Event log (primary), Materialized views (current state), Cache (hot data)
- **3rd-party:** Messaging (Azure Service Bus, Kafka), APM (must monitor every ms)
- **Deployment:** Multi-region with geo-replication
- **Pillars:** Reliability #1 (SLA 99.99%), Performance #1 (latency < 100ms), Cost #3

---

## Red Flags (If You See These, Ask Questions)

🚩 **"We'll figure out the architecture during development"**  
→ This is what Stage 4 is for! Stage 3 should lock architecture.

🚩 **"I guess we'll use microservices since everyone does"**  
→ Microservices add complexity; justified only for complex, multi-team domains. Most products start simpler.

🚩 **"We'll optimize later"**  
→ Performance targets must inform architecture. Choosing storage backend after design is expensive rework.

🚩 **"We can scale it if we need to"**  
→ Scaling strategy is architectural. A monolith scales differently than microservices. Plan now.

🚩 **"All pillars are equally important"**  
→ Impossible. Explicit trade-off ranking prevents architecture paralysis. "Reliability > Cost > Performance" is a valid choice.

🚩 **"No spikes needed, we know this will work"**  
→ Risky. If tool performance is unknown or Substrate integration is unclear, a spike now saves weeks later.

---

## Gate 3 Pass Criteria

**ALL of the following must be true:**

✅ Every decision category (A-J) has a documented answer (not "undecided" or blank)  
✅ Each decision has explicit justification  
✅ Spikes identified with time/effort estimates  
✅ Well-Architected pillar trade-offs ranked  
✅ Extension points identified for future refactoring  
✅ Deployment strategy documented (including DR)  
✅ 3rd-party tool choices justified or spike planned  

**If any above is missing:** Stage 3 gets "Revise" → fix gaps → resubmit

---

## Stage 3 Output Checklist

When Gate 3 is approved, you should have:

- [ ] Architecture specification (2-3 pages describing the system)
- [ ] Substrate mapping (what Substrate provides, what product builds)
- [ ] Completed Architectural Decision Checklist (all 10 categories filled)
- [ ] Tool decision matrix + justification
- [ ] Spike plan (time/effort/acceptance criteria for each)
- [ ] Extension point design document
- [ ] Deployment topology diagram (ASCII or image)
- [ ] Well-Architected trade-off summary
- [ ] Performance/scalability targets documented

**These artifacts become input to Stage 4 (Detailed Design & Development Standards)**

---

## How to Use This Reference

1. **Starting Auxilium Gate 3?** → Read this checklist
2. **During architecture review?** → Use categories A-J as gate criteria
3. **Stuck on a decision?** → Check "Common Decision Patterns"
4. **Red flag spotted?** → Probe deeper before approving
5. **Done with Gate 3?** → Use "Output Checklist" to verify completeness

**Version:** 1.0 (December 19, 2025)  
**Referenced framework:** [END_TO_END_PRODUCT_DEVELOPMENT.md](HaiberDyn_Docs/END_TO_END_PRODUCT_DEVELOPMENT.md) Stage 3

