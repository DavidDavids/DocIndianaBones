<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/infrastructure/INFRA_TOOLS_QUICKSTART.md
PROCESSED: 2026-01-17T04:30:18.020320
NOTE: Original source file may no longer exist at this location.
-->

# Infrastructure Tools - Quick Start

> **TAGS**: tools/implementation (1.00), operations/deployment (0.80), memory/documentation (0.20)

> **TYPE**: detail

# Infrastructure Tools - Quick Start

## TL;DR

You have 5 infrastructure tools configured and ready to start.

### Start Everything
```bash
cd /mnt/c/HaiberDyn-Local/github
docker-compose up -d
```

### Start Just Infra Tools
```bash
docker-compose -f compose.infra-tools.yml up -d
```

### Access Services
```
http://n8n.haiberdyn.local:7777
http://prometheus.haiberdyn.local:7777
http://loki.haiberdyn.local:7777
http://apprise.haiberdyn.local:7777
http://komodo.haiberdyn.local:7777
```

---

## Common Commands

```bash
# See all running services
docker-compose ps
docker-compose -f compose.infra-tools.yml ps

# View logs
docker logs n8n
docker-compose -f compose.infra-tools.yml logs -f prometheus

# Stop infra (keep main running)
docker-compose -f compose.infra-tools.yml down

# Restart one service
docker-compose -f compose.infra-tools.yml restart n8n

# Update image and restart
docker-compose -f compose.infra-tools.yml pull n8n
docker-compose -f compose.infra-tools.yml up -d n8n

# Stop everything
docker-compose down
```

---

## Services

| Service | Purpose |
|---------|---------|
| **n8n** | Workflow orchestration (trigger builds, run tasks) |
| **Prometheus** | Collect metrics from all services |
| **Loki** | Aggregate logs for debugging |
| **Apprise** | Route alerts to Discord/email/SMS |
| **Komodo** | Auto-build Docker images on git push |

---

## Files Created

```
compose.infra-tools.yml          ← Infra tool definitions
HaiberDyn-Authority/infrastructure/
  ├── prometheus.yml             ← Metrics scraping config
  ├── loki-config.yml            ← Log aggregation config
  └── INFRA_TOOLS_SETUP.md       ← Detailed setup guide
HaiberDyn-Authority/komodo/
  └── Dockerfile                 ← Komodo builder image

INFRA_TOOLS_DEPLOYMENT.md        ← This setup summary
INFRA_TOOLS_QUICKSTART.md        ← Quick reference (you are here)
```

---

## Data Directories (Auto-Created)

```
/mnt/c/HaiberDyn-Local/
├── n8n-data/              ← Workflows, credentials
├── prometheus-data/       ← Metrics (30-day retention)
├── loki-data/             ← Logs (90-day retention)
├── apprise-config/        ← Alert routing config
├── komodo-config/         ← CI/CD settings
└── komodo-workspace/      ← Git repos for building
```

---

## What's Happening When You Start

1. **Traefik** (port 7777) routes traffic to services
2. **DNS** (dnsmasq) resolves `{service}.haiberdyn.local`
3. **n8n** runs workflows and orchestration
4. **Prometheus** scrapes metrics every 15-30 seconds
5. **Loki** receives logs and makes them queryable
6. **Apprise** waits for alerts and routes them
7. **Komodo** watches for git pushes to build images

---

## Next Steps (Optional)

### Day 1-2: Get Familiar
1. Open http://n8n.haiberdyn.local:7777
2. Set admin email/password
3. Create a test workflow (e.g., scheduled task)
4. View metrics in http://prometheus.haiberdyn.local:7777

### Day 3-5: Configure Alerts
1. Set up Discord webhook in Apprise config
2. Create n8n workflow that calls Apprise on error
3. Test alert to Discord

### Day 6-8: Prepare for Jetson
1. Configure Komodo for your agent repository
2. Set up Prometheus to scrape from Jetson (IP:9100)
3. Configure Docker logging driver for Loki
4. Design multi-instance monitoring workflows

### After Jetson Arrives
1. Deploy agents to Jetson
2. Start sending metrics/logs from Jetson to laptop
3. Use n8n to orchestrate across instances
4. Monitor everything from Admin UI

---

## Troubleshooting

**Error: "substrate-network does not exist"**
→ Run `docker-compose up -d` from main compose first

**Can't reach services via DNS**
→ Ensure dnsmasq is running: `docker ps | grep dns`

**Prometheus shows "DOWN" for all targets**
→ Check service logs: `docker logs prometheus`

**n8n won't start**
→ Check logs: `docker logs n8n`
→ Ensure port 7777 is available

---

**Ready to go!** Start with `docker-compose up -d`

For details, see `INFRA_TOOLS_DEPLOYMENT.md` and `HaiberDyn-Authority/infrastructure/INFRA_TOOLS_SETUP.md`

