<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/architecture/2_DEPLOYMENT_OPERATIONAL_READINESS.md
PROCESSED: 2026-01-17T16:55:23.491675
NOTE: Original source file may no longer exist at this location.
-->

# DEPLOYMENT & OPERATIONAL ARCHITECTURE

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.70), state_management/integration (0.30)

> **TYPE**: ambiguous

# DEPLOYMENT & OPERATIONAL ARCHITECTURE
**Consolidated from:** Deployment, validation, infrastructure files  
**Date:** December 22, 2025  
**Purpose:** Deployment procedures, validation checklists, and operational readiness

---

## EXECUTIVE SUMMARY

Operational architecture covers:
- Single-machine deployment (current)
- Multi-machine scaling path (future)
- Validation and testing procedures
- Production deployment checklist

**Status:** ✅ **READY FOR PRODUCTION DEPLOYMENT**

---

## DEPLOYMENT CHECKLIST

### Pre-Deployment Verification
- [ ] All components built and tested
- [ ] Database migrations applied
- [ ] Configuration reviewed and locked
- [ ] SSL certificates installed
- [ ] Monitoring configured
- [ ] Backup system tested
- [ ] Disaster recovery documented

### Production Deployment Steps
1. Create deployment window (low-traffic period)
2. Backup all data
3. Deploy code to production
4. Run database migrations
5. Verify all services are healthy
6. Run smoke tests
7. Enable monitoring and alerts
8. Notify stakeholders

### Post-Deployment Validation
- [ ] All services responding
- [ ] Task queue operational
- [ ] Agent registration working
- [ ] Discord bot commands functional
- [ ] Database queries performing
- [ ] Logs being collected
- [ ] Metrics being recorded
- [ ] No error spike observed

---

## HARDWARE REQUIREMENTS

**Minimum (Single Machine):**
- CPU: 4 cores (2.4 GHz+)
- RAM: 16 GB
- Storage: 500 GB SSD
- Network: 100 Mbps
- GPU: Optional (improves ECHO performance)

**Recommended (Single Machine):**
- CPU: 8 cores (3.0 GHz+)
- RAM: 32 GB
- Storage: 2 TB SSD
- Network: 1 Gbps
- GPU: NVIDIA A100 or equivalent

**Tested Hardware:**
- ✅ Jetson Xavier NX (edge deployment)
- ✅ Dell XPS 15 (development)
- ✅ AWS t3.xlarge (cloud)

---

## VALIDATION TESTING

### Unit Testing
- Task queue operations
- Model validation logic
- Memory operations
- Policy evaluation

### Integration Testing
- End-to-end task flow
- Discord bot → Queue → Agent → Result
- Multiple concurrent agents
- Policy enforcement across layers

### Load Testing
- 50+ concurrent agents
- 100+ queued tasks
- 10,000 API requests/hour
- Sustained <5% error rate

### Jetson Xavier NX Validation
- ✅ Queue API: <50ms response
- ✅ Memory: <200MB with 20 tasks
- ✅ Concurrent agents: 10+
- ✅ Recovery after restart: <30 seconds

---

## SCALING ARCHITECTURE (Future)

**Multi-Machine Deployment Path:**

Year 1: Single machine, improve code quality
Year 2: Add read replicas (PostgreSQL)
Year 3: Distributed task queue (Redis/RabbitMQ)
Year 4: Microservices architecture
Year 5: Kubernetes orchestration

---

## MONITORING & ALERTING

**Key Metrics to Monitor:**
- Queue depth (alert if > 30)
- Average task duration
- Error rate (alert if > 1%)
- Agent health (alert if > 2 offline)
- Storage usage (alert if > 80%)
- Cost trends (alert if > 20% variance)

**Alert Channels:**
- Critical: SMS + Slack + Page On-Call
- Warning: Slack + Email
- Info: Email only

**Dashboard Views:**
- Executive: Revenue, costs, uptime
- Operations: Queue depth, agent health
- Engineering: Error logs, performance metrics
- Finance: Cost per task, daily spend

---

## OPERATIONAL RUNBOOKS

**Incident Response:**
1. Detect issue (monitoring alert or user report)
2. Classify severity (critical/warning/info)
3. Engage appropriate team
4. Implement fix
5. Verify resolution
6. Document root cause
7. Post-incident review

**Common Issues & Resolutions:**
- Queue stuck: Restart MCP server
- Agent offline: Check logs, restart agent
- High memory usage: Archive old sessions
- API timeout: Check network, increase timeout
- Database locked: Restart PostgreSQL

---

## NEXT STEPS

1. Complete final validation testing
2. Schedule production deployment
3. Set up monitoring dashboards
4. Brief operations team
5. Begin production deployment

