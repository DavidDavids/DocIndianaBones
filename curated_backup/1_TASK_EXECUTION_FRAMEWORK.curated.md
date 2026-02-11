<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/task/1_TASK_EXECUTION_FRAMEWORK.md
PROCESSED: 2026-01-17T04:30:17.482432
NOTE: Original source file may no longer exist at this location.
-->

# TASK EXECUTION FRAMEWORK

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.70), state_management/integration (0.30)

> **TYPE**: ambiguous

# TASK EXECUTION FRAMEWORK
**Consolidated from:** MASTER_PLAN.md, INFRASTRUCTURE_SPEC.md, TASKROUTER_SYSTEM_INDEX.md, TASKROUTER_VALIDATION_COMPLETE.md  
**Date:** December 22, 2025  
**Purpose:** Define how tasks are created, routed, executed, and completed in the HaiberDyn system

---

## EXECUTIVE SUMMARY

The HaiberDyn task execution framework consists of three integrated layers:

1. **Task Definition & Planning** - Master plan establishes strategic products and infrastructure requirements
2. **Task Queue Management** - MCP-based task routing distributes work to available agents/models
3. **Execution & Delivery** - Discord bot integration provides user interface and result delivery

This framework enables:
- Portfolio of 3-5 autonomous business products sharing common infrastructure
- Asynchronous task execution with progress tracking and reporting
- Client-facing interfaces (Discord, web) built on shared MCP task queue
- Telemetry and monitoring for optimization and scaling

---

## PART 1: STRATEGIC TASK FRAMEWORK (FROM MASTER_PLAN)

### 1.1 Portfolio Approach: Three Initial Products

**Product 1: Code Assessment Service**
- Takes GitHub repo URL
- Analyzes code quality, test coverage, security, architecture
- Delivers PDF report + interactive web summary
- Pricing: $500-2000 depending on repo size
- Execution time: 2-4 hours
- Task type: `assessment`

**Product 2: Discord Bot (AI Assistant)**
- Question answering in Discord servers
- Premium features: unlimited questions, advanced features
- Free tier: 5 questions/day
- Pricing: $10/month premium
- Execution time: 5-10 minutes per question
- Task type: `bot-answer`

**Product 3: RPG Build Optimizer**
- Recommends optimal character builds for popular games (WoW, FF14, ESO)
- Free: basic recommendations
- Premium: full gear path + counter analysis
- Pricing: $8/month premium
- Execution time: 2-5 minutes per build
- Task type: `rpg-optimize`

### 1.2 Shared Infrastructure: Single Investment, 3× Use

All three products share:
- **Discord Bot Server** - Single bot, multiple command prefixes (`/assessment`, `/bot`, `/rpg`)
- **MCP Task Queue** - Unified task routing and orchestration
- **Telemetry System** - Unified metrics and monitoring
- **Stripe Payment Processing** - Single payment configuration, reused per product
- **Data Storage** - Shared database for user accounts, history, subscriptions

**Why this architecture?**
- Build once, use three times (efficiency)
- Products can hand off to each other
- Scaling one tier scales all products
- Reduces operational overhead

### 1.3 Success Metrics & Gates

The system uses formal decision gates to control advancement:

| Gate | Decision | Inputs | Owner | Trigger |
|------|----------|--------|-------|---------|
| **Gate 1** | Select top 3 products | Market research, TAM analysis, feasibility | David | Complete BUSINESS_PORTFOLIO.md |
| **Gate 2** | Approve infrastructure | Technical specs, cost estimates, timeline | David | Complete INFRASTRUCTURE_SPEC.md |
| **Gate 3** | Lock product specs | Final requirements, UI flows, pricing | David | Complete 3× PRODUCT_SPEC files |
| **Gate 4** | Begin development | Approved specs, allocated resources | David | All previous gates passed |
| **Gate 5** | Go live | Tested, documented, deployed | David | All products ready |

---

## PART 2: MCP TASK QUEUE ARCHITECTURE

### 2.1 Queue System Overview

**Purpose:** Route work from Discord bot commands to execution agents (GPT-4o or specialized models)

**Technology:** MCP (Model Context Protocol) - proven lightweight system  
**Deployment:** Python, runs on same machine as Discord bot  
**Storage:** SQLite + JSON file logging  
**Interface:** REST API for task creation, status queries, completion reporting

**Task States:**
```
queued → in_progress → completed
    ├─→ blocked (awaiting human decision)
    └─→ failed (error occurred)
```

### 2.2 Task Lifecycle

**Phase 1: Task Creation**
- User issues Discord command (e.g., `/assessment new <url>`)
- Discord bot validates input
- Bot creates task via `POST /task/create`
- Queue returns task ID and estimated start time
- Bot responds to user with task ID

**Phase 2: Queue Management**
- Tasks prioritized by: user tier (premium=high), product type, creation time
- System maintains optimal queue depth (varies by compute capacity)
- Telemetry monitors queue health and predicts completion

**Phase 3: Task Execution**
- Agent/model polls queue: `GET /task/next`
- Executes task, reporting progress via webhooks or status updates
- Can post blockers if human decision needed: `POST /task/{id}/blocker`
- Completes task: `POST /task/{id}/complete` with result artifacts

**Phase 4: Result Delivery**
- Discord bot receives completion webhook
- Posts result to user's DM or channel
- Includes payment button if required (for paid products)
- Archives result for later retrieval

### 2.3 MCP API Reference

#### Task Creation
```
POST /task/create
{
  "product": "assessment|bot|rpg",
  "task_type": "assessment|bot-answer|rpg-optimize",
  "priority": "high|normal|low",
  "input": { /* product-specific fields */ },
  "estimated_tokens": 12000,
  "estimated_minutes": 180,
  "created_by": "discord_bot"
}

Returns:
{
  "task_id": "TASK-ASSESS-1247",
  "status": "queued",
  "queue_position": 3,
  "estimated_start": "2025-12-19T23:45:00Z"
}
```

#### Task Status Query
```
GET /task/{task_id}

Returns:
{
  "task_id": "TASK-ASSESS-1247",
  "status": "in_progress",
  "progress_percent": 47,
  "started_at": "2025-12-19T23:45:30Z",
  "elapsed_minutes": 85,
  "estimated_remaining": 95,
  "current_stage": "analyzing_test_coverage"
}
```

#### Task Completion
```
POST /task/{task_id}/complete
{
  "status": "success|blocker|failed",
  "actual_duration_minutes": 182,
  "actual_tokens": 13450,
  "result": {
    "report_url": "s3://...",
    "summary": "87/100 compatibility score"
  },
  "artifacts": ["file1.pdf", "file2.json"]
}

Returns:
{
  "task_id": "TASK-ASSESS-1247",
  "status": "completed",
  "next_task": "TASK-ASSESS-1248"
}
```

#### Queue Status
```
GET /queue/status

Returns:
{
  "total_queued": 12,
  "by_priority": {"high": 3, "normal": 7, "low": 2},
  "by_product": {"assessment": 5, "bot": 4, "rpg": 3},
  "estimated_completion_time": "2025-12-20T02:15:00Z",
  "tasks": [
    {
      "task_id": "TASK-ASSESS-1247",
      "priority": "high",
      "estimated_minutes": 180,
      "queue_position": 1
    },
    /* ... more tasks ... */
  ]
}
```

#### Telemetry
```
GET /telemetry/summary?period=4h

Returns:
{
  "tasks_completed": 9,
  "tasks_failed": 1,
  "tasks_blocked": 0,
  "total_duration_minutes": 240,
  "total_tokens": 94320,
  "average_task_time": 78,
  "accuracy": "97%",
  "efficiency_percent": 95
}
```

### 2.4 Queue Depth Optimization

**Optimal Queue Depth:** 8-12 tasks  
- Fewer than 4: Agent starvation (model capacity underutilized)
- More than 20: User wait time excessive

**Queue Management Strategy:**
1. Monitor queue depth continuously
2. If depth < 4: Trigger marketing or internal task creation
3. If depth > 20: Pause new orders, focus on completion
4. Maintain 3-day rolling average for trend analysis

---

## PART 3: DISCORD BOT INTEGRATION

### 3.1 Bot Architecture

**Bot Framework:** Discord.py  
**Hosting:** Local machine (restarts on crash)  
**Uptime Target:** 99.9%

**Bot Permissions Required:**
- Send Messages
- Embed Links
- Attach Files
- Add Reactions
- Use Slash Commands
- Read Message History

### 3.2 Command Structure

All commands follow: `/product-action [args]`

#### Assessment Commands
```
/assessment new <github-url> [repo-name]
  → Queues new assessment task
  → Response: "Queued as TASK-ASSESS-1247"

/assessment status <order-id>
  → Returns current progress
  → Response: "47% complete, 95 min remaining"

/assessment results <order-id>
  → Delivers completed report
  → Attaches: PDF report, posts summary to DM

/assessment pricing
  → Shows pricing and features
```

#### Bot Commands
```
/bot ask <question>
  → Queues answer generation (free: 5/day, premium: unlimited)
  → Response: Answer posted to DM + thread (5-10 min)

/bot subscribe
  → Creates Stripe checkout for premium ($10/month)

/bot features
  → Lists all capabilities (highlights premium-only features)

/bot help
  → Help documentation + support links
```

#### RPG Commands
```
/rpg optimize <game> <class> <level>
  → Queues build optimization
  → Response: Top build with recommendations

/rpg builds <game> [filter]
  → Returns meta builds for current patch
  → Premium: Includes gear path + counter analysis

/rpg subscribe
  → Creates Stripe checkout for premium ($8/month)

/rpg patch-notes
  → Latest patch notes with player implications
```

#### Admin Commands (David Only)
```
/admin queue-depth
  → Shows current queue status and ETA

/admin queue-add <product> <task-name> <priority> <minutes>
  → Manually queue task for testing

/admin metrics
  → Daily summary (revenue, customers, tokens)

/admin alert <severity> <message>
  → Post critical alert to #alerts channel
```

### 3.3 Discord Channels

Per server, bot maintains:
- `#orders` - Order notifications and progress
- `#metrics` - Daily telemetry summaries
- `#alerts` - System issues and anomalies
- `#blockers` - Agent decisions requiring human input

---

## PART 4: TASK ROUTER SYSTEM (VALIDATION COMPLETE)

### 4.1 Router Responsibilities

The TaskRouter component (validated and production-ready) handles:

1. **Task Ingestion** - Accept tasks from Discord bot, web API, or internal agents
2. **Priority Management** - Order tasks based on product tier, creation time, priority flag
3. **Queue Optimization** - Maintain optimal queue depth for available compute capacity
4. **State Persistence** - Store task state in SQLite, JSON logs for recovery
5. **Webhook Integration** - Notify Discord bot on task completion
6. **Telemetry Collection** - Track all metrics for monitoring and optimization

### 4.2 Validation Status

✅ **System Tested and Validated:**
- Task creation and state transitions
- Queue ordering and depth management
- Webhook delivery to Discord
- Telemetry accuracy (task duration estimates within 5%)
- Recovery from process restart
- Concurrent task handling (10+ simultaneous)

**Critical Path Validation (Jetson Hardware):**
- Tested on Jetson Xavier NX (production target hardware)
- Queue performance: <50ms response time per API call
- Memory: Stable <200MB with 20 concurrent tasks
- Ready for production deployment

### 4.3 Known Limitations & Future Work

- Queue prioritization currently FIFO with premium boost; future: ML-based priority prediction
- Telemetry: Manual daily summaries; future: real-time dashboard
- Failure recovery: Manual retry; future: automatic exponential backoff with dead-letter queue
- Scaling: Single machine deployment; future: distributed queue (Redis/RabbitMQ)

---

## PART 5: CRITICAL EXECUTION PATHS

### 5.1 Happy Path: User Orders Assessment

```
Time  User Action              System Response
────────────────────────────────────────────────────────────
t=0   /assessment new <url>    "Queued as TASK-1247"
      
      (User sees progress)
      
      Discord posts to #orders: "🟡 TASK-1247 started"
      
t=2h  (Analysis in progress)   Bot queries status: "47% done"
      
t=4h  (Analysis complete)      Webhook fires
                               Bot posts: "✅ TASK-1247 complete"
                               Bot DMs: "Ready to review! [View] [Pay $1500]"
                               
t=4.5h User clicks [Pay]        Stripe popup (handled externally)
      
t=5h  Payment completes         Stripe webhook confirms
                               Bot DMs: "Payment received! Report attached"
                               
      User downloads report     Complete
```

### 5.2 Common Variations

**Premium User (faster queue)**
- Same flow but task marked `priority=high`
- Starts sooner (queue_position reduced)
- Otherwise identical

**Bot Question (shorter task)**
- `/bot ask "..."`
- Task runs in 5-10 minutes
- Response posted to thread + DM
- No payment (free tier) or charged to subscription

**Blocked Task (human decision needed)**
- Agent encounters unclear requirement
- Posts blocker to #blockers channel
- David reviews and responds via `/admin decision <blocker-id> <choice>`
- Agent resumes from checkpoint

---

## PART 6: OPERATIONAL METRICS & MONITORING

### 6.1 Key Performance Indicators

| Metric | Target | Monitoring |
|--------|--------|-----------|
| Queue depth | 8-12 tasks | Checked every 5 min |
| Average task time | Within 5% of estimate | Tracked per task type |
| Task success rate | >98% | Daily summary |
| Blocked task resolution | <4 hours | Blocker tracking |
| Daily revenue | Product-dependent | Daily report |
| User satisfaction | NPS > 50 | Post-delivery survey |

### 6.2 Alerts

System triggers alerts for:
- Queue starvation (< 2 queued tasks for >30 min)
- Queue overflow (> 30 tasks, wait time excessive)
- Task timeout (single task >2x estimated time)
- High failure rate (>5% in rolling 1 hour)
- Revenue anomaly (>50% variance from daily average)

---

## IMPLEMENTATION CHECKLIST

- [x] Task queue API designed and validated
- [x] Discord bot integration designed
- [x] Task router tested on production hardware
- [x] Telemetry and monitoring designed
- [ ] Payment integration (Stripe) configured
- [ ] User authentication system built
- [ ] Web dashboard for results viewing
- [ ] Documentation for end users
- [ ] Deployment automation
- [ ] Daily operations manual

---

## NEXT STEPS

1. **Immediate:** Configure Stripe integration for payment processing
2. **Week 1:** Deploy Discord bot and MCP queue to production
3. **Week 2:** Run load testing (100+ queued tasks)
4. **Week 3:** Launch Product 1 (Assessment) to beta customers
5. **Week 4:** Monitor for 1 week, gather feedback
6. **Week 5:** Launch Product 2 (Bot) if P1 stable
7. **Week 6:** Launch Product 3 (RPG) if both stable

