<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/infrastructure/INFRA_TOOLS_CHECKLIST.md
PROCESSED: 2026-01-17T16:55:27.537404
NOTE: Original source file may no longer exist at this location.
-->

# Infrastructure Tools Setup Checklist

> **TAGS**: technical_architecture/implementation (1.00), operations/monitoring (0.80), security/governance (0.20)

> **TYPE**: detail

# Infrastructure Tools Setup Checklist

## Pre-Startup Verification

- [x] compose.infra-tools.yml created
- [x] Data directories created at /mnt/c/HaiberDyn-Local/
- [x] Prometheus config: prometheus.yml
- [x] Loki config: loki-config.yml
- [x] Komodo Dockerfile created
- [x] Main compose.yml validated
- [x] Infra tools compose validated
- [x] Documentation created (SETUP.md, DEPLOYMENT.md, QUICKSTART.md)

## Startup Verification Checklist

### Before Starting Services

- [ ] Ensure main DNS and network setup is ready
  ```bash
  docker network ls | grep substrate-network
  # If missing: docker network create substrate-network
  ```

- [ ] Verify Docker Compose is available
  ```bash
  docker-compose --version
  # Should show v1.29+ (current: 1.29.2)
  ```

- [ ] Check available disk space
  ```bash
  df -h /mnt/c/HaiberDyn-Local/
  # Need ~2-3GB for data
  ```

### Starting Services

**Option A: Full System (Recommended First Time)**
```bash
cd /mnt/c/HaiberDyn-Local/github
docker-compose up -d
```

Monitor startup:
```bash
docker-compose logs -f traefik  # Watch gateway
```

**Option B: Just Infra Tools**
```bash
docker-compose -f compose.infra-tools.yml up -d
```

### Verify All Services Running

```bash
# Check status
docker-compose ps
docker-compose -f compose.infra-tools.yml ps

# All should show "Up (healthy)" or "Up"
# If any are "Exited", check logs:
docker logs <service-name>
```

Expected services:
- [ ] dns (haiberdyn-dns)
- [ ] traefik (haiberdyn-gateway)
- [ ] substrate-memory
- [ ] agent-task-router
- [ ] ollama-orchestrator
- [ ] ollama-embeddings
- [ ] vaultwarden (vault.haiberdyn.local)
- [ ] n8n
- [ ] prometheus
- [ ] loki
- [ ] apprise
- [ ] komodo

### Test DNS Resolution

```bash
# Test from host machine (if DNS configured)
nslookup n8n.haiberdyn.local
# Should resolve to 127.0.0.1 or Docker network IP

# Or test from container
docker exec n8n nslookup prometheus
# Should resolve successfully
```

### Test Service Access

Test each service:

```bash
# n8n
curl -v http://localhost:7777/  # Via Traefik
# OR from container
docker exec traefik curl http://n8n:5678/api/v1/health

# Prometheus
curl http://localhost:7777/  # Via Traefik
docker exec traefik curl http://prometheus:9090/-/healthy

# Loki
docker exec traefik curl http://loki:3100/ready

# Apprise
docker exec traefik curl http://apprise:8000/apprise/version

# Komodo
docker exec traefik curl http://komodo:8080/health
```

### Verify Metrics Collection

```bash
# Check Prometheus targets are scraping
curl http://localhost:7777/api/v1/targets

# Should show status "up" for services (after 1-2 minutes)
# May show "down" initially while services come up
```

### Verify Logging

```bash
# Check Loki is running and ready
curl http://localhost:7777/ready

# Should return 200 OK
```

## Post-Startup Configuration

### n8n Setup

- [ ] Open http://n8n.haiberdyn.local:7777
- [ ] Create admin account (email/password)
- [ ] Navigate to "Credentials" and add:
  - [ ] Discord webhook (if planning alerts)
  - [ ] GitHub token (for Komodo integration, optional)
- [ ] Create first test workflow:
  - [ ] Trigger: Manual
  - [ ] Node: Log message "Test successful"
  - [ ] Save and test

### Prometheus Configuration

- [ ] Verify config loaded: `docker logs prometheus | grep "loaded"`
- [ ] Check targets page: http://prometheus.haiberdyn.local:7777/targets
- [ ] All targets should show "UP" (may take 30-60 seconds)
- [ ] Test query: http://prometheus.haiberdyn.local:7777/api/v1/query?query=up
  - Should show metric data

### Loki Configuration

- [ ] Verify Loki started: `docker logs loki`
- [ ] Test health: `curl http://localhost:7777/ready`
- [ ] Database created: Check `/mnt/c/HaiberDyn-Local/loki-data/` exists

### Apprise Configuration

- [ ] Get Discord webhook URL (from your server)
- [ ] Create config file: `/mnt/c/HaiberDyn-Local/apprise-config/discord.conf`
  ```
  discord://webhook_id/webhook_token
  ```
- [ ] Test:
  ```bash
  curl -X POST http://localhost:7777/apprise/notify \
    -H "Content-Type: application/json" \
    -d '{
      "urls": "discord://webhook_id/webhook_token",
      "body": "Test from Apprise",
      "title": "HaiberDyn Test"
    }'
  ```

### Komodo Configuration

- [ ] Check logs: `docker logs komodo`
- [ ] Health endpoint responds: `curl http://localhost:7777/health`
- [ ] Configure Git repository (when ready)

## Daily Operations Checklist

### Morning Check
- [ ] All services running: `docker-compose ps`
- [ ] No errors in logs: `docker-compose logs --tail=100`
- [ ] Prometheus collecting metrics: Check targets page
- [ ] Disk space available: `df -h /mnt/c/HaiberDyn-Local/`

### Before Major Changes
- [ ] Backup n8n data: `tar czf /backup/n8n-backup-$(date +%Y%m%d).tar.gz /mnt/c/HaiberDyn-Local/n8n-data/`
- [ ] Backup Prometheus data: `tar czf /backup/prometheus-backup-$(date +%Y%m%d).tar.gz /mnt/c/HaiberDyn-Local/prometheus-data/`

### Weekly Maintenance
- [ ] Check disk usage: `du -sh /mnt/c/HaiberDyn-Local/*/`
- [ ] Review logs for warnings: `docker-compose logs --since 7d`
- [ ] Update images: `docker-compose pull && docker-compose up -d`

## Troubleshooting Checklist

### Service Won't Start
- [ ] Check docker logs: `docker logs <service-name>`
- [ ] Check volume mount permissions: `ls -la /mnt/c/HaiberDyn-Local/`
- [ ] Check disk space: `df -h /mnt/c/`
- [ ] Check port conflicts: `netstat -tulpn | grep 7777`

### Can't Access via DNS
- [ ] Verify dnsmasq is running: `docker ps | grep dns`
- [ ] Check DNS config: `cat HaiberDyn/infrastructure/dnsmasq.conf`
- [ ] Manually set DNS to 127.0.0.1:53
- [ ] Test DNS directly: `nslookup n8n.haiberdyn.local 127.0.0.1`

### Prometheus Shows "DOWN"
- [ ] Service might still be starting (wait 30-60 seconds)
- [ ] Check service port is correct in prometheus.yml
- [ ] Test directly: `curl http://n8n:5678/api/v1/health`
- [ ] Check network: `docker network inspect substrate-network`

### Metrics Not Appearing
- [ ] Prometheus target status: http://prometheus.haiberdyn.local:7777/targets
- [ ] Check Prometheus logs: `docker logs prometheus`
- [ ] Wait 2-3 minutes for first scrape
- [ ] Test metric exists: `curl http://prometheus:9090/api/v1/query?query=up`

## Recovery Procedures

### Recover from Service Failure
```bash
# Restart single service
docker-compose -f compose.infra-tools.yml restart n8n

# Restart all infra tools
docker-compose -f compose.infra-tools.yml restart

# Full reset (CAUTION: deletes data!)
docker-compose -f compose.infra-tools.yml down -v
docker-compose -f compose.infra-tools.yml up -d
```

### Recover Data from Backup
```bash
# Stop services
docker-compose down

# Restore backup
tar xzf /backup/n8n-backup-20250101.tar.gz -C /

# Restart
docker-compose up -d
```

### Restore from Clean State
```bash
# Remove all volumes (caution!)
docker-compose -f compose.infra-tools.yml down -v

# Remove old data
rm -rf /mnt/c/HaiberDyn-Local/{n8n,prometheus,loki,apprise,komodo}-*

# Restart
docker-compose -f compose.infra-tools.yml up -d
```

## Completion Status

- [ ] All services started successfully
- [ ] All services pass health checks
- [ ] DNS resolution working
- [ ] Traefik routing working
- [ ] Prometheus collecting metrics
- [ ] Loki receiving logs
- [ ] n8n admin account created
- [ ] Apprise Discord webhook configured
- [ ] All documentation read and understood

## Sign-Off

- [ ] Reviewed entire setup
- [ ] Verified all services running
- [ ] Tested metric collection
- [ ] Tested alert routing
- [ ] Ready for production use

**Setup Date:** ________________

**Verified By:** ________________

---

**Next:** See `INFRA_TOOLS_QUICKSTART.md` for common commands

