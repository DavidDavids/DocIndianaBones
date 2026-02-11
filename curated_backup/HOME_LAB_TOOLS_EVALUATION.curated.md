<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/infrastructure/HOME_LAB_TOOLS_EVALUATION.md
PROCESSED: 2026-01-17T04:30:18.019641
NOTE: Original source file may no longer exist at this location.
-->

# Home Lab Tools Evaluation - Recommended Stack

> **TAGS**: technical_architecture/architecture (1.00), memory/operations (0.10), security/implementation (0.05)

> **TYPE**: ambiguous

# Home Lab Tools Evaluation - Recommended Stack

**Context:** Building home lab infrastructure for HaiberDyn Substrate development with focus on Discord notifications, Docker monitoring, and AI agent development. Existing: Traefik (reverse proxy), Bitwarden (secrets).

---

## TIER 1: CORE AUTOMATION & ORCHESTRATION

### PRIMARY: **n8n** (Workflow Orchestration)
**Why n8n?**
- Native LangChain integration (critical for agent workflows)
- Visual workflow builder + code nodes
- 400+ integrations including Discord native
- Self-hostable, no vendor lock-in
- Perfect bridge between agents and external services

**Alternatives Considered:**
- **Apache Airflow** - More complex, overkill for home lab, steeper learning curve
- **Temporal** - Event-sourcing focused, better for long-running workflows but heavier
- **Prefect** - Similar to Airflow, requires more infrastructure
- **Make (Integromat)** - Cloud-only, less suitable for local development

**Use Case:** Orchestrate agent tasks → trigger actions → route to Discord

---

### PRIMARY: **Apprise** (Universal Notifications)
**Why Apprise?**
- 100+ notification platforms (Discord, Slack, Telegram, email, webhooks)
- Single API to all of them (set it once, forget it)
- Dead simple deployment (single Python package)
- Works perfectly with n8n via HTTP requests
- Handles notification batching, retries, formatting

**Alternatives Considered:**
- **Slack Webhooks** - Only Slack, not universal
- **Alertmanager** - Prometheus-focused, different use case
- **ntfy.sh** - Simpler but less feature-rich
- **Matrix/Element** - More complex self-hosting, overkill for notifications
- **Gotify** - Good but more limited integrations than Apprise

**Use Case:** n8n sends notifications to Apprise → Apprise distributes to Discord (+ email/Slack/etc)

---

## TIER 2: OBSERVABILITY & MONITORING

### PRIMARY: **dozzle** (Docker Log Viewing)
**Why dozzle?**
- Real-time container log viewer (web UI)
- Lightweight, single-container deployment
- Works with Docker and Docker Compose
- Live filtering and searching
- Perfect complement to Traefik (you're already running Docker)

**Alternatives Considered:**
- **Portainer** - More powerful but heavier, visual Docker management
- **Lazydocker** - Terminal-based, requires SSH
- **ctop** - Terminal UI, different use case
- **Docker Desktop UI** - Only works on Docker Desktop, not server
- **Lens** - Kubernetes-focused, overkill for home lab Docker

**Use Case:** Monitor running agents and services in real-time

---

### PRIMARY: **Prometheus + Grafana** (Metrics & Dashboards)
**Why Prometheus + Grafana?**
- Industry standard for metrics collection
- Prometheus scrapes metrics from services
- Grafana creates visual dashboards
- Both can be self-hosted
- Perfect for tracking agent performance, resource usage

**Alternatives Considered:**
- **InfluxDB + Grafana** - Better for time-series, but more complex
- **VictoriaMetrics** - Prometheus alternative, overkill for home lab
- **New Relic** - Cloud-based, doesn't fit self-hosted requirement
- **Datadog** - Cloud-based, expensive for home lab
- **Elastic Stack (ELK)** - Log-focused, different primary use case

**Use Case:** Track agent execution times, error rates, resource consumption

---

### COMPLEMENTARY: **Loki** (Log Aggregation)
**Why Loki?**
- Lightweight log aggregation (companion to Prometheus)
- Works with Grafana (native integration)
- Label-based querying (don't index full text like ELK)
- Minimal storage overhead
- Perfect for multi-service log correlation

**Alternatives Considered:**
- **ELK Stack** - More powerful but requires 3x resources (Elasticsearch + Logstash + Kibana)
- **Graylog** - Full-featured but heavier
- **Splunk** - Enterprise-grade, overkill and expensive

**Use Case:** Centralize logs from n8n, agents, services → query via Grafana

---

## TIER 3: CONTAINER MANAGEMENT & CI/CD

### PRIMARY: **komodo** (Build Automation)
**Why komodo?**
- Git push → Docker image build/push automatically
- Lightweight CI/CD (lighter than Jenkins, GitLab CI)
- Perfect for home lab Python/Node projects
- Integrates with Docker Registry
- Simple YAML config

**Alternatives Considered:**
- **Jenkins** - Powerful but heavy infrastructure
- **GitLab CI** - Better features but requires GitLab
- **GitHub Actions** - Great but requires GitHub
- **Drone** - Lighter but less ecosystem support
- **Tekton** - Kubernetes-focused, overkill

**Use Case:** Auto-build agent code changes into Docker images

---

### COMPLEMENTARY: **Portainer** (Visual Docker Management)
**Why Portainer?**
- Web UI for Docker management (deploy, manage, inspect containers)
- Works with your Traefik setup
- Can manage stacks and Compose files
- Lighter than Kubernetes for home lab

**Alternatives Considered:**
- **Rancher** - More powerful but designed for production
- **Swarmpit** - Docker Swarm focused, less feature-rich
- **Yacht** - Simpler but less capable

**Use Case:** Visual dashboard for container management alongside Traefik

---

## TIER 4: SECRETS & CREDENTIALS

### ALREADY SELECTED: **Bitwarden** (You chose this)
**Status:** Keep this. Good choice.

### CONSIDER: **Infisical** (Alternative if needed)
- More developer-friendly than Bitwarden for CI/CD integration
- Native secret rotation
- Team secret management
- But: Bitwarden works fine, not urgent to switch

---

## TIER 5: REVERSE PROXY / INGRESS

### ALREADY RUNNING: **Traefik** (You've got this)
**Status:** Don't change. Traefik handles:
- Automatic HTTPS
- Service discovery
- Load balancing
- Perfect foundation

---

## SUMMARY: YOUR HOME LAB STACK

### Phase 1 (Foundation - Week 1)
1. **n8n** - Core automation engine
2. **dozzle** - Real-time Docker monitoring
3. **Apprise** - Discord notification hub

### Phase 2 (Observability - Week 2)
4. **Prometheus** - Metrics collection
5. **Grafana** - Dashboards & visualization
6. **Loki** - Log aggregation

### Phase 3 (CI/CD & Management - Week 3)
7. **komodo** - Build automation
8. **Portainer** - Container management UI

### Existing (Keep)
- **Traefik** - Reverse proxy/ingress
- **Bitwarden** - Secrets management

---

## WHAT YOU DON'T NEED (Why We Skipped Them)

### mailrise
**Why not?** - Email-to-notification bridge. Useful if you're integrating legacy email alerts. For home lab with Discord, skip it. (Can add later if email integration becomes critical.)

### pulse
**Why not?** - Uptime/health monitoring. Useful for production, but for home lab development, Prometheus alerts are sufficient.

---

## INTEGRATION FLOW (How They Work Together)

```
Agent Code (Python/Node)
    ↓
komodo (auto-builds to Docker image)
    ↓
Traefik (routes HTTP traffic)
    ↓
n8n (orchestrates workflows)
    ├→ Prometheus (collects metrics)
    ├→ Loki (collects logs)
    └→ Apprise (sends notifications to Discord)

Grafana (dashboards monitoring everything)
    ├← Prometheus (metrics visualization)
    ├← Loki (log queries)
    └→ Integrates with all layers

dozzle (real-time container view)
Portainer (manual container management)

Bitwarden (secrets for all services)
```

---

## DOCKER OVERLAP CLARIFICATION

You mentioned some tools might overlap with Docker tooling. Here's where we are:

**NOT Docker UI duplicates:**
- **dozzle** = Real-time log viewer (complementary to Portainer)
- **Portainer** = Full container management (complementary to dozzle)
- These two serve different needs (logs vs management)

**Docker-native tools we're NOT using:**
- Docker Dashboard (desktop only)
- Shipyard (deprecated)
- Swarmpit (Swarm-specific)

**Why this stack avoids bloat:**
1. Each tool has a specific role
2. Minimal overlap
3. All integrate cleanly via HTTP/webhooks
4. No redundant functionality

---

## DEPLOYMENT TOPOLOGY: Laptop vs Jetson

**Hardware Reality:**
- **Laptop:** Limited RAM, but can pause when needed
- **Jetson:** 64GB unified memory (but shared with model inference!)
- **Critical constraint:** Every MB on Jetson = less space for LLMs/vision models

### Option A: Laptop as "Hub" (RECOMMENDED)

**Laptop runs:**
- ✅ **n8n** (200-300MB) - Orchestration engine
- ✅ **Apprise** (20-30MB) - Notification service
- ✅ **dozzle** (50-100MB) - Log viewer
- ✅ **Portainer** (100-150MB) - Docker UI
- ✅ **Prometheus + Grafana** (400-600MB combined) - Metrics/dashboards

**Why:** These are infrastructure tools that don't need to run 24/7 on Jetson. They consume resources but aren't inference-intensive. Your laptop can run them as your "control plane."

**Total footprint:** ~1-1.5GB RAM (acceptable on laptop)

---

**Jetson runs:**
- ✅ **Agent code** (variable, depends on models)
- ✅ **komodo** (lightweight, ~50MB) - CI/CD builder
- ❌ **NOT** n8n, Prometheus, Grafana, dozzle (wastes precious unified memory)

**Why:** Jetson's 64GB is precious. Use it for inference models + minimal orchestration. All monitoring/orchestration happens on laptop.

---

### How They Communicate

```
Jetson (Agent Runtime)
  ├─ Agent code (e.g., Jill CSR)
  ├─ Model inference (takes 30-40GB of unified memory)
  └─ komodo (git push → auto-build agent Docker images)
       ↓
       (Docker image built on Jetson, tagged locally)
       ↓
Laptop (Control Plane)
  ├─ n8n (triggers agent execution on Jetson via HTTP)
  ├─ dozzle (watches Jetson container logs via Docker socket)
  ├─ Portainer (visual dashboard for Jetson containers)
  ├─ Prometheus (scrapes metrics from Jetson)
  ├─ Grafana (visualizes Jetson performance)
  └─ Apprise (sends Discord alerts about Jetson events)

Network: Both run Docker on same subnet (or VPN if remote)
Credentials: Bitwarden secrets available to both
```

---

### Alternative Option B: "Hybrid Minimal" (If Laptop Resources Limited)

**If your laptop is also memory-constrained:**

**Laptop runs (minimal):**
- ✅ **Apprise** (20-30MB only) - Discord notifications
- ✅ **n8n** (200-300MB) - Orchestration

**Jetson runs (slightly heavier):**
- ✅ **dozzle** (50-100MB) - Local log viewer
- ✅ **Prometheus** (200MB) - Metrics collection
- ❌ **NOT** Grafana (dashboards can live on laptop)

**Tradeoff:** Saves ~400MB on Jetson, but you lose local observability. Less ideal.

**Recommendation:** Stick with Option A. Laptop as hub makes more sense.

---

## RESOURCE FOOTPRINT BREAKDOWN

### Laptop (Option A)
```
Tool              | RAM Used  | Purpose
n8n               | 250-300MB | Orchestration hub
Prometheus        | 200MB     | Metrics scraper
Grafana           | 150-200MB | Dashboard UI
dozzle            | 50-100MB  | Log viewer
Portainer         | 100-150MB | Container UI
Apprise           | 20-30MB   | Notification service
─────────────────────────────────
Total             | ~1.0-1.5GB| Reasonable for laptop
```

### Jetson (Option A)
```
Tool              | RAM Used  | Purpose
─────────────────────────────────
Agent code        | 2-5GB     | Your custom code
LLM models        | 30-40GB   | (this is why we minimize here)
komodo            | ~50MB     | CI/CD builder
─────────────────────────────────
Free for models   | 20-30GB   | Inference capacity
```

---

## WHEN TO RUN WHAT

### Daily Development Loop

```
1. Edit agent code on laptop
2. Commit to git
3. komodo on Jetson auto-builds Docker image
4. n8n on laptop orchestrates: "Run this agent"
5. Agent executes on Jetson
6. dozzle on laptop watches logs in real-time
7. Prometheus scrapes metrics from agent
8. Grafana shows performance dashboard
9. If error → Apprise sends Discord notification
10. Check Portainer UI on laptop to inspect containers
```

### Resource Monitoring

```
During agent execution on Jetson:
├─ Watch unified memory usage in Grafana
├─ See inference model load via Prometheus
├─ Tail logs via dozzle
├─ If memory spikes → dozzle alerts via Apprise
└─ Adjust model size if needed
```

---

## SPECIFIC TOOL MEMORY PROFILES

### On Jetson: What to AVOID

**❌ DON'T run Prometheus on Jetson**
- Scrapes metrics every 15 seconds
- Maintains time-series database
- Can consume 200MB+ RAM
- You want inference space, not monitoring overhead

**❌ DON'T run Grafana on Jetson**
- Dashboard UI needs 150-200MB
- Plus RAM for query results
- Redundant if laptop version exists

**❌ DON'T run dozzle on Jetson**
- Streams container logs to web UI
- Only useful if you're accessing Jetson logs locally
- Laptop's dozzle can reach Jetson Docker socket via network

---

## ON YOUR LAPTOP: What CAN run

**✅ DO run n8n locally**
- Central orchestration
- Triggers Jetson agents
- Manages workflows
- Runs workflows

**✅ DO run Prometheus + Grafana locally**
- Scrapes metrics from both laptop and Jetson
- Centralizes monitoring
- Doesn't impact Jetson memory

**✅ DO run Apprise locally**
- Watches for alerts
- Sends Discord notifications
- Minimal overhead

**✅ DO run dozzle locally**
- Accesses Jetson Docker via network socket
- Real-time log viewing
- Doesn't need to run on Jetson

---

## DEPLOYMENT: Getting Started

### Step 1: Laptop Setup (30 min)
```bash
docker-compose up -d \
  n8n \
  dozzle \
  apprise \
  prometheus \
  grafana \
  portainer
```

### Step 2: Jetson Setup (10 min)
```bash
# Just install komodo + your agent code
# Everything else stays on laptop
docker build -t my-agent:latest .
docker run -d --name my-agent my-agent:latest
```

### Step 3: Connect Them
- n8n on laptop → discovers Jetson via Docker socket
- Prometheus → scrapes Jetson metrics
- dozzle → tails Jetson logs
- Done!

---

---

## MULTI-LAYER OPERATIONAL ARCHITECTURE

**Strategic Context:**
- **Home Lab**: Innovation factory and testing ground
- **Private Datacenter**: Future command & control center (evolution of home lab)
- **Cloud Layer**: Multiple Substrate instances running customer businesses (cloud-native)
- **Human Access**: Mobile + PC interface from anywhere with extreme security

---

## THE OPERATIONAL VISION

### Layer 1: Data Collection (All Substrates → Inbound Only)

**Home Lab Jetson:**
- Agents running with 8B model
- Exports metrics (inference speed, memory, error rates)
- Exports logs (agent decisions, errors, performance)
- Exports alerts (thresholds breached, anomalies)

**Cloud Customer Instances:**
- Substrate running customer business
- Metrics → Central Prometheus
- Logs → Central Loki
- Alerts → Central n8n workflow system

**Data Flow:** Always INWARD. Cloud instances push metrics/logs to home lab command center. No outbound "phone home" cloud dependencies. Command center has the view, not vice versa.

---



<!-- BLOCK_SEPARATOR -->

# Layer 2: Central Command Plane (Home Lab Laptop)

> **TAGS**: technical_architecture/implementation (1.00), memory/architecture (0.70), security/governance (0.80)

> **TYPE**: detail

### Layer 2: Central Command Plane (Home Lab Laptop)

**Prometheus (Central Metrics Aggregator)**
- Scrapes metrics from home lab Jetson
- Receives pushed metrics from cloud Substrate instances
- Single source of truth for all infrastructure health
- Query API for Substrate Admin UI dashboards
- Retention: 30+ days of history for trend analysis

**Loki (Central Log Aggregator)**
- Receives logs from home lab Jetson
- Receives logs from cloud Substrate instances
- Label-based log routing (customer_id, instance_id, log_level, component)
- SQL-style querying for debugging across all instances
- Retention: 90+ days for compliance and forensics

**n8n (Central Orchestration Engine)**
- Home lab agent workflows (test new features)
- Cross-instance operations (scale up customer instance, trigger backup, failover)
- Incident response automation (SLA breach detected → escalation workflow)
- Receives alerts from Prometheus → triggers workflows
- No public UI exposure (triggered via Substrate Admin UI only)

**Apprise (Alert Router)**
- Receives alerts from Prometheus (infrastructure thresholds)
- Receives alerts from n8n (operational issues)
- Routes to Discord, email, SMS, mobile push
- Single configuration point for all notification channels
- No UI needed (configured via API)

**Komodo (CI/CD Builder)**
- Git push → auto-build agent Docker images
- Deploys to home lab first for testing
- Promotes tested images to cloud instances
- No public exposure (internal only)

---

### Layer 3: Public Gateway (Substrate Admin UI)

**Single Public Endpoint:**
- Mobile-responsive interface (phone, tablet, PC)
- Only thing exposed to internet
- Extreme authentication layer (see security section)

**Capabilities:**
- **Observability**: Query Prometheus/Loki via internal APIs
  - See metrics from home lab + all cloud instances
  - Search logs across all instances
  - View trends and anomalies

- **Control**: Trigger n8n workflows via internal APIs
  - Scale agents up/down
  - Trigger backups
  - Execute incident response
  - Promote agent code to cloud instances

- **Mobile-First Design**:
  - Responsive dashboards (works on phone)
  - Quick-action buttons (restart agent, acknowledge alert)
  - Push notifications for critical events
  - Biometric auth (fingerprint/face unlock)

---

### Layer 4: Security Hardening (The Gate)

**Authentication:**
- MFA (TOTP + WebAuthn)
- Device fingerprinting (recognize your phone/laptop)
- IP reputation checking (alert if unusual location)
- Session encryption (TLS 1.3 minimum)
- Certificate pinning on mobile app

**Authorization:**
- Role-based access (what operations can you do?)
- Capability-based tokens (short-lived, specific permissions)
- Rate limiting (prevent brute force)

**Audit:**
- Every login logged (timestamp, location, device, success/failure)
- Every action logged (who, what, when, which instance)
- Command execution with approval workflows (critical ops need confirmation)
- Compliance audit trail (SOX, HIPAA, etc. ready)

**Network:**
- Traefik reverse proxy with auto-HTTPS
- VPN option for additional isolation
- Private network for all backend services
- No inbound connections except to Substrate Admin UI

---

## TOOL STACK: THE FINAL RECOMMENDATION

### Keep (Core Infrastructure)

**Prometheus** ✅
- Central metrics DB
- Multi-instance aggregation
- Historical data for trending
- Queries from Admin UI + alerts from Prometheus rules

**Loki** ✅ (ADD THIS)
- Central logs DB
- Multi-instance log routing
- SQL-based querying for debugging
- Replaces Dozzle for multi-instance scenarios

**n8n** ✅
- Orchestration engine for all operations
- Workflows for incident response
- No public UI (Admin UI triggers it)
- Receives alerts, executes responses

**Apprise** ✅
- Alert router (Discord, email, SMS, push)
- Single point of notification configuration
- Receives from Prometheus + n8n
- No UI needed

**Komodo** ✅
- Agent CI/CD pipeline
- Git-based automation
- Internal only, no public exposure

### Drop (Redundant)

**Grafana** ❌
- Substrate Admin UI has better dashboards
- Grafana UI adds complexity and security surface
- Can query Prometheus directly instead

**Dozzle** ❌
- Loki is superior for multi-instance log aggregation
- Dozzle is single-host focused
- SQL queries in Loki better for debugging

**Portainer** ❌
- Backup-only tool for emergencies
- If Admin UI is solid, not needed
- Adds security exposure

### Add (Critical)

**Loki** ✅ (newly added)
- Essential for multi-instance log aggregation
- Central debugging across all Substrates
- Compliance-ready log retention
- Better than Dozzle for distributed systems

---

## ARCHITECTURE DIAGRAM

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                   │
│  INTERNET                                                         │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Substrate Admin UI                                       │   │
│  │  (Mobile + PC | MFA | Encrypted | Audited)              │   │
│  └──────────────────────────────────────────────────────────┘   │
│                           ↓ (HTTPS + TLS 1.3)                    │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                            ↓
        ┌───────────────────────────────────────┐
        │  TRAEFIK (Reverse Proxy + Auth Gate)  │
        │  (Cert pinning, MFA verification)     │
        └───────────────────────────────────────┘
                            ↓
        ┌────────────────────────────────────────────────────────┐
        │                                                          │
        │  PRIVATE NETWORK (HOME LAB / PRIVATE DATACENTER)       │
        │                                                          │
        │  ┌─────────────────────────────────────────────────┐  │
        │  │  CENTRAL COMMAND PLANE (Laptop)                 │  │
        │  │                                                  │  │
        │  │  ├─ Prometheus (metrics aggregator)            │  │
        │  │  ├─ Loki (log aggregator)                      │  │
        │  │  ├─ n8n (orchestration engine)                 │  │
        │  │  ├─ Apprise (alert router)                     │  │
        │  │  └─ Komodo (CI/CD builder)                     │  │
        │  │                                                  │  │
        │  └─────────────────────────────────────────────────┘  │
        │           ↑                          ↑                  │
        │           │ (inbound metrics/logs)  │ (commands)       │
        │           │                          │                  │
        │  ┌────────┴──────────┐      ┌────────┴──────────┐     │
        │  │  HOME LAB JETSON   │      │  CLOUD CUSTOMER   │     │
        │  │                    │      │  INSTANCES        │     │
        │  │ ├─ Agent code      │      │ ├─ Substrate      │     │
        │  │ ├─ 8B Model        │      │ ├─ Agents         │     │
        │  │ └─ Komodo agent    │      │ └─ Metrics/Logs   │     │
        │  │                    │      │   (push inward)   │     │
        │  └────────────────────┘      └───────────────────┘     │
        │                                                          │
        └────────────────────────────────────────────────────────┘
```

---

## HOW IT WORKS: OPERATIONAL FLOW

### Morning: Check System Health (From Phone)

1. Open Substrate Admin UI on mobile
2. Biometric unlock + MFA verification
3. See dashboard: Home lab + all cloud instances
   - Metrics: Agent inference speed, error rates, memory usage
   - Alerts: Any thresholds breached overnight?
   - Recent logs: Any anomalies in customer interactions?
4. Everything green → go about your day

### Incident: Customer Instance Alert (From Anywhere)

1. Push notification: "Customer A error rate > 5%"
2. Open Admin UI, confirm via biometric + MFA
3. Click "view logs" → queries Loki across Customer A instance
4. See error pattern, recognize it's a known issue
5. Click "trigger incident response" → n8n workflow executes
   - Workflow: Scale customer instance, enable debug logging, page on-call engineer
6. Monitor workflow execution from phone
7. When fixed, click "acknowledge alert" → logged in audit trail

### Deployment: Promote New Agent (From Laptop at Home Lab)

1. Edit agent code, commit to git
2. Komodo auto-builds + tests on home lab Jetson
3. Metrics in Prometheus show performance
4. Ready for cloud? Click "promote to cloud" in Admin UI
5. n8n workflow executes: tag image, push to registry, deploy to customer instances
6. Monitor rollout in real-time from Admin UI
7. Grafana shows metrics from all instances before/after deployment

---

## SECURITY MODEL: "You Inside, World Outside"

**Internal (Private Network):**
- Prometheus, Loki, n8n, Apprise, Komodo
- Zero authentication needed (already inside)
- Talk to each other freely

**External (Internet):**
- Substrate Admin UI only
- Extreme authentication (MFA + device + location + biometric)
- End-to-end encryption
- Rate limited, IP checked, session monitored

**Data Flow:**
- Inbound only: Cloud instances send metrics/logs to home lab
- Outbound only: Admin UI commands trigger internal workflows
- Never: Cloud instances talk to each other directly (through home lab control)
- Never: External services call internal tools (no webhooks to public internet)

---

## RESOURCE FOOTPRINT (FINAL)

### Home Lab Laptop (Central Command Plane)

```
Tool              | RAM      | Purpose
──────────────────────────────────────
Prometheus        | 300MB    | Central metrics DB (all instances)
Loki              | 200MB    | Central logs DB (all instances)
n8n               | 300MB    | Orchestration engine
Apprise           | 30MB     | Alert router
Komodo            | 50MB     | CI/CD agent builder
Traefik           | 50MB     | Reverse proxy + HTTPS
──────────────────────────────────────
Total             | ~1.0GB   | Lightweight, always-on
```

### Jetson (Agent Runtime)

```
Component         | Memory   | Purpose
──────────────────────────────────────
Agent code        | 2-3GB    | Jill + other agents
8B Model          | 4-6GB    | Inference
Komodo            | 50MB     | Builder (listens for git push)
Metrics exporter  | 50MB     | Prometheus scraper
Log forwarder     | 20MB     | Ships logs to Loki
──────────────────────────────────────
Used              | ~7GB     | Out of 64GB
Free for growth   | ~55GB    | Room for more models/agents
```

---

## WHAT THIS ACHIEVES

**For You (Human):**
- Single command center (Admin UI)
- Mobile access from anywhere
- Know what's happening across all instances in real-time
- Respond to incidents without being at a desk
- Audit trail of everything you do

**For the Business:**
- Reliable observability of all customer instances
- Automated incident response (n8n workflows)
- Compliance-ready audit logs (who did what when)
- Multi-layer security (not all eggs in cloud basket)
- Private datacenter foundation (own your infrastructure)

**For Operations:**
- Clear separation: Home lab = testing, Cloud = production
- Single metrics/logs system (no tool switching)
- Orchestration engine for cross-instance operations
- Alert routing that scales (one Apprise config for all channels)
- Git-based agent promotion (code → test → production)

**For Security:**
- All backend tools private (no internet exposure)
- Single hardened gate (Admin UI only)
- No cloud dependencies (self-contained)
- Event-sourced audit trail (regulatory compliance)
- Inbound data flow only (you see, they don't see)

---

## THIS IS YOUR FOUNDATION

The 5 tools (Prometheus, Loki, n8n, Apprise, Komodo) form the substrate infrastructure layer that Substrate instances (home lab + cloud) report into. As you scale:

- Add more cloud instances? → They all report to central Prometheus/Loki
- Need new incident response? → Add workflow to n8n
- Scale to multiple datacenters? → Prometheus federation handles it
- Add more notification channels? → One line in Apprise config

This is the "meta" layer that lets you command and control the entire distributed system from one interface.

