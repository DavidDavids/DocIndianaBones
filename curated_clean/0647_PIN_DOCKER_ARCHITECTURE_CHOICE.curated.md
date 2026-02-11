<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/planning/PIN_DOCKER_ARCHITECTURE_CHOICE.md
PROCESSED: 2026-01-17T16:55:28.960262
NOTE: Original source file may no longer exist at this location.
-->

# DOCKER FIX STRATEGY: Follow Documented Pattern vs Current Approach

> **TAGS**: operations/deployment (1.00), technical_architecture/integration (0.80), security/testing (0.20)

> **TYPE**: detail

# DOCKER FIX STRATEGY: Follow Documented Pattern vs Current Approach
**Date:** December 20, 2025  
**Status:** Root cause clarified  
**Issue:** Build path mismatch between documented architecture and current implementation

---

## THE PROBLEM

**Documented Architecture** (from DEPLOYMENT.md):
- Run `docker-compose` from `HaiberDyn/Polaris/` directory
- Each service has its own local docker-compose.yml
- Paths are relative to service directory

**Current Implementation** (from new root compose.yml):
- Run `docker-compose` from repository root
- Single compose.yml orchestrates all services (Traefik, Polaris, Substrate, Ollama, etc.)
- Build contexts need to reflect this change

---

## TWO VALID APPROACHES

### Option A: Restore Documented Pattern (Lowest Risk)
**What:** Create HaiberDyn/Polaris/docker-compose.yml as documented  
**How:**  
1. Create docker-compose.yml in HaiberDyn/Polaris/
2. Use local Dockerfiles and relative paths
3. Run from HaiberDyn/Polaris/ directory only
4. Remove root-level Polaris services from root compose.yml
5. Keep root compose.yml for Traefik + Substrate only

**Pros:**
- Follows documented deployment pattern
- Simpler relative paths (no HaiberDyn/ prefix needed)
- Each service can run independently
- Proven to work (DEPLOYMENT.md explicitly tested this)

**Cons:**
- Requires Traefik to run separately
- Multiple docker-compose commands needed

---

### Option B: Fix Root-Level Compose (What We're Trying)
**What:** Make root compose.yml work as unified orchestrator  
**How:**
1. Fix build context paths (partially done)
2. Ensure all relative paths account for root context
3. Use root context for all services uniformly
4. No need for per-service docker-compose files

**Pros:**
- Single `docker-compose up -d` starts everything
- Unified networking/volume management
- Traefik auto-discovery built-in

**Cons:**
- Build context larger (slower transfers)
- More complex path management
- Deviates from documented pattern

---

## RECOMMENDATION: Use Option A (Follow Documentation)

The reason the build is failing is we're trying to do Option B (root orchestration) when the code was written for Option A (per-service composition). Instead of fighting the design, let's follow what was documented:

1. **Create HaiberDyn/Polaris/docker-compose.yml** (from root one)
2. **Strip it down** to just polaris-mcp + polaris-router
3. **Run from HaiberDyn/Polaris/**
4. **Keep Traefik/Substrate in root compose.yml**
5. **Traefik forwards to localhost:8000 for Polaris services** (same machine)

---

## IMMEDIATE ACTION

Instead of debugging Docker build paths, let's:

1. Read the **old HaiberDyn/Polaris/docker-compose.yml** from git history (before deletion)
2. Recreate it as documented
3. Test from Polaris/ directory
4. If that works, integrate with root Traefik

This is the "read the docs" approach - following the documented pattern rather than guessing at path fixes.


