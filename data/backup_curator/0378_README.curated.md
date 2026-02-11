<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/UI/README.md
PROCESSED: 2026-01-17T16:55:26.331571
NOTE: Original source file may no longer exist at this location.
-->

# Admin Dashboard UI: Substrate Management Interface

> **TAGS**: admin/implementation (1.00), technical_architecture/architecture (0.50), logic_flows/requirements (0.30)

> **TYPE**: detail

# Admin Dashboard UI: Substrate Management Interface

**Status:** 🟡 In Development (components ready, backend integration pending)  
**Location:** `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/UI/`  
**Purpose:** Web-based admin dashboard for monitoring and managing Substrate

---

## What Does This Do?

The **Admin Dashboard** provides a web-based interface for:

1. **Monitoring** - See system health, resource usage, active agents
2. **Task Management** - View queue, see execution status, retrieve results
3. **Agent Management** - Monitor agent health, restart agents, view logs
4. **Resource Tracking** - GPU/Memory/CPU usage across the system
5. **Configuration** - Adjust settings, enable/disable features, manage policies
6. **Analytics** - View performance metrics, costs, execution trends

---

## Current State

**What's Built ✅:**
- React TypeScript component structure
- Admin dashboard layout (AdminDashboard.tsx)
- CSS styling and theming (AdminDashboard.css)
- Basic E2E tests (admin.e2e.ts)

**What's Missing 🟡:**
- Backend API integration
- Real-time data updates (WebSocket)
- Authentication/authorization
- Database queries for analytics
- Chart/graph rendering
- Mobile responsiveness

---

## Architecture

```
┌──────────────────────────────────────────────┐
│ Admin Dashboard (React TypeScript)            │
│ ├─ AdminDashboard.tsx (main component)      │
│ ├─ AdminDashboard.css (styling)             │
│ └─ admin.e2e.ts (tests)                     │
└──────────────────────────────────────────────┘
                      ▼
        ┌─────────────────────────────┐
        │ Backend API Endpoints       │
        │ (Not yet implemented)       │
        ├─────────────────────────────┤
        │ GET  /api/system/health     │
        │ GET  /api/tasks             │
        │ GET  /api/agents            │
        │ GET  /api/resources         │
        │ POST /api/config            │
        └──────────────┬──────────────┘
                       │
            ┌──────────┼──────────┐
            │          │          │
            ▼          ▼          ▼
        Substrate   Memory    PostgreSQL
```

---

## Components

### 1. Main Dashboard (`AdminDashboard.tsx`)

Main React component that shows:

```typescript
interface AdminDashboardProps {
  systemStatus?: 'healthy' | 'degraded' | 'offline'
  taskCount?: number
  agentCount?: number
  gpuUsage?: number  // 0-100%
  memoryUsage?: number  // 0-100%
}

export function AdminDashboard(props: AdminDashboardProps) {
  // Dashboard layout with:
  // - Header (title, refresh button, settings)
  // - Status cards (system health, metrics)
  // - Task queue view
  // - Agent status
  // - Resource graphs
  // - Recent activity log
}
```

**Key Features:**
- Real-time status indicators
- Task queue visualization
- Agent health monitoring
- Resource usage gauges
- Event log with filtering

### 2. Styling (`AdminDashboard.css`)

Provides:
- Dark theme (default)
- Light theme (toggle)
- Responsive grid layout
- Charts and graphs styling
- Status color schemes
- Typography and spacing

### 3. E2E Tests (`admin.e2e.ts`)

Testing with Playwright:

```typescript
describe('Admin Dashboard', () => {
  test('should display system health', async ({ page }) => {
    await page.goto('http://localhost:3000/admin')
    
    const healthCard = page.locator('[data-testid="health-status"]')
    await expect(healthCard).toContainText(/healthy|degraded/)
  })
  
  test('should list tasks', async ({ page }) => {
    const taskList = page.locator('[data-testid="task-list"]')
    const tasks = await taskList.locator('li').count()
    expect(tasks).toBeGreaterThan(0)
  })
})
```

---

## Component Hierarchy

```
AdminDashboard (main)
├── Header
│   ├── Logo
│   ├── Refresh Button
│   └── Settings Menu
├── Status Cards
│   ├── System Health Card
│   ├── Task Queue Card
│   ├── Agent Count Card
│   └── Resource Cards
├── Main Content
│   ├── Task Queue View
│   │   └── Task List
│   │       └── Task Details
│   ├── Agent Management
│   │   ├── Agent List
│   │   ├── Agent Details
│   │   └── Agent Actions (restart, logs, etc.)
│   └── Resources
│       ├── GPU Usage Graph
│       ├── Memory Usage Graph
│       └── CPU Usage Graph
└── Activity Log
    └── Recent Events
```

---

## Development Setup

### Installation

```bash
cd /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/UI

# Install dependencies
npm install

# Install additional dev dependencies
npm install --save-dev @playwright/test typescript
```

### Development Server

```bash
# Start development server (with hot reload)
npm run dev

# Server runs on http://localhost:3000
```

### Build for Production

```bash
# Create production build
npm run build

# Output in ./dist/
```

### Running Tests

```bash
# Run E2E tests
npm run test:e2e

# Run with UI mode
npm run test:e2e -- --ui

# Run specific test
npm run test:e2e -- admin.e2e.ts
```

---

## File Structure

```
UI/
├── README.md                          ← YOU ARE HERE
├── AdminDashboard.tsx                 - Main React component
├── AdminDashboard.css                 - Component styles
├── admin.e2e.ts                       - E2E tests
├── package.json                       - Dependencies
├── tsconfig.json                      - TypeScript config
└── [Future]
    ├── components/
    │   ├── TaskQueue.tsx
    │   ├── AgentStatus.tsx
    │   ├── ResourceMonitor.tsx
    │   └── EventLog.tsx
    ├── api/
    │   ├── client.ts                  - API client
    │   └── hooks/
    │       ├── useTasks.ts
    │       ├── useAgents.ts
    │       └── useResources.ts
    ├── styles/
    │   ├── theme.css
    │   └── components.css
    └── __tests__/
        └── AdminDashboard.test.tsx
```

---

## Backend Integration (Next Phase)

### Required API Endpoints

The dashboard will need these endpoints implemented:

#### System Status
```
GET /api/system/health
Response: {
  "status": "healthy" | "degraded" | "offline",
  "uptime_seconds": 86400,
  "version": "0.1.0",
  "components": {
    "task_system": "healthy",
    "memory": "healthy",
    "agents": "degraded"
  }
}
```

#### Task Management
```
GET /api/tasks
Response: {
  "total": 42,
  "queued": 3,
  "in_progress": 5,
  "completed": 34,
  "failed": 0,
  "tasks": [
    {
      "id": "task-123",
      "title": "Analyze code",
      "status": "in-progress",
      "progress": 0.65,
      "assigned_to": "researcher-1",
      "created_at": "2025-12-22T10:30:00Z",
      "estimated_completion": "2025-12-22T14:30:00Z"
    }
  ]
}

GET /api/tasks/{task_id}
Response: { ... full task details ... }
```

#### Agent Management
```
GET /api/agents
Response: {
  "total": 5,
  "healthy": 4,
  "degraded": 1,
  "agents": [
    {
      "id": "researcher-1",
      "type": "researcher",
      "status": "healthy",
      "current_task": "task-123",
      "tasks_completed": 42,
      "uptime_seconds": 3600,
      "memory_usage": 256,  // MB
      "cpu_usage": 45,      // percent
      "last_activity": "2025-12-22T10:35:00Z"
    }
  ]
}

GET /api/agents/{agent_id}/logs
Response: {
  "logs": [
    {
      "timestamp": "2025-12-22T10:35:00Z",
      "level": "info",
      "message": "Task execution started"
    }
  ]
}
```

#### Resource Monitoring
```
GET /api/resources
Response: {
  "gpu": {
    "total": 16384,  // MB VRAM
    "used": 4096,
    "available": 12288,
    "devices": [
      {
        "id": "cuda:0",
        "name": "NVIDIA A100",
        "used": 2048,
        "available": 6144
      }
    ]
  },
  "memory": {
    "total": 128000,  // MB system RAM
    "used": 64000,
    "available": 64000
  },
  "cpu": {
    "cores": 16,
    "usage": 45  // percent
  }
}
```

#### Configuration
```
GET /api/config
Response: {
  "task_timeout_minutes": 30,
  "max_concurrent_agents": 8,
  "enable_gpu_acceleration": true,
  "memory_tier_policy": "auto",
  "logging_level": "info"
}

POST /api/config
Body: { ... settings to change ... }
Response: { "success": true }
```

---

## Implementation Roadmap

### Phase 1: Basic Setup (Done ✅)
- [x] Component structure
- [x] CSS styling
- [x] Basic layout

### Phase 2: Backend Integration (Sprint 3)
- [ ] Implement API endpoints (backend)
- [ ] Create API client in UI
- [ ] Wire up real data
- [ ] Add WebSocket for real-time updates

### Phase 3: Full Features (Sprint 4)
- [ ] Task management (kill, restart, retry)
- [ ] Agent management (restart, logs, scale)
- [ ] Configuration editing
- [ ] Alert/notification system

### Phase 4: Analytics (Sprint 5)
- [ ] Performance charts
- [ ] Cost tracking
- [ ] Execution trends
- [ ] Resource forecasting

---

## Usage Example

Once backend is ready:

```tsx
import { AdminDashboard } from './AdminDashboard'

function App() {
  const [systemStatus, setSystemStatus] = React.useState<'healthy' | 'degraded'>('healthy')
  const [tasks, setTasks] = React.useState([])
  const [agents, setAgents] = React.useState([])

  React.useEffect(() => {
    // Fetch system status
    fetch('/api/system/health')
      .then(r => r.json())
      .then(data => setSystemStatus(data.status))

    // Fetch tasks
    fetch('/api/tasks')
      .then(r => r.json())
      .then(data => setTasks(data.tasks))

    // Fetch agents
    fetch('/api/agents')
      .then(r => r.json())
      .then(data => setAgents(data.agents))
  }, [])

  return (
    <AdminDashboard
      systemStatus={systemStatus}
      taskCount={tasks.length}
      agentCount={agents.length}
      gpuUsage={45}
      memoryUsage={60}
    />
  )
}
```

---

## Current Limitations 🟡

1. **No backend** - API endpoints not yet implemented
2. **No real-time updates** - Static data only
3. **No authentication** - No access control yet
4. **No interactive controls** - Can't take actions from dashboard
5. **No charts** - Metrics shown as numbers, not graphs
6. **Mobile unfriendly** - Desktop only for now

---

## Dependencies

```json
{
  "dependencies": {
    "react": "^18.0.0",
    "react-dom": "^18.0.0",
    "typescript": "^5.0.0"
  },
  "devDependencies": {
    "@playwright/test": "^1.40.0",
    "@types/react": "^18.0.0",
    "@types/node": "^20.0.0"
  }
}
```

---

## Testing

### Unit Tests (Coming)
```bash
npm run test
```

### E2E Tests
```bash
npm run test:e2e
```

### Manual Testing
```bash
npm run dev
# Visit http://localhost:3000
# Interact with dashboard
```

---

## Related Documentation

- [Parent: Substrate/README.md](../README.md)
- [Sibling: Substrate/agent_task_system/README.md](../agent_task_system/README.md)
- [Architecture: PHASE_3_ARCHITECTURE_DESIGN.md](../docs/PHASE_3_ARCHITECTURE_DESIGN.md)

---

## Next Steps

1. **Implement backend endpoints** (Sprint 3) - Backend team
2. **Create API client** - Connect dashboard to real data
3. **Add real-time updates** - WebSocket for live monitoring
4. **Implement controls** - Task/agent management from dashboard
5. **Add authentication** - Secure the dashboard
6. **Deploy to production** - Make it accessible

---

## Questions?

- **How do I start the dev server?** → `npm run dev`
- **Where's the backend?** → Not yet implemented, will be added in Sprint 3
- **Can I modify the styling?** → Yes, edit AdminDashboard.css
- **How do I add a new feature?** → Add component to AdminDashboard.tsx, update CSS
- **What testing framework is used?** → Playwright for E2E tests

---

**Last Updated:** December 22, 2025  
**Current Version:** 0.1.0 (MVP)

