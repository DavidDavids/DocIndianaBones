<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/research/DOCKER_NETWORKING_RESEARCH.md
PROCESSED: 2026-01-17T16:55:27.643807
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), state_management/integration (0.20)

> **TYPE**: ambiguous

<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Docker Networking Architecture Research - January 2, 2026

## Research Summary: How Docker Networking Actually Works

Based on official Docker documentation, here's the correct architecture pattern:

---

## Key Concepts

### 1. User-Defined Bridge Networks (NOT Default Bridge)
- Create custom networks with `docker network create`
- **Critical advantage**: Automatic DNS resolution between containers by name
- Containers can communicate using their container names (e.g., `container-a` can reach `container-b`)
- Built-in embedded DNS server in each user-defined network
- Better isolation: only containers explicitly connected can communicate

### 2. Multiple Networks Pattern (The Solution)
A container can be connected to **multiple networks simultaneously**:
```
Container can have:
- eth0 connected to network-A
- eth1 connected to network-B
- ...etc
```

This allows a gateway/bridge service (like Traefik) to:
- Sit on both the internal network AND external network
- See/reach all internal services on internal network (by name)
- Accept traffic from outside on external network
- Act as the only access point from outside → inside

### 3. Network Isolation Works Automatically
From Docker docs:
> "Using a user-defined network provides a scoped network in which only containers attached to that network are able to communicate."

By default:
- Containers on network A cannot reach containers on network B
- Containers on network A cannot reach containers not on any network
- **Only way to communicate across networks** = go through a container connected to both networks

### 4. Port Publishing vs Network Access
**Critical distinction:**
- `expose` ports = visible within a network only
- `publish` ports (`-p`) = visible from host machine AND passed to networks
- For Traefik to route traffic, it only needs network access, NOT published ports

---

## The Correct Architecture Pattern

```
┌─────────────────────────────────────────────────────────────┐
│                     DOCKER HOST (Linux)                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  INTERNAL NETWORK (substrate-network)              │   │
│  │  - No ports published to host                      │   │
│  │  - Internal-only communication                     │   │
│  │  - DNS: service names resolve automatically       │   │
│  │                                                   │   │
│  │  Contains:                                         │   │
│  │  ├─ Ollama (orchestrator)                         │   │
│  │  ├─ Ollama (embeddings)                           │   │
│  │  ├─ Memory Service                                │   │
│  │  ├─ Task Router                                   │   │
│  │  ├─ DocIndianaBones (pipeline + reviewer-ui)     │   │
│  │  └─ ... other internal services                   │   │
│  │                                                   │   │
│  └─────────────────────────────────────────────────────┘   │
│                           ▲                                 │
│                           │ (container connects to both)   │
│                           │                                 │
│  ┌─────────────────────────┼───────────────────────────┐   │
│  │ EXTERNAL NETWORK        │ (github-substrate-network)│   │
│  │ - Published port 80     │                           │   │
│  │ - DNS + Traefik only    │                           │   │
│  │                         │                           │   │
│  │ ┌─────────────────────┐ │                           │   │
│  │ │  Traefik Gateway    │ │  (only external contact) │   │
│  │ │  - eth0: external-net│ │  - Can see internal     │   │
│  │ │  - eth1: internal-net│ │  - Reverse proxies      │   │
│  │ └─────────────────────┘ │  - Routes traffic in    │   │
│  │ ┌─────────────────────┐ │                           │   │
│  │ │   DNS Service       │ │  (resolves *.local)     │   │
│  │ └─────────────────────┘ │                           │   │
│  └─────────────────────────────────────────────────────┘   │
│           ▲                                                 │
│           │ Published port 80 (HTTP)                       │
│           │ Published port 443 (HTTPS)                     │
│           │                                                │
└───────────┼────────────────────────────────────────────────┘
            │
    ┌───────┴────────┐
    │                │
 Browser        Host OS
 (Windows)   (can't reach internal
              services directly)
```

---

## How It Works: Traffic Flow

### Scenario 1: Internal Service Calling Another Internal Service
```
DocIndianaBones wants to call Ollama

1. DocIndianaBones sends: http://ollama:11434/api/tags
2. DNS in substrate-network resolves "ollama" → 172.19.x.x
3. Direct connection within network (no Traefik involved)
4. ✅ Works because both on same network
```

### Scenario 2: Browser Accessing DocIndianaBones UI from Windows
```
Browser on Windows (host) wants UI at http://dib.haiberdyn.local

1. Windows DNS resolves dib.haiberdyn.local → 127.0.0.1 (Traefik)
2. Browser sends: GET http://127.0.0.1:80/ with Host: dib.haiberdyn.local
3. Traefik (on github-substrate-network) receives on port 80
4. Traefik sees hostname "dib.haiberdyn.local" in HTTP headers
5. Traefik looks up routing rules → finds DocIndianaBones
6. Traefik connects to DocIndianaBones via substrate-network
7. DocIndianaBones responds via Traefik back to browser
8. ✅ Works because Traefik is on both networks
```

### Scenario 3: Browser Trying Direct Internal Connection (BLOCKED)
```
Browser tries: http://ollama:11434 directly from Windows

1. Windows DNS: "ollama" not resolvable from Windows
2. ❌ Can't reach internal services by name
3. ❌ Even if could get IP, not routed to Docker network
4. ❌ This is the security boundary we want
```

---

## Key Implementation Points

### What Goes On Internal Network ONLY
- All services that don't need external browser access
- Ollama instances
- Memory services
- Task routers
- Any backend processing
- DocIndianaBones pipeline (src/main.py)

**Configuration:**
```yaml
services:
  ollama:
    networks:
      - substrate-network  # ONLY internal
    # NO ports published
```

### What Goes On BOTH Networks
- **Traefik** (gateway)
- **DNS** (external needs domain resolution)

**Configuration:**
```yaml
services:
  traefik:
    networks:
      - github-substrate-network  # External
      - substrate-network         # Internal
    ports:
      - "80:80"   # Standard HTTP port
      - "443:443" # Standard HTTPS port
```

### What Gets Exposed Through Traefik
- DocIndianaBones UI (setup, pipeline control, dashboard, review queues, manifest review, etc.)
- Any other internal web services that need external access
- All external traffic MUST go through Traefik (no exceptions)

**Configuration:**
```yaml
services:
  docindianabones-ui:
    networks:
      - substrate-network  # ONLY internal network
      # NOT on github-substrate-network
    expose:
      - "5000"  # Exposed to networks only, not to host
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.dib.rule=Host(`dib.haiberdyn.local`)"
      # Traefik (on external network) routes requests to this internal service
```

**Critical Point**: The service is unreachable from outside unless Traefik routes to it. Traefik connects to it using the internal network.

---

## Critical Mistakes to Avoid (That I Almost Made)

### ❌ Mistake 1: Put everything on external network
- Makes all services visible to Windows/host
- No security boundary
- Internal services exposed directly
- **Wrong**

### ❌ Mistake 2: Don't connect service to internal network
- Service can't talk to other internal services by name
- Service can't find Ollama, Memory, etc.
- **Breaks functionality**

### ❌ Mistake 3: Traefik only on internal network
- Can't receive traffic from outside
- Port publishing doesn't matter if not listening on docker0
- **Traefik is unreachable**

### ✅ Correct: Two Networks + Strategic Placement
- Traefik bridges both worlds
- All internal services on internal network only
- DNS + Traefik on both networks (they're the gatekeepers)
- Everything else stays hidden
- **Security + Functionality**

---

## Required Network Definition in compose.yml

```yaml
networks:
  substrate-network:
    driver: bridge
    # NO external: true
    # This is internal-only
  
  github-substrate-network:
    driver: bridge
    external: true  # Must exist before compose up
    # Created separately: docker network create github-substrate-network
```

---

## Current Implementation Status

**What's correct in current compose.yml:**
- ✅ Traefik on github-substrate-network
- ✅ DNS on github-substrate-network
- ✅ substrate-network exists as internal network
- ✅ Traefik labels for routing

**What needs fixing in DocIndianaBones compose.docindianabones.yml:**
- ❌ reviewer-ui only connected to substrate-network (needs github-substrate-network too)
- ❌ Traefik can't route to reviewer-ui if not on external network

---

## Solution: Correct Fix for DocIndianaBones

The docindianabones-ui container should be:
1. Connected to `substrate-network` ONLY (internal)
2. NOT connected to `github-substrate-network` (external)
3. Protected by Traefik reverse proxy routing

```yaml
docindianabones-ui:
  networks:
    - substrate-network  # ONLY internal network
  expose:
    - "5000"  # Visible within network, not published to host
  labels:
    - "traefik.enable=true"
    - "traefik.http.routers.dib.rule=Host(`dib.haiberdyn.local`)"
    - "traefik.http.services.dib.loadbalancer.server.port=5000"
```

**How it works:**
1. External user sends: `curl http://dib.haiberdyn.local/`
2. Traefik (on external network) receives the request
3. Traefik looks up routing rule → finds `dib.haiberdyn.local` → maps to `docindianabones-ui:5000`
4. Traefik connects to docindianabones-ui via the internal network
5. Response flows back through Traefik to external user

**Security benefits:**
- All external traffic is logged/tracked by Traefik
- Single audit trail for all outside access
- No way to bypass Traefik
- No direct access to internal services from outside
- Zero-trust model enforced

---

## Docker's Official Confirmation

From Docker documentation:
> "Connecting a container to a network can be compared to connecting an Ethernet cable to a physical host. Just as a host can be connected to multiple Ethernet networks, a container can be connected to multiple Docker networks."

And crucially:
> "For example, a frontend container may be connected to a bridge network with external access, and a internal network to communicate with containers running backend services that do not need external network access."

This is **exactly** what we need here.

---

## Summary

The correct Docker networking pattern for HaiberDyn is:

```
Internal Services (Ollama, Memory, etc.) + docindianabones-ui
        ↓
  substrate-network (internal-only bridge)
        ↑
        │ (Traefik connects via this network)
        │
Traefik + DNS (on github-substrate-network)
        ↓
    Port 80 (HTTP)
        ↓
    Browser (Windows)
```

**Key principle**: No internal service should be on the external network. Traefik is the ONLY gateway. All external traffic is:
- Tracked in Traefik logs
- Routed through Traefik's rules
- Subject to Traefik's security policies
- On a single audit trail

This enforces zero-trust security - nothing inside is reachable from outside except through the reverse proxy.

