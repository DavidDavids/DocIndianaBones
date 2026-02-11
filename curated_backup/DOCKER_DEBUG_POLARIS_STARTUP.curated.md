<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/Root docs consolidated/DOCKER_DEBUG_POLARIS_STARTUP.md
PROCESSED: 2026-01-17T04:30:18.509426
NOTE: Original source file may no longer exist at this location.
-->

# DOCKER DEBUG: Polaris Container Startup Failure

> **TAGS**: operations/implementation (1.00), memory/requirements (0.80), security/testing (0.20)

> **TYPE**: detail

# DOCKER DEBUG: Polaris Container Startup Failure
**Date:** December 20, 2025  
**Status:** Root Cause Identified  
**Issue:** Polaris MCP container cannot start - PYTHONPATH ModuleNotFoundError

---

## ROOT CAUSE

### The Problem
```
Error: ModuleNotFoundError: No module named 'HaiberDyn'
```

**Why it happens:**
The Dockerfile.polaris has **path mismatch** between build context and COPY commands.

### Build Context
```yaml
# compose.yml
polaris-mcp:
  build:
    context: ./HaiberDyn          # ← Context is HaiberDyn/
    dockerfile: Polaris/Dockerfile.polaris
```

### Dockerfile Paths (WRONG)
```dockerfile
COPY Polaris/requirements.txt .           # ✗ Looks for ./HaiberDyn/Polaris/ → WORKS
COPY Polaris/polaris_server/ ...          # ✗ Looks for ./HaiberDyn/Polaris/polaris_server/ → WORKS
COPY Substrate/ ../substrate/             # ✗ Looks for ./HaiberDyn/Substrate/ → WORKS (but puts in parent dir)

ENV PYTHONPATH=/app:$PYTHONPATH          # ← But /app only has polaris_server/, NOT HaiberDyn/
```

### The Runtime Error
```
python3 api_server.py
  → Tries: `from HaiberDyn.Polaris.polaris_server import ...`
  → Python searches: /app/HaiberDyn/Polaris/ (doesn't exist)
  → Result: ModuleNotFoundError
```

---

## SOLUTION: Fix Container Structure

### Option 1: Change Build Context (Simpler)
Change compose.yml to build from root:

**Before (BROKEN):**
```yaml
polaris-mcp:
  build:
    context: ./HaiberDyn
    dockerfile: Polaris/Dockerfile.polaris
```

**After (FIXED):**
```yaml
polaris-mcp:
  build:
    context: .                    # Build from repo root
    dockerfile: HaiberDyn/Polaris/Dockerfile.polaris
```

Then Dockerfile paths work correctly:
```dockerfile
COPY HaiberDyn/Polaris/requirements.txt /app/
COPY HaiberDyn/Polaris/polaris_server/ /app/polaris_server/
COPY HaiberDyn/Substrate/ /app/substrate/
ENV PYTHONPATH=/app:$PYTHONPATH
```

**Pro:** Imports work naturally
**Con:** Larger build context (but we already optimized that)

### Option 2: Fix Paths in Dockerfile (Current Approach)
Keep `context: ./HaiberDyn` but fix Dockerfile:

**Current (BROKEN):**
```dockerfile
COPY Polaris/requirements.txt .
COPY Polaris/polaris_server/ polaris_server/
COPY Substrate/ ../substrate/
ENV PYTHONPATH=/app:$PYTHONPATH
```

**Fixed:**
```dockerfile
COPY Polaris/requirements.txt .
COPY Polaris/polaris_server/ polaris_server/
COPY Polaris/*.py .
COPY Substrate/ substrate/
ENV PYTHONPATH=/app:$PYTHONPATH
# Also need to fix imports in api_server.py to use relative paths
```

**Pro:** Smaller context (HaiberDyn/ only)
**Con:** Requires fixing relative imports in code

---

## RECOMMENDED FIX: Option 1

**Steps:**

1. **Update compose.yml** - Change build context to root
2. **Update Dockerfile.polaris paths** - Use HaiberDyn/ prefix
3. **Do NOT change api_server.py** - Let it use absolute imports
4. **Rebuild and test**

---

## IMPLEMENTATION: Option 1 Fix

### compose.yml Change
```yaml
polaris-mcp:
  build:
    context: .              # ← Change from ./HaiberDyn to .
    dockerfile: HaiberDyn/Polaris/Dockerfile.polaris  # ← Add HaiberDyn/
```

### Dockerfile.polaris Changes
```dockerfile
FROM python:3.12-alpine

WORKDIR /app

# Install minimal runtime dependencies
RUN apk add --no-cache curl

# Copy only what we need from root context
COPY HaiberDyn/Polaris/requirements.txt .                    # Add HaiberDyn/ prefix
COPY HaiberDyn/Polaris/polaris_server/ polaris_server/       # Add HaiberDyn/ prefix
COPY HaiberDyn/Polaris/api_server.py .                       # Add HaiberDyn/ prefix
COPY HaiberDyn/Polaris/*.py .                                # Copy other Polaris modules
COPY HaiberDyn/Substrate/ substrate/                         # Add HaiberDyn/ prefix, fix path

# Install Python requirements
RUN pip install --no-cache-dir -r requirements.txt

# Expose ports
EXPOSE 8000 9000

# Health check
HEALTHCHECK --interval=10s --timeout=5s --retries=3 --start-period=10s \
    CMD curl -f http://localhost:8000/health || exit 1

# Set PYTHONPATH to allow imports from /app
ENV PYTHONPATH=/app:$PYTHONPATH

# Run Polaris MCP API server
CMD ["python3", "api_server.py"]
```

### api_server.py Import Fix
The imports in api_server.py use:
```python
sys.path.insert(0, str(Path(__file__).parent.parent.parent))
```

With our container layout:
```
/app/
├── api_server.py
├── polaris_server/
├── substrate/  (this is HaiberDyn/Substrate)
└── requirements.txt
```

The imports need adjustment:
```python
# OLD (expects HaiberDyn/Polaris parent path)
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

# NEW (already in right location)
sys.path.insert(0, "/app")
```

Or better, use relative imports:
```python
from polaris_server import PolarisMemoryServer, PolarisMCPHandler

# Instead of:
from HaiberDyn.Polaris.polaris_server import ...
```

---

## SECONDARY ISSUE: Traefik Health Check

### Current Status
```
haiberdyn-gateway: Up 4 hours (unhealthy)
```

**Cause:** Traefik healthcheck pings self, but depends on backend services being healthy

**Fix:** Ensure polaris-mcp and substrate-memory are healthy first, then Traefik becomes healthy

---

## POLARIS-ROUTER Container Issue

### Current Status
```
polaris-router: Restarting (1) About a minute ago
```

**Likely Cause:** Depends on polaris-mcp, which is failing

**Fix:** Fix polaris-mcp first, then router will start

---

## TESTING PLAN

1. **Update compose.yml** - Add HaiberDyn/ prefix to polaris-mcp context
2. **Update Dockerfile.polaris** - Add HaiberDyn/ to all COPY paths
3. **Update api_server.py** - Fix sys.path to use /app instead of relative path
4. **Rebuild:**
   ```bash
   docker compose down
   docker compose build polaris-mcp --no-cache
   docker compose up -d polaris-mcp
   sleep 4
   docker logs polaris-mcp
   ```
5. **Check health:**
   ```bash
   curl http://localhost:7777/health  # Via Traefik
   docker ps | grep polaris-mcp
   ```

---

## ALTERNATIVE: Use API Server Different Entry Point

Instead of `CMD ["python3", "api_server.py"]`, try:

```dockerfile
CMD ["python3", "-m", "HaiberDyn.Polaris.api_server"]
```

But this still requires correct PYTHONPATH, so the main fix is still needed.

---

## PREVENTION: Future Builds

1. **Standardize on one build context** - Either always use . or always use HaiberDyn/
2. **Test container startup locally** - `docker compose build && docker compose up -d && sleep 2 && docker logs <service>`
3. **Include startup test in CI** - Verify containers reach healthy state before proceeding
4. **Document container assumptions** - PYTHONPATH, working directory, volume mounts


