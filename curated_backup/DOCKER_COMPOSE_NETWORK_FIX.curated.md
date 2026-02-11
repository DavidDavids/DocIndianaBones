<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/infrastructure/DOCKER_COMPOSE_NETWORK_FIX.md
PROCESSED: 2026-01-17T04:30:18.019536
NOTE: Original source file may no longer exist at this location.
-->

# Docker Compose Multi-Network Bug Fix

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), tools/documentation (0.20)

> **TYPE**: detail

# Docker Compose Multi-Network Bug Fix

## Status: January 2, 2026

### Issue
Docker Compose v5.0.0 and v5.0.1 have a bug where services specified with multiple networks in the compose file don't properly connect to all networks on startup.

**Affected Versions:**
- Docker Compose v5.0.0
- Docker Compose v5.0.1

**Symptom:**
When a service specifies multiple networks in `compose.yml`:
```yaml
services:
  traefik:
    networks:
      github_substrate-network:
      substrate-network:
```

The container is only connected to the first network, not the second one.

### Current Status

✅ **Docker Updated**: Both Docker and Docker Compose have been updated to latest versions
- Docker: 28.2.2 → Latest (28.2.2, no newer version available)
- Docker Compose: v5.0.0 → v5.0.1 (Latest)

⚠️ **Bug Still Exists**: Docker Compose v5.0.1 still exhibits the multi-network connection bug

### Network Architecture

**Key Design Constraints:**
- `github_substrate-network`: External network with static DNS IP (172.18.0.254) for Windows host DNS resolution
  - Used by: DNS service (dnsmasq), Traefik
  - Purpose: Bridge Windows DNS environment to Docker services
  - Marked as `external: true` because it must persist outside compose lifecycle
  - Marked as `attachable: true` to support static IP assignment

- `substrate-network`: Internal network for service-to-service communication
  - Uses default bridge driver (no explicit driver specification needed)
  - Marked as `attachable: true` for manual network joins and workaround script compatibility
  - Used by: Traefik, substrate-memory, ollama, agent-task-router, vaultwarden
  - Provides service discovery by hostname

**Why Traefik needs both networks:**
1. Receives traffic from Windows host via `github_substrate-network`
2. Resolves `*.haiberdyn.local` via DNS on `github_substrate-network`
3. Routes requests to internal services via `substrate-network`

### Workaround Solution

We've implemented an automated workaround:

#### Option 1: Use the Startup Script (Recommended)
```bash
./scripts/start-stack.sh
```

This script:
1. Starts all Docker Compose services
2. Waits for services to stabilize
3. Automatically applies the multi-network fix
4. Validates system health (DIB UI accessibility)

#### Option 2: Manual Fix
If services are already running:
```bash
./scripts/docker-compose-network-fix.sh
```

This script ensures Traefik (haiberdyn-gateway) is connected to both networks using `docker network connect`

### How It Works

The fix script uses Docker's native `docker network connect` command to attach the Traefik container to the `substrate-network` after compose has started the services.

**Before fix:**
```
haiberdyn-gateway ──→ github_substrate-network
                  ✗ (not connected to substrate-network)
```

**After fix:**
```
haiberdyn-gateway ──→ github_substrate-network
                 ──→ substrate-network
```

### Verification

To verify Traefik is properly connected to both networks:
```bash
docker network inspect substrate-network | grep -A 5 "haiberdyn-gateway"
docker network inspect github_substrate-network | grep -A 5 "haiberdyn-gateway"
```

Both commands should show the traefik container connected.

### Testing Routing

Once the network fix is applied:
```bash
curl -H "Host: dib.haiberdyn.local" http://localhost
```

Expected response: HTTP redirect to `/setup/source` (DIB UI's setup page)

### Awaiting Upstream Fix

Docker has been notified of this multi-network connection bug. We're monitoring the [docker/compose](https://github.com/docker/compose) repository for a fix in future versions.

**Tracking Issues:**
- Docker Compose networking issues: https://github.com/docker/compose/issues

### Conclusion

The system is **fully functional** with this workaround in place. The automated scripts ensure the multi-network connection is established on every startup without manual intervention.

This is a temporary workaround until Docker Compose fixes the underlying bug in a future release.

