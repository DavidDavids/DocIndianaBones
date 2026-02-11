<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/DOCKER_DEPLOYMENT_STRATEGY.md
PROCESSED: 2026-01-17T04:30:17.407610
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), security/governance (0.70)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Docker Compose Deployment Strategy

## Overview

Unified compose system with production/development separation using Docker Compose override files.

## Files

- **docker-compose.prod.yml** - Base production configuration (rename from docker-compose.yml)
- **docker-compose.dev.yml** - Development overrides (different ports, live code mounting, debug settings)

## Usage

### Production Deployment

```bash
# Start production stack
docker compose -f docker-compose.prod.yml up -d

# View logs
docker compose -f docker-compose.prod.yml logs -f

# Stop production
docker compose -f docker-compose.prod.yml down
```

**Access:**
- Echo Memory API: http://localhost:9000
- Echo Admin UI: http://localhost:5000
- Data: Persistent in `echo-memory-data` volume
- Backups: Stored in `echo-backups` volume

### Development Environment

```bash
# Start dev stack (overlays dev settings on prod config)
docker compose -f docker-compose.prod.yml -f docker-compose.dev.yml up -d

# Or use the shorthand (set in shell profile):
alias dc-dev='docker compose -f docker-compose.prod.yml -f docker-compose.dev.yml'
dc-dev up -d

# Watch logs with live code changes
dc-dev logs -f echo-memory-dev

# Stop dev
dc-dev down
```

**Access:**
- Echo Memory API: http://localhost:9001 (different port!)
- Echo Admin UI: http://localhost:5001
- Data: Separate `echo-memory-dev-data` volume
- Changes to .py files = instant reload (bind mounted)

### Running Both Simultaneously

Dev and prod can run at the same time without conflicts:

```bash
# Terminal 1: Production (ports 9000, 5000)
docker compose -f docker-compose.prod.yml up -d

# Terminal 2: Development (ports 9001, 5001)
docker compose -f docker-compose.prod.yml -f docker-compose.dev.yml up -d
```

**Use case:** Test new features in dev while prod serves agents

## Key Differences

| Feature | Production | Development |
|---------|-----------|-------------|
| **Ports** | 9000, 5000 | 9001, 5001 |
| **Code** | Baked into image | Bind mounted (live reload) |
| **Data** | `echo-memory-data` | `echo-memory-dev-data` |
| **Restart** | `unless-stopped` | `no` (manual) |
| **Log Level** | INFO | DEBUG |
| **CORS** | Restricted | Permissive (*) |
| **Model** | qwen2.5:7b | qwen2.5:3b |
| **Healthcheck** | 30s interval | 10s interval |

## Migration Plan

### Step 1: Rename Current File (Immediate)

```bash
cd /mnt/c/HaiberDyn-Local/github
mv docker-compose.yml docker-compose.prod.yml
```

### Step 2: Update Existing Scripts/Docs

Replace references:
- `docker compose up` → `docker compose -f docker-compose.prod.yml up`
- Or set default: `export COMPOSE_FILE=docker-compose.prod.yml`

### Step 3: Test Both Environments

```bash
# Test prod
docker compose -f docker-compose.prod.yml up -d
curl http://localhost:9000/api/v1/health
curl http://localhost:5000

# Test dev
docker compose -f docker-compose.prod.yml -f docker-compose.dev.yml up -d
curl http://localhost:9001/api/v1/health
curl http://localhost:5001

# Stop both
docker compose -f docker-compose.prod.yml down
docker compose -f docker-compose.prod.yml -f docker-compose.dev.yml down
```

### Step 4: Clean Up Old Dev Files

```bash
# Remove individual dev compose files (now unified)
rm Echo_Memory/docker-compose.dev.yml
rm Echo_Agent/docker-compose.dev.yml
```

## Shell Aliases (Recommended)

Add to `~/.bashrc` or `~/.zshrc`:

```bash
# Docker Compose shortcuts
alias dc-prod='docker compose -f /mnt/c/HaiberDyn-Local/github/docker-compose.prod.yml'
alias dc-dev='docker compose -f /mnt/c/HaiberDyn-Local/github/docker-compose.prod.yml -f /mnt/c/HaiberDyn-Local/github/docker-compose.dev.yml'

# Quick commands
alias echo-prod-up='dc-prod up -d'
alias echo-prod-down='dc-prod down'
alias echo-prod-logs='dc-prod logs -f'

alias echo-dev-up='dc-dev up -d'
alias echo-dev-down='dc-dev down'
alias echo-dev-logs='dc-dev logs -f'
```

Then:
```bash
echo-prod-up     # Start production
echo-dev-up      # Start development
echo-dev-logs    # Watch dev logs
```

## Environment Variables

Create `.env` file (gitignored) for secrets:

```bash
# .env (production)
ADMIN_PASSWORD=your-secure-password
ADMIN_USERNAME=admin
ADMIN_EMAIL=admin@haiberdyn.com
CORS_ORIGINS=http://localhost:5000,https://your-domain.com
```

Development automatically uses less restrictive settings.

## Data Isolation

Dev and prod have completely separate data:

```bash
# Prod data
docker volume ls | grep echo-memory-data
docker volume ls | grep echo-backups

# Dev data (separate)
docker volume ls | grep echo-memory-dev-data
docker volume ls | grep echo-backups-dev

# Export prod data
docker run --rm -v echo-memory-data:/data -v $(pwd):/backup alpine tar czf /backup/prod-data.tar.gz /data

# Import to dev
docker run --rm -v echo-memory-dev-data:/data -v $(pwd):/backup alpine tar xzf /backup/prod-data.tar.gz -C /
```

## CI/CD Integration

### GitHub Actions Example

```yaml
# .github/workflows/deploy.yml
name: Deploy Echo

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: self-hosted  # Your server
    steps:
      - uses: actions/checkout@v3
      
      - name: Deploy Production
        run: |
          cd /mnt/c/HaiberDyn-Local/github
          git pull
          docker compose -f docker-compose.prod.yml pull
          docker compose -f docker-compose.prod.yml up -d
          docker compose -f docker-compose.prod.yml exec -T echo-memory python -c "import httpx; httpx.get('http://localhost:8000/api/v1/health')"
```

### Rollback Strategy

```bash
# Tag current prod version
docker tag echo-system-echo-memory:latest echo-system-echo-memory:backup-$(date +%Y%m%d)

# Deploy new version
git pull
docker compose -f docker-compose.prod.yml up -d --build

# If issues, rollback
docker compose -f docker-compose.prod.yml down
docker tag echo-system-echo-memory:backup-20251214 echo-system-echo-memory:latest
docker compose -f docker-compose.prod.yml up -d
```

## Monitoring

### Health Checks

```bash
# Production health
curl http://localhost:9000/api/v1/health

# Dev health
curl http://localhost:9001/api/v1/health
```

### Container Status

```bash
# Prod
docker compose -f docker-compose.prod.yml ps

# Dev
docker compose -f docker-compose.prod.yml -f docker-compose.dev.yml ps
```

### Resource Usage

```bash
docker stats echo-memory echo-admin echo-agent echo-scheduler
docker stats echo-memory-dev echo-admin-dev echo-agent-dev echo-scheduler-dev
```

## Best Practices

1. **Always develop in dev environment first**
   - Test features on port 9001/5001
   - Verify with separate dev data
   - Don't touch prod while testing

2. **Prod deployments should be scripted**
   - Use git tags for versions
   - Backup data before major updates
   - Test in dev, deploy to prod

3. **Keep data separate**
   - Dev data is ephemeral (can nuke anytime)
   - Prod data is sacred (always backed up)

4. **Use environment variables for secrets**
   - Never commit .env files
   - Use .env.example for templates

5. **Monitor both environments**
   - Dev for debugging
   - Prod for performance/stability

## Troubleshooting

### Port Conflicts

```bash
# Check what's using ports
lsof -i :9000    # Prod Echo Memory
lsof -i :9001    # Dev Echo Memory
lsof -i :5000    # Prod Admin
lsof -i :5001    # Dev Admin

# Stop conflicting service
docker compose -f docker-compose.prod.yml down
```

### Volume Issues

```bash
# Reset dev data (safe)
docker compose -f docker-compose.prod.yml -f docker-compose.dev.yml down -v

# Reset prod data (DANGEROUS - backup first!)
docker run --rm -v echo-memory-data:/data -v $(pwd):/backup alpine tar czf /backup/prod-backup-$(date +%Y%m%d).tar.gz /data
docker compose -f docker-compose.prod.yml down -v
```

### Network Issues

```bash
# Recreate networks
docker compose -f docker-compose.prod.yml down
docker network prune
docker compose -f docker-compose.prod.yml up -d
```

## Future Enhancements

- **Staging environment**: Add `docker-compose.staging.yml` for pre-prod testing
- **Multi-host deployment**: Use Docker Swarm or Kubernetes
- **Blue-green deployments**: Run two prod versions, switch with load balancer
- **Secrets management**: Integrate with HashiCorp Vault or Docker Secrets

## Summary

✅ **Single source of truth**: `docker-compose.prod.yml` is the base  
✅ **Safe development**: Dev overlay prevents prod interference  
✅ **Easy switching**: Same commands, different flags  
✅ **Data isolation**: Dev and prod never mix  
✅ **Production ready**: Restart policies, health checks, proper networking  
✅ **Developer friendly**: Live code reloading, debug logs, smaller models  

Deploy with confidence! 🚀

## Alignment with Agent_Context
- **Partially Incorporated**: Deployment strategies and operational principles are partially reflected in `Coding_Directives.md`.

