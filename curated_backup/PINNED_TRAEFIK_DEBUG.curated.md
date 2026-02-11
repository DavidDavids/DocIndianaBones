<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/PINNED_TRAEFIK_DEBUG.md
PROCESSED: 2026-01-17T04:30:17.338605
NOTE: Original source file may no longer exist at this location.
-->

# PINNED: Traefik Routing Debug (2025-12-20)

> **TAGS**: operations/implementation (1.00), memory/integration (0.30), polaris/testing (0.20)

> **TYPE**: detail

# PINNED: Traefik Routing Debug (2025-12-20)

**Status:** PAUSED FOR TANGENT EXPLORATION  
**Task:** Complete Polaris MCP + Substrate/Memory accessibility via Traefik  
**When:** Resume immediately after tangent capture  

---

## Current State (PINNED)

**What's Working:**
- ✅ All Docker images build successfully
- ✅ All 7 containers running and healthy
- ✅ Traefik gateway accessible on port 7777
- ✅ DNS entries configured (.haiberdyn.local)
- ✅ Code properly namespaced (HaiberDyn/Substrate, HaiberDyn/Polaris)
- ✅ Compose.yml at root (single source of truth)

**What's Broken (NOW IDENTIFIED):**
- ❌ polaris-mcp: ModuleNotFoundError - Docker build path issue
- ❌ polaris-router: Restarting - blocked by polaris-mcp dependency
- ❌ Traefik: Unhealthy - waiting for backend services to start
- ❌ Health checks timing out - backends not responding

**Root Cause (FOUND):**
Docker build context mismatch in polaris-mcp:
- Build context: `./HaiberDyn` (relative path)
- Container tries import: `from HaiberDyn.Polaris...` (absolute)
- Container sees: `/app/polaris_server/` (no HaiberDyn/ prefix)
- Result: ModuleNotFoundError

**Files to Check:**
- HaiberDyn/infrastructure/traefik.yml (static config)
- HaiberDyn/infrastructure/dynamic/ollama.yml (dynamic config)
- compose.yml (service labels)

---

## Fix Implementation (READY TO EXECUTE)

**Step 1: Fix Docker Build Paths**
- Change compose.yml: context `./HaiberDyn` → `.`
- Update Dockerfile.polaris: Add `HaiberDyn/` prefix to all COPY commands
- Fix api_server.py: Adjust sys.path to `/app`
- Full details: [DOCKER_DEBUG_POLARIS_STARTUP.md](DOCKER_DEBUG_POLARIS_STARTUP.md)

**Step 2: Rebuild & Test**
```bash
docker compose down
docker compose build polaris-mcp --no-cache
docker compose up -d
sleep 5
docker logs polaris-mcp | tail -20
```

**Step 3: Verify All Services Healthy**
```bash
docker ps | grep STATUS   # All should show "healthy"
curl http://localhost:7777/health
```

**Step 4: Test Routing**
```bash
curl http://mcp.haiberdyn.local:7777/health
curl http://memory.haiberdyn.local:7777/health
```
   docker exec haiberdyn-gateway curl http://localhost:2019/api/http/routers
   ```

4. Verify config file was loaded:
   ```bash
   docker logs haiberdyn-gateway | grep "traefik.yml"
   ```

5. Direct service test (bypass Traefik):
   ```bash
   curl -s http://substrate-memory:8000/api/v1/health
   ```

---

## Success Criteria (Resume)

When routing is working:
- ✅ `curl http://memory.haiberdyn.local:7777/api/v1/health` returns 200
- ✅ `curl http://mcp.haiberdyn.local:7777/health` returns 200
- ✅ Traefik dashboard shows all 4 routers
- ✅ Services discoverable via hostname + port 7777

---

**Pin Reason:** Pausing to explore TANGENT_20251220_001 (personality directives). Resuming this immediately after.

**Expected Resume Time:** ~15 minutes after tangent capture complete.

