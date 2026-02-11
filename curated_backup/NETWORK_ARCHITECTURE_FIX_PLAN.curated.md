<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/research/NETWORK_ARCHITECTURE_FIX_PLAN.md
PROCESSED: 2026-01-17T04:30:18.023919
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.70), security/architecture (0.30)

> **TYPE**: ambiguous

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Network Architecture Fix Plan
**Date**: January 2, 2026  
**Status**: DETAILED REFERENCE FOR INFRASTRUCTURE NETWORK FIXES  
**Scope**: Restore correct Docker network architecture across HaiberDyn stack

---

## Overview

This document provides detailed line-by-line implementation instructions for fixing network configuration across compose files. Complete before deploying any services.

---

## Problem Statement

Network configuration across compose files is incorrect, preventing proper Traefik routing and service discovery. The architecture should be:
- **One Internal Network** (`substrate-network`): All services (Ollama, Memory, DocIndianaBones, tools)
- **One External Network** (`github_substrate-network`): ONLY Traefik + DNS (gateway entry point)
- **Traefik** reverse-proxies from external to internal network via docker socket
- **Browser-facing services** exposed via Traefik with subdomain URLs: `dib.haiberdyn.local`, `n8n.haiberdyn.local`, etc.

## Current State (BROKEN)

### compose.yml
```yaml
networks:
  substrate-network:
    driver: bridge  # Internal ✓
  github_substrate-network:
    external: true  # External ✓

services:
  dns:
    networks:
      github_substrate-network:  # ✓ Correct
        ipv4_address: 172.18.0.254
  
  traefik:
    networks:
      - substrate-network  # ✗ WRONG - should be github_substrate-network
```

### compose.infra-tools.yml
```yaml
networks:
  substrate-network:
    external: true  # ✓ Correct
  github_substrate-network:
    external: true  # ✗ Should NOT be defined here

services:
  n8n:
    networks:
      - substrate-network        # ✓ Correct
      - github_substrate-network # ✗ WRONG - should NOT be on external network
    labels:
      - "traefik.docker.network=github_substrate-network"  # ✗ Unnecessary
```

### compose.docindianabones.yml
```yaml
networks:
  substrate-network:
    external: true
    name: github_substrate-network  # ✗ WRONG - wrong name, should be substrate-network
```

## Correct Architecture (TARGET)

### compose.yml
```yaml
networks:
  substrate-network:
    driver: bridge
    external: false  # Created by main compose
  github_substrate-network:
    external: true

services:
  dns:
    networks:
      github_substrate-network:  # External entry point
        ipv4_address: 172.18.0.254
  
  traefik:
    networks:
      - github_substrate-network  # External network (entry point)
    # Does NOT connect to substrate-network
```

### compose.infra-tools.yml
```yaml
networks:
  substrate-network:
    external: true  # Reference main compose's internal network

services:
  n8n:
    networks:
      - substrate-network  # ONLY internal network
    # Remove traefik.docker.network label
```

### compose.docindianabones.yml
```yaml
networks:
  substrate-network:
    external: true
```

## Files to Modify

### 1. compose.yml

**Change 1: Move Traefik to github_substrate-network**

Find line with `traefik:` service and its networks section. Change from:
```yaml
  traefik:
    ...
    networks:
      - substrate-network
```

To:
```yaml
  traefik:
    ...
    networks:
      - github_substrate-network
```

**Change 2: Ensure all other services are on substrate-network**

Services: substrate-memory, agent-task-router, ollama-orchestrator, ollama-embeddings, etc.
- All should have `networks: [substrate-network]` or `networks: - substrate-network`
- None should reference github_substrate-network

### 2. compose.infra-tools.yml

**Change 1: Remove github_substrate-network from networks block**

Change from:
```yaml
networks:
  substrate-network:
    external: true
  github_substrate-network:
    name: github_substrate-network
    external: true
```

To:
```yaml
networks:
  substrate-network:
    external: true
```

**Change 2: Remove all services from github_substrate-network**

For EACH service (n8n, prometheus, loki, apprise, komodo):

Find:
```yaml
    networks:
      - substrate-network
      - github_substrate-network
```

Change to:
```yaml
    networks:
      - substrate-network
```

**Change 3: Remove traefik.docker.network labels from ALL services**

Remove from all service labels:
```yaml
      - "traefik.docker.network=github_substrate-network"
```

### 3. compose.docindianabones.yml

**Change 1: Fix network definition**

Change from:
```yaml
networks:
  substrate-network:
    external: true
    name: github_substrate-network
```

To:
```yaml
networks:
  substrate-network:
    external: true
```

**Change 2: Add Traefik route labels to reviewer-ui**

DocIndianaBones UI needs to be accessible via Traefik at `dib.haiberdyn.local` (not port-specific).

Add labels to reviewer-ui service:
```yaml
services:
  reviewer-ui:
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.dib.rule=Host(`dib.haiberdyn.local`)"
      - "traefik.http.services.dib.loadbalancer.server.port=5000"
```

**Change 3: Verify reviewer-ui volumes include /mnt/c mount**

Ensure reviewer-ui service has:
```yaml
volumes:
  - /mnt/c:/mnt/c:ro
```
This allows UI to access source documents for preview.
```yaml
    volumes:
      - /home/ddavids/docindianabones-output:/work
      - ./src:/app/src:ro
      - /mnt/c/HaiberDyn-Local/github:/github:ro
```

## Implementation Sequence

1. **Backup all files**
   ```bash
   cp compose.yml compose.yml.backup
   cp compose.infra-tools.yml compose.infra-tools.yml.backup
   cp HaiberDyn-Authority/DocIndianaBones/compose.docindianabones.yml HaiberDyn-Authority/DocIndianaBones/compose.docindianabones.yml.backup
   ```

2. **Stop all services**
   ```bash
   docker compose down
   docker compose -f compose.infra-tools.yml down
   docker compose -f HaiberDyn-Authority/DocIndianaBones/compose.docindianabones.yml down
   ```

3. **Apply fixes to all three files** (see File Changes section above)

4. **Restart services in order**
   ```bash
   # Main stack (Traefik, DNS, Ollama, Memory, etc.)
   docker compose up -d
   
   # Infrastructure tools (n8n, Prometheus, Loki, etc.)
   docker compose -f compose.infra-tools.yml up -d
   
   # DocIndianaBones (Reviewer UI + Pipeline)
   docker compose -f HaiberDyn-Authority/DocIndianaBones/compose.docindianabones.yml --profile review up -d
   ```

5. **Verify network configuration**
   ```bash
   docker network ls
   docker network inspect substrate-network
   docker network inspect github_substrate-network
   ```

## Expected Results

### Networks

`docker network ls` should show:
- `github_substrate-network` (used by Traefik and DNS)
- `substrate-network` (used by all services)

`docker network inspect substrate-network` should include:
- ollama-orchestrator
- ollama-embeddings
- substrate-memory
- agent-task-router
- n8n
- prometheus
- loki
- apprise
- komodo
- docindianabones
- docindianabones-reviewer
- dnsmasq
- **NOT** traefik

`docker network inspect github_substrate-network` should include:
- haiberdyn-dns
- haiberdyn-gateway (traefik)
- **NOTHING ELSE**

### URL Access

**From Windows browser:**
```
http://dib.haiberdyn.local
↓
Windows hosts: haiberdyn.local = 127.0.0.1 (DNS server IP)
↓
DNS resolves *.haiberdyn.local → 127.0.0.1
↓
Traefik (listening on port 80, external network)
↓
Reverse-proxy to reviewer-ui:5000 (on substrate-network via docker socket)
```

**All browser-accessible services via Traefik:**
- `http://dib.haiberdyn.local` → DocIndianaBones UI
- `http://traefik.haiberdyn.local` → Traefik dashboard
- `http://n8n.haiberdyn.local` → n8n workflow automation
- `http://prometheus.haiberdyn.local` → Prometheus metrics
- `http://loki.haiberdyn.local` → Loki logs
- `http://apprise.haiberdyn.local` → Apprise notifications

**From container (internal):**
```
Service A → Service B (same network)
Auto-discovery via Docker embedded DNS
No Traefik needed
```

### DocIndianaBones Functionality

- Review UI accessible at `http://dib.haiberdyn.local`
- Pipeline starts from UI
- Pipeline finds source documents at `/mnt/c` (mounted from host)
- Ollama calls reach `http://ollama-orchestrator:11434` successfully
- Archeologist stage uses `/api/generate` endpoint
- Classification completes without 404 errors

## Rollback Procedure

If something goes wrong:

```bash
docker compose down
docker compose -f compose.infra-tools.yml down
docker compose -f HaiberDyn-Authority/DocIndianaBones/compose.docindianabones.yml down
docker network prune -f

cp compose.yml.backup compose.yml
cp compose.infra-tools.yml.backup compose.infra-tools.yml
cp HaiberDyn-Authority/DocIndianaBones/compose.docindianabones.yml.backup HaiberDyn-Authority/DocIndianaBones/compose.docindianabones.yml

docker compose up -d
```

## Notes

- Traefik runs on `github_substrate-network` but can still reach services on `substrate-network` because it has access to `/var/run/docker.sock`
- DNS must be on external network with fixed IP (172.18.0.254) for proper resolution
- Services don't need Traefik labels to exist - labels just tell Traefik how to route to them
- Windows needs `/etc/hosts` entries (handled via setup-local-dns.sh, but for Windows use `C:\Windows\System32\drivers\etc\hosts`)

