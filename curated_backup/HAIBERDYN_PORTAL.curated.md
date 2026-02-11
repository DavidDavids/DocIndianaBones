<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/HAIBERDYN_PORTAL.md
PROCESSED: 2026-01-17T04:30:17.979508
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.70), security/governance (0.30)

> **TYPE**: detail

<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# HaiberDyn Command Portal

**Purpose**: Unified landing page for accessing all HaiberDyn services via Traefik  
**URL**: `http://haiberdyn.local` or `http://portal.haiberdyn.local`  
**Status**: Planned

---

## Overview

The HaiberDyn Portal is a simple static landing page served by Traefik that provides one-click access to all running services in the HaiberDyn ecosystem. It intelligently opens services in new tabs only if they're not already open.

## Features

- **Service Grid**: Visual cards for each service with name, description, status indicator
- **Smart Tab Management**: Opens links in new tabs, reuses existing tabs for same service
- **Status Indicators**: Shows which services are reachable (green dot) or down (red dot)
- **Responsive Design**: Works on desktop and tablet/mobile
- **Dark Mode**: Matches HaiberDyn aesthetic

## Services Listed

### Core Infrastructure
- **Traefik Dashboard** → `http://traefik.haiberdyn.local`
- **DNS Management** → (future)

### DocIndianaBones
- **DIB Interface** → `http://dib.haiberdyn.local`

### Tools & Monitoring
- **n8n Workflows** → `http://n8n.haiberdyn.local`
- **Prometheus Metrics** → `http://prometheus.haiberdyn.local`
- **Loki Logs** → `http://loki.haiberdyn.local`
- **Apprise Notifications** → `http://apprise.haiberdyn.local`

### Future Services
- **Polaris Memory** → `http://polaris.haiberdyn.local`
- **Substrate Admin** → `http://substrate.haiberdyn.local`
- **Echo Interface** → `http://echo.haiberdyn.local`
- **Auxilium Portal** → `http://auxilium.haiberdyn.local`

---

## Implementation

### Location
`/mnt/c/HaiberDyn-Local/github/portal/` (new directory)

### Files
```
portal/
├── index.html          # Main portal page
├── style.css           # Styling
├── app.js              # Tab management and health checks
└── favicon.ico         # HaiberDyn icon
```

### Traefik Configuration

Add to main `compose.yml`:

```yaml
services:
  portal:
    image: nginx:alpine
    container_name: haiberdyn-portal
    volumes:
      - ./portal:/usr/share/nginx/html:ro
    networks:
      - substrate-network
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.portal.rule=Host(`haiberdyn.local`) || Host(`portal.haiberdyn.local`)"
      - "traefik.http.services.portal.loadbalancer.server.port=80"
    restart: unless-stopped
```

### Smart Tab Management (JavaScript)

```javascript
// app.js - Opens links in named tabs (reuses existing)
document.querySelectorAll('a[data-service]').forEach(link => {
  link.addEventListener('click', (e) => {
    e.preventDefault();
    const serviceName = link.dataset.service;
    const url = link.href;
    window.open(url, `haiberdyn-${serviceName}`);
  });
});
```

### Health Check Indicators

```javascript
// Check service reachability via fetch (CORS permitting)
async function checkServiceHealth(url) {
  try {
    const response = await fetch(url, { method: 'HEAD', mode: 'no-cors' });
    return true; // Reachable
  } catch {
    return false; // Down or unreachable
  }
}
```

---

## Portal Page Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HaiberDyn Portal</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header>
        <h1>🎯 HaiberDyn Command Portal</h1>
        <p>Select a service to access</p>
    </header>

    <main class="service-grid">
        <!-- DocIndianaBones -->
        <a href="http://dib.haiberdyn.local" data-service="dib" class="service-card">
            <div class="status-dot" data-url="http://dib.haiberdyn.local"></div>
            <h2>📚 DocIndianaBones</h2>
            <p>Document processing pipeline</p>
        </a>

        <!-- Traefik -->
        <a href="http://traefik.haiberdyn.local" data-service="traefik" class="service-card">
            <div class="status-dot" data-url="http://traefik.haiberdyn.local"></div>
            <h2>🔀 Traefik</h2>
            <p>Routing & load balancing</p>
        </a>

        <!-- n8n -->
        <a href="http://n8n.haiberdyn.local" data-service="n8n" class="service-card">
            <div class="status-dot" data-url="http://n8n.haiberdyn.local"></div>
            <h2>🔗 n8n</h2>
            <p>Workflow automation</p>
        </a>

        <!-- Prometheus -->
        <a href="http://prometheus.haiberdyn.local" data-service="prometheus" class="service-card">
            <div class="status-dot" data-url="http://prometheus.haiberdyn.local"></div>
            <h2>📊 Prometheus</h2>
            <p>Metrics & monitoring</p>
        </a>

        <!-- Loki -->
        <a href="http://loki.haiberdyn.local" data-service="loki" class="service-card">
            <div class="status-dot" data-url="http://loki.haiberdyn.local"></div>
            <h2>📝 Loki</h2>
            <p>Log aggregation</p>
        </a>

        <!-- Apprise -->
        <a href="http://apprise.haiberdyn.local" data-service="apprise" class="service-card">
            <div class="status-dot" data-url="http://apprise.haiberdyn.local"></div>
            <h2>🔔 Apprise</h2>
            <p>Notifications</p>
        </a>
    </main>

    <script src="app.js"></script>
</body>
</html>
```

---

## Styling (Dark Mode)

```css
/* style.css */
:root {
    --bg: #1a1a1a;
    --card: #2d2d2d;
    --text: #e0e0e0;
    --accent: #4a9eff;
    --success: #28a745;
    --error: #dc3545;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    background: var(--bg);
    color: var(--text);
    padding: 2rem;
}

header {
    text-align: center;
    margin-bottom: 3rem;
}

header h1 {
    font-size: 2.5rem;
    margin-bottom: 0.5rem;
}

header p {
    color: #999;
}

.service-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 1.5rem;
    max-width: 1200px;
    margin: 0 auto;
}

.service-card {
    position: relative;
    background: var(--card);
    padding: 2rem;
    border-radius: 12px;
    text-decoration: none;
    color: var(--text);
    transition: transform 0.2s, box-shadow 0.2s;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
}

.service-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 4px 16px rgba(74, 158, 255, 0.3);
}

.service-card h2 {
    margin-bottom: 0.5rem;
    color: var(--accent);
}

.service-card p {
    color: #999;
    font-size: 0.9rem;
}

.status-dot {
    position: absolute;
    top: 1rem;
    right: 1rem;
    width: 12px;
    height: 12px;
    border-radius: 50%;
    background: #666;
    transition: background 0.3s;
}

.status-dot.online {
    background: var(--success);
}

.status-dot.offline {
    background: var(--error);
}
```

---

## Next Steps

1. Create `portal/` directory with HTML/CSS/JS
2. Add portal service to `compose.yml`
3. Configure Traefik route for root domain
4. Test tab management behavior
5. Add health check endpoints to each service

---

## Future Enhancements

- Service start/stop controls (requires API integration)
- Resource usage indicators (CPU, memory per service)
- Quick links to common actions (e.g., "Start DIB Pipeline")
- Search/filter services
- Customizable service groups
- Keyboard shortcuts (e.g., `Ctrl+1` for DIB, `Ctrl+2` for Traefik)


