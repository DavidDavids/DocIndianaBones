<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/echo/deployment/DEPLOYMENT_STRATEGY.md
PROCESSED: 2026-01-17T04:30:18.492118
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/deployment (1.00), technical_architecture/architecture (0.70), security/implementation (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# HaiberDyn Deployment Strategy

**Effective Date**: 2025-12-18
**Strategy**: Parallel Dev/Pre-Prod with Versioning & Tagging

---

## Overview

HaiberDyn uses a **clear separation** between pre-production (stable testing) and development (next features) environments:

```
┌─────────────────────────────────────────────────────────────┐
│ Production → Pre-Production (Stable Testing)                │
│                                                             │
│ docker-compose.prod.yml (ports 7700-7709)                  │
│   - haiberdyn-memory-prod (7701)                           │
│   - haiberdyn-admin-prod (7702)                            │
│   - haiberdyn-agent-prod (interactive)                     │
│                                                             │
│ PHASE B.1 STABLE (User Testing Phase)                      │
│ Version: 1.1-pre-prod (tagged in git)                      │
└─────────────────────────────────────────────────────────────┘
                          ↕️ (when ready)
┌─────────────────────────────────────────────────────────────┐
│ Development → Next Phase Enhancements                       │
│                                                             │
│ docker-compose.dev.yml (ports 7710-7719)                   │
│   - haiberdyn-memory-dev (7711)                            │
│   - haiberdyn-admin-dev (7712)                             │
│   - haiberdyn-agent-dev (interactive)                      │
│                                                             │
│ PHASE B.2 IN PROGRESS (Advanced Indexing, Batch Ops)      │
│ Version: 1.2-dev (main branch, feature branch for B.2)    │
└─────────────────────────────────────────────────────────────┘

Cycle: Dev → Test → Pre-Prod → User Testing → Repeat
```

---

## Versioning Scheme

### Version Format: `MAJOR.MINOR-ENVIRONMENT`

**Examples**:
- `1.1-pre-prod` - Phase B.1 ready for user testing (current)
- `1.2-dev` - Phase B.2 development (next phase)
- `1.2-pre-prod` - Phase B.2 ready for user testing
- `2.0-prod` - Production release (future)

### Version Components

| Component | Meaning | Example |
|-----------|---------|---------|
| MAJOR | Phase (B.1, B.2, etc) | 1, 2, 3 |
| MINOR | Sub-release | 0, 1, 2 |
| ENV | Environment | pre-prod, dev, prod |

---

## Docker Compose Files

### Production Environment: `docker-compose.prod.yml`

**Purpose**: Stable testing environment for user acceptance testing

**Container Naming**: `*-prod`
**Ports**: 7700-7709
  - Memory API: 7701
  - Admin UI: 7702

**Volumes**: Named with `-prod` suffix (isolated data)

**Configuration**:
- Production Flask mode
- Higher resource limits
- Restart on failure
- Proper logging

**Launch**:
```bash
docker-compose -f docker-compose.prod.yml up -d
```

**Metrics**:
- Stable for user testing
- No experimental features
- All tests passing
- Ready for PM/QA

### Development Environment: `docker-compose.dev.yml`

**Purpose**: Next phase development with experimental features

**Container Naming**: `*-dev`
**Ports**: 7710-7719
  - Memory API: 7711
  - Admin UI: 7712

**Volumes**: Named with `-dev` suffix (isolated data)

**Configuration**:
- Development Flask mode
- DEBUG logging enabled
- Experimental features enabled (e.g., HNSW indexing)
- Lower resource limits OK

**Launch**:
```bash
docker-compose -f docker-compose.dev.yml up -d
```

**Metrics**:
- Development in progress
- Experimental features active
- May have bugs/instability
- Developer testing only

### Legacy/Removed: `docker-compose.preprod.yml`

**Status**: DEPRECATED - Use `docker-compose.prod.yml` instead

---

## Workflow: Development Cycle

### Phase 1: Development (Weeks 1-2)

```bash
# 1. Pull latest code
git checkout main
git pull

# 2. Create feature branch for Phase B.2
git checkout -b feature/phase-b2-hnsw-indexing

# 3. Start dev environment
docker-compose -f docker-compose.dev.yml up -d

# 4. Develop and test new features
# - HNSW indexing (10x faster search)
# - Batch operations
# - Index optimization

# 5. Run local tests
cd HaiberDyn/Substrate/Memory
source venv/bin/activate
pytest tests/ -v

# 6. Commit regularly
git add .
git commit -m "feat: HNSW indexing support"
```

### Phase 2: Feature Complete (Day 1)

```bash
# 1. All tests passing locally
pytest tests/ -v  # All pass ✓

# 2. Run dev deployment test
curl http://localhost:7711/api/health  # ✓

# 3. Manual testing on dev
# - Create agents
# - Store commitments
# - Test new HNSW features
# - Performance benchmarks

# 4. Update version number
# Edit files: Dockerfile, __init__.py, docs, etc.
# Change: 1.1 → 1.2

# 5. Merge to main
git checkout main
git merge feature/phase-b2-hnsw-indexing
```

### Phase 3: Pre-Prod Deployment (Day 2)

```bash
# 1. Tag as pre-prod release
git tag -a v1.2-pre-prod -m "Phase B.2: HNSW Indexing"
git push origin v1.2-pre-prod

# 2. Rebuild pre-prod containers (forces rebuild)
docker-compose -f docker-compose.prod.yml build --no-cache

# 3. Stop old pre-prod (if running)
docker-compose -f docker-compose.prod.yml down

# 4. Start fresh pre-prod
docker-compose -f docker-compose.prod.yml up -d

# 5. Verify health
curl http://localhost:7701/api/health
curl http://localhost:7702/

# 6. Notify PM: Ready for testing
```

### Phase 4: User Testing in Pre-Prod (Days 3-5)

```bash
# PM runs comprehensive testing
# Follow COMPREHENSIVE_USER_TESTING_GUIDE.md

# Issues found:
# - Record in issue tracker
# - Create bug-fix branch from main
# - Deploy fix to dev first
# - Test fix in dev
# - Merge to main
# - Redeploy pre-prod

git tag -a v1.2-pre-prod-hotfix-1 -m "Fix: Search latency"
docker-compose -f docker-compose.prod.yml build --no-cache
docker-compose -f docker-compose.prod.yml down
docker-compose -f docker-compose.prod.yml up -d
```

### Phase 5: Ready for Production

```bash
# When stable in pre-prod for 5+ days:
# Tag as release candidate

git tag -a v1.2-rc1 -m "Phase B.2 Ready"
git push origin v1.2-rc1

# Update docs
# Create release notes
# Mark as RELEASE_CANDIDATE in git

# Later: When approved for production
git tag -a v2.0-prod -m "Production Release"
```

---

## Deployment Commands Reference

### Start Pre-Prod (Production Environment)
```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Start Development
```bash
docker-compose -f docker-compose.dev.yml up -d
```

### Run Both in Parallel (Dev & Pre-Prod)
```bash
# Terminal 1: Pre-prod (stable)
docker-compose -f docker-compose.prod.yml up -d

# Terminal 2: Dev (experimental)
docker-compose -f docker-compose.dev.yml up -d

# Both run independently with separate ports, volumes, networks
```

### Stop Pre-Prod
```bash
docker-compose -f docker-compose.prod.yml down
```

### Stop Development
```bash
docker-compose -f docker-compose.dev.yml down
```

### View Pre-Prod Logs
```bash
docker-compose -f docker-compose.prod.yml logs -f haiberdyn-memory-prod
```

### View Dev Logs
```bash
docker-compose -f docker-compose.dev.yml logs -f haiberdyn-memory-dev
```

### Restart Pre-Prod Service
```bash
docker-compose -f docker-compose.prod.yml restart haiberdyn-memory-prod
```

### Rebuild Pre-Prod (Force fresh build)
```bash
docker-compose -f docker-compose.prod.yml build --no-cache
docker-compose -f docker-compose.prod.yml down
docker-compose -f docker-compose.prod.yml up -d
```

### Rebuild Dev (Force fresh build)
```bash
docker-compose -f docker-compose.dev.yml build --no-cache
docker-compose -f docker-compose.dev.yml down
docker-compose -f docker-compose.dev.yml up -d
```

---

## Port Allocation

### Pre-Production (Prod): 7700-7709
- 7701: Memory API
- 7702: Admin UI
- (others reserved for future services)

### Development: 7710-7719
- 7711: Memory API
- 7712: Admin UI
- (others reserved for future services)

### External (Not managed by docker-compose)
- 11434: OLLAMA (LLM engine)
- 3000: Open WebUI (if running)
- 5000: Old admin UI (DEPRECATED)

---

## Data Isolation

### Production Data: `/var/lib/haiberdyn/prod/`
```
volumes:
  - haiberdyn-memory-data-prod
  - haiberdyn-memory-index-prod
  - haiberdyn-memory-vectors-prod
  - haiberdyn-agent-data-prod
```

### Development Data: `/var/lib/haiberdyn/dev/`
```
volumes:
  - haiberdyn-memory-data-dev
  - haiberdyn-memory-index-dev
  - haiberdyn-memory-vectors-dev
  - haiberdyn-agent-data-dev
```

**Important**: Each environment has completely isolated data. Resetting dev doesn't affect prod.

---

## Git Tags & Releases

### Tag Convention

```bash
# Development versions (on main branch)
v1.2-dev          # Active development

# Pre-production versions (stable for testing)
v1.2-pre-prod     # Ready for user testing
v1.2-pre-prod-hf1 # Hotfix 1
v1.2-pre-prod-hf2 # Hotfix 2

# Release candidates
v1.2-rc1          # Release Candidate 1
v1.2-rc2          # Release Candidate 2

# Production releases
v2.0-prod         # Production release
v2.1-prod         # Next production release
```

### Tagging Commands

```bash
# Tag current commit as pre-prod
git tag -a v1.2-pre-prod -m "Phase B.2: HNSW Indexing, Batch Operations"
git push origin v1.2-pre-prod

# Tag for hotfix
git tag -a v1.2-pre-prod-hf1 -m "Fix: Search latency issue"
git push origin v1.2-pre-prod-hf1

# Tag as release candidate
git tag -a v1.2-rc1 -m "Phase B.2 - Ready for production review"
git push origin v1.2-rc1

# List all tags
git tag -l

# Show specific tag
git show v1.2-pre-prod
```

---

## Checklist: Phase Transition

### Before Moving Code to Pre-Prod

- [ ] All tests passing locally: `pytest tests/ -v`
- [ ] Code reviewed and approved
- [ ] Version numbers updated (files + tags)
- [ ] Documentation updated
- [ ] Changelog entry created
- [ ] Dev deployment verified: `curl http://localhost:7711/api/health`
- [ ] No breaking changes to existing APIs
- [ ] Performance metrics acceptable
- [ ] Security review completed

### Before Declaring Pre-Prod Ready for PM Testing

- [ ] Pre-prod deployment successful
- [ ] All health checks passing: `curl http://localhost:7701/api/health`
- [ ] Admin UI accessible: `curl http://localhost:7702/`
- [ ] Agent interactive: `docker exec haiberdyn-agent-prod bash`
- [ ] Sample data loaded and searchable
- [ ] Performance benchmarks recorded
- [ ] Logging working correctly
- [ ] No errors in logs
- [ ] PM notified and testing guide shared

### Before Moving Pre-Prod to Production

- [ ] Stable in pre-prod for 5+ days
- [ ] Zero critical issues
- [ ] All known issues documented
- [ ] PM sign-off and testing complete
- [ ] Performance metrics acceptable
- [ ] Backup/restore procedures verified
- [ ] Monitoring and alerting configured
- [ ] Runbook created
- [ ] Rollback plan documented

---

## Troubleshooting: Deployment Issues

### Both environments won't start simultaneously

**Check**: Networks must have different subnets
```yaml
# Pre-prod: 172.28.0.0/16
# Dev: 172.29.0.0/16
```

### Ports in use

```bash
# Find what's using port 7701
lsof -i :7701

# Kill conflicting container
docker ps | grep haiberdyn
docker kill <container-id>
```

### Data persistence issues

```bash
# Pre-prod data persists across restarts
docker-compose -f docker-compose.prod.yml down
docker-compose -f docker-compose.prod.yml up -d
# Data is still there ✓

# To reset pre-prod data
docker-compose -f docker-compose.prod.yml down -v  # -v removes volumes
docker-compose -f docker-compose.prod.yml up -d    # Fresh start
```

### Network communication issues

```bash
# Check if containers can communicate
docker exec haiberdyn-memory-prod curl http://haiberdyn-admin-prod:5000/

# Check network
docker network inspect haiberdyn-network-prod
```

---

## Summary

**The new deployment model enables**:
- ✅ Stable pre-prod for user testing (Phase B.1)
- ✅ Parallel development for next features (Phase B.2 in dev)
- ✅ Clear version tracking and releases
- ✅ No interference between environments
- ✅ Data isolation per environment
- ✅ Reproducible deployments
- ✅ Easy rollback if needed

**Workflow**: Dev (7711/7712) → Pre-Prod (7701/7702) → Production → Repeat

---


