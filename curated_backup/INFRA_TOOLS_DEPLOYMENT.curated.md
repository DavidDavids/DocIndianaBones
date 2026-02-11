<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/infrastructure/INFRA_TOOLS_DEPLOYMENT.md
PROCESSED: 2026-01-17T04:30:18.020130
NOTE: Original source file may no longer exist at this location.
-->

# Infrastructure Tools Deployment - Setup Summary

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.80), security/governance (0.20)

> **TYPE**: detail

# Infrastructure Tools Deployment - Setup Summary

## What Was Created

### Files

**Docker Compose:**
- `compose.infra-tools.yml` - 5 infrastructure services
- Updated `compose.yml` to include `compose.infra-tools.yml`

**Configurations:**
- `HaiberDyn-Authority/infrastructure/prometheus.yml` - Metrics scraping config
- `HaiberDyn-Authority/infrastructure/loki-config.yml` - Log aggregation config
- `HaiberDyn-Authority/infrastructure/INFRA_TOOLS_SETUP.md` - Detailed setup guide

**Build Context:**
- `HaiberDyn-Authority/komodo/Dockerfile` - Komodo CI/CD builder image

### Services

| Service | URL | Port | Data Path | Purpose |
|---------|-----|------|-----------|---------|
| **n8n** | n8n.haiberdyn.local | 7777 | `/mnt/c/HaiberDyn-Local/n8n-data/` | Workflow orchestration |
| **Prometheus** | prometheus.haiberdyn.local | 7777 | `/mnt/c/HaiberDyn-Local/prometheus-data/` | Metrics collection (30d retention) |
| **Loki** | loki.haiberdyn.local | 7777 | `/mnt/c/HaiberDyn-Local/loki-data/` | Log aggregation (90d retention) |
| **Apprise** | apprise.haiberdyn.local | 7777 | `/mnt/c/HaiberDyn-Local/apprise-config/` | Alert routing (Discord, email, SMS) |
| **Komodo** | komodo.haiberdyn.local | 7777 | `/mnt/c/HaiberDyn-Local/komodo-*` | Git-based CI/CD builder |

---

## How It Works

### Full System Start (Main + Infra)
```bash
cd /mnt/c/HaiberDyn-Local/github
docker-compose up -d
```

Starts everything (DNS, Traefik, Substrate services + n8n, Prometheus, Loki, Apprise, Komodo)

### Individual Control

**Start just infra tools:**
```bash
docker-compose -f compose.infra-tools.yml up -d
```

**Restart one service:**
```bash
docker-compose -f compose.infra-tools.yml restart n8n
```

**View logs:**
```bash
docker logs n8n
docker-compose -f compose.infra-tools.yml logs -f prometheus
```

**Stop infra tools (keep main running):**
```bash
docker-compose -f compose.infra-tools.yml down
```

---

## Access

All services accessed via Traefik through port 7777:

```
http://n8n.haiberdyn.local:7777
http://prometheus.haiberdyn.local:7777
http://loki.haiberdyn.local:7777
http://apprise.haiberdyn.local:7777
http://komodo.haiberdyn.local:7777
```

Requires dnsmasq running for DNS resolution (included in main compose.yml)

---

## Metric Collection (Prometheus)

Prometheus scrapes:
- **n8n** - Workflow metrics
- **Loki** - Log ingestion metrics
- **Apprise** - Alert routing metrics
- **Komodo** - CI/CD build metrics
- **Traefik** - Gateway metrics
- **Docker** - Container metrics (if cAdvisor configured)

Query examples:
```promql
# Container memory usage
container_memory_usage_bytes{container_name=~"n8n|prometheus"}

# Request rate to n8n
rate(http_requests_total{handler="n8n"}[5m])
```

---

## Log Collection (Loki)

Loki aggregates logs from services. To add Docker logging driver:

```bash
# Install plugin (one-time)
docker plugin install grafana/loki-docker-driver:latest --alias loki --grant-all-permissions

# Update compose services with logging config:
services:
  my-service:
    logging:
      driver: loki
      options:
        loki-url: "http://localhost:3100/loki/api/v1/push"
```

Then query in Loki: `{container_name="n8n"}`

---

## Alert Routing (Apprise)

Example: n8n sends alerts to Discord

**n8n Webhook (in workflow):**
```bash
POST http://apprise:8000/apprise/notify
Content-Type: application/json

{
  "urls": "discord://your-webhook-url",
  "body": "Agent error: {{error_message}}",
  "title": "HaiberDyn Alert"
}
```

Apprise supports:
- Discord (native)
- Email (SMTP)
- Slack
- Telegram
- SMS (Twilio)
- Mobile push
- 100+ more integrations

---

## Resource Usage (7-8 Days on Laptop)

```
Total RAM:   ~1.0 GB
Total Disk:  ~2.2 GB
CPU Impact:  Light (minimal when idle)
```

Detailed breakdown in `INFRA_TOOLS_SETUP.md`

---

## Next Steps

### Immediate (Optional)
1. Test n8n at http://n8n.haiberdyn.local:7777
2. Create first workflow (test run)
3. View metrics in Prometheus

### When Jetson Available (8 days)
1. Set up Komodo to monitor git repo
2. Configure Prometheus to scrape Jetson
3. Add Jetson logs to Loki
4. Create n8n workflows for multi-instance management

### Future (Production Readiness)
1. Add Docker logging driver to all services
2. Set up Prometheus alerting rules
3. Create Apprise notification config for your Discord
4. Design n8n orchestration workflows

---

## Troubleshooting

**Services won't start:**
```bash
# Check logs
docker-compose -f compose.infra-tools.yml logs

# Verify network exists
docker network ls | grep substrate-network

# If missing, create it
docker network create substrate-network
```

**Can't access via DNS:**
```bash
# Use direct container IP
docker inspect n8n | grep IP

# Or use localhost:7777 (depends on Traefik config)
```

**Prometheus shows "DOWN" for targets:**
```bash
# Check service is running
docker ps | grep -E "n8n|prometheus|loki"

# Test direct connectivity
curl http://n8n:5678/api/v1/metrics
```

---

## Files Summary

```
/mnt/c/HaiberDyn-Local/github/
├── compose.yml (UPDATED - includes infra-tools)
├── compose.infra-tools.yml (NEW)
├── HaiberDyn-Authority/
│   ├── infrastructure/
│   │   ├── prometheus.yml (NEW)
│   │   ├── loki-config.yml (NEW)
│   │   └── INFRA_TOOLS_SETUP.md (NEW)
│   └── komodo/
│       └── Dockerfile (NEW)
└── /mnt/c/HaiberDyn-Local/ (DATA - auto-created)
    ├── n8n-data/
    ├── prometheus-data/
    ├── loki-data/
    ├── apprise-config/
    ├── komodo-config/
    └── komodo-workspace/
```

---

## Start Now

```bash
cd /mnt/c/HaiberDyn-Local/github
docker-compose up -d
```

Check status:
```bash
docker-compose ps
docker-compose -f compose.infra-tools.yml ps
```

Access services at `http://{service-name}.haiberdyn.local:7777`

---

**Setup Date:** December 31, 2025

**Status:** Ready to start

