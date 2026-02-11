<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/infrastructure/INFRA_TOOLS_SETUP.md
PROCESSED: 2026-01-17T16:55:27.558462
NOTE: Original source file may no longer exist at this location.
-->

# HaiberDyn Infrastructure Tools Setup

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.80), memory/requirements (0.20)

> **TYPE**: detail

# HaiberDyn Infrastructure Tools Setup

## Overview

Five infrastructure tools running on your laptop, integrated via Traefik using the `{service}.haiberdyn.local` naming schema.

**Services:**
- **n8n** (n8n.haiberdyn.local:7777) - Workflow orchestration
- **Prometheus** (prometheus.haiberdyn.local:7777) - Metrics collection
- **Loki** (loki.haiberdyn.local:7777) - Log aggregation
- **Apprise** (apprise.haiberdyn.local:7777) - Alert routing
- **Komodo** (komodo.haiberdyn.local:7777) - CI/CD builder

**Port:** All services accessed via Traefik on port 7777 (HTTP) via DNS names

---

## Architecture

```
Your Laptop
├─ compose.yml (main: DNS + Traefik + Substrate)
├─ compose.infra-tools.yml (infrastructure: n8n, Prometheus, Loki, Apprise, Komodo)
└─ /mnt/c/HaiberDyn-Local/
   ├─ n8n-data/ (workflows, credentials)
   ├─ prometheus-data/ (metrics history)
   ├─ loki-data/ (logs)
   ├─ apprise-config/ (notification configs)
   ├─ komodo-config/ (CI/CD config)
   └─ komodo-workspace/ (git repos)

All on: substrate-network (Docker bridge)
Gateway: Traefik (port 7777)
DNS: dnsmasq (wildcard *.haiberdyn.local)
```

---

## Startup Options

### Option 1: Full System (Main + Infra Tools)
```bash
cd /mnt/c/HaiberDyn-Local/github
docker-compose up -d
```

This starts:
- DNS, Traefik, Substrate Memory/Router, Ollama, Vaultwarden
- PLUS n8n, Prometheus, Loki, Apprise, Komodo

### Option 2: Just Infra Tools (Lightweight)
```bash
cd /mnt/c/HaiberDyn-Local/github
docker-compose -f compose.infra-tools.yml up -d
```

Requires substrate-network to already exist. Creates only:
- n8n, Prometheus, Loki, Apprise, Komodo

### Option 3: Individual Service
```bash
# Start just n8n
docker-compose -f compose.infra-tools.yml up -d n8n

# Start just Prometheus
docker-compose -f compose.infra-tools.yml up -d prometheus

# etc.
```

### Option 4: Update One Service
```bash
# Edit compose.infra-tools.yml, then restart just that service
docker-compose -f compose.infra-tools.yml up -d n8n --no-deps
```

---

## Service Details

### n8n (Workflow Orchestration)
**URL:** http://n8n.haiberdyn.local:7777

**First Time:**
1. Open http://n8n.haiberdyn.local:7777
2. Set admin email/password
3. Create workflows

**Data:** `/mnt/c/HaiberDyn-Local/n8n-data/` (SQLite database)

**Use:** Trigger Komodo builds, run scheduled tasks, route to Apprise

---

### Prometheus (Metrics Collection)
**URL:** http://prometheus.haiberdyn.local:7777

**Scrapes:**
- All local services (n8n, Loki, Apprise, Komodo)
- Traefik metrics
- Docker metrics (if cAdvisor running)

**Data:** `/mnt/c/HaiberDyn-Local/prometheus-data/` (30-day retention)

**Query:** Use PromQL to explore metrics, set up alerts in n8n workflows

---

### Loki (Log Aggregation)
**URL:** http://loki.haiberdyn.local:7777

**Logs from:**
- All services via Docker logging driver (configure separately)
- Direct HTTP push from agents

**Data:** `/mnt/c/HaiberDyn-Local/loki-data/` (90-day retention)

**Query:** SQL-style LogQL queries for debugging across services

---

### Apprise (Alert Routing)
**URL:** http://apprise.haiberdyn.local:7777

**API:** POST to `/apprise/notify`

**Example:**
```bash
curl -X POST http://apprise.haiberdyn.local:7777/apprise/notify \
  -H "Content-Type: application/json" \
  -d '{
    "urls": "discord://webhook_url",
    "body": "Alert: CPU > 80%",
    "title": "System Alert"
  }'
```

**Data:** `/mnt/c/HaiberDyn-Local/apprise-config/` (notification configs)

**Use:** n8n webhooks → Apprise → Discord/email/SMS

---

### Komodo (CI/CD Builder)
**URL:** http://komodo.haiberdyn.local:7777

**Function:** Git push → Auto-build Docker images

**Data:**
- Config: `/mnt/c/HaiberDyn-Local/komodo-config/`
- Workspace: `/mnt/c/HaiberDyn-Local/komodo-workspace/`

**Setup:**
1. Clone repo to komodo-workspace
2. Configure git push hooks
3. Komodo auto-builds on push

---

## Common Operations

### View Service Logs
```bash
docker logs n8n                    # n8n logs
docker logs prometheus             # Prometheus logs
docker compose logs -f n8n         # Follow n8n logs
```

### Stop Individual Service
```bash
docker-compose -f compose.infra-tools.yml down n8n
```

### Restart All Infra Tools
```bash
docker-compose -f compose.infra-tools.yml restart
```

### Update Image (e.g., n8n to latest)
```bash
docker-compose -f compose.infra-tools.yml pull n8n
docker-compose -f compose.infra-tools.yml up -d n8n
```

### View Active Services
```bash
docker-compose ps
docker-compose -f compose.infra-tools.yml ps
```

---

## Troubleshooting

### "substrate-network does not exist"
If running `compose.infra-tools.yml` standalone before main compose:
```bash
# Create network manually
docker network create substrate-network

# Then start infra tools
docker-compose -f compose.infra-tools.yml up -d
```

### Service won't start (port already in use)
Change port in compose.infra-tools.yml (but Traefik routes via DNS, not port)

### Can't reach service via DNS (n8n.haiberdyn.local)
1. Ensure dnsmasq is running: `docker ps | grep dns`
2. Set DNS to 127.0.0.1:53 on your laptop
3. Or use direct IP: `docker inspect n8n | grep IP`

### Metrics not appearing in Prometheus
1. Check Prometheus config: `./HaiberDyn-Authority/infrastructure/prometheus.yml`
2. Verify service is reachable: `curl http://n8n:5678/api/v1/metrics`
3. Check Prometheus targets page: http://prometheus.haiberdyn.local:7777/targets

---

## Resource Usage

On your laptop (~7-8 days until Jetson available):

```
Service        | RAM    | Disk   | CPU
───────────────────────────────────────
n8n            | 300MB  | 500MB  | Low
Prometheus     | 300MB  | 1GB    | Low
Loki           | 200MB  | 500MB  | Low
Apprise        | 30MB   | 100MB  | Minimal
Komodo         | 50MB   | 100MB  | On-demand
───────────────────────────────────────
Total          | ~1GB   | 2.2GB  | Light
```

---

## Next: Docker Logging to Loki

To send Docker logs to Loki:

1. **Install Loki Docker Driver:**
```bash
docker plugin install grafana/loki-docker-driver:latest --alias loki --grant-all-permissions
```

2. **Update compose to use it:**
```yaml
services:
  n8n:
    logging:
      driver: loki
      options:
        loki-url: "http://localhost:3100/loki/api/v1/push"
```

3. **Query in Loki UI:**
```
{container_name="n8n"}
```

---

## Migration: From Laptop to Jetson (in ~8 days)

When Jetson is ready:

1. **Keep on Laptop:** Prometheus, Loki, Apprise, n8n (control plane)
2. **Move to Jetson:** Komodo + agent code
3. **Jetson reports back:** Metrics/logs → Prometheus/Loki on laptop

No down time - just reconfigure Prometheus scrape targets.

