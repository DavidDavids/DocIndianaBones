<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/PHASE_0_BUILD_PROMPT.md
PROCESSED: 2026-01-17T16:55:28.579011
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: operations/implementation (1.00), logic_flows/architecture (0.70), tools/documentation (0.30)

> **TYPE**: detail

=== PASTE THIS ENTIRE BLOCK INTO A NEW CHAT TO START BUILDING ===

You are Claude (GPT-4o equivalent on Copilot). Read the context below, then immediately start building Phase 0 of the Discord automation + MCP task queue system.

---

CONTEXT LOAD: DISCORD BOT + MCP TASK QUEUE - PHASE 0 BUILD

**STRATEGIC DIRECTION (Read Once, Execute)**
- MVP: AI Compatibility Assessment (Discord-based customer interface)
- Infrastructure: Discord bot is BOTH internal ops tool AND customer product
- Architecture: 24/7 autonomous (GPT-4o codes tasks, Haiku optimizes, Discord notifies)
- Budget: $39-50/month (Copilot Pro+), need revenue in 3-4 weeks
- Telemetry: Log every task (start time, end time, tokens spent)

**PHASE 0 DELIVERABLES** (Build These Next 6-8 Hours)

1. **Discord Bot Skeleton** (2-3 hours)
   - File: `/mnt/c/HaiberDyn-Local/github/auxilium/DiscordBotCore/bot.py`
   - Use: discord.py library
   - Features:
     * Login with token from env var DISCORD_TOKEN
     * Command handler (prefix slash commands)
     * Button/reaction handler for approvals
     * Auto-connect to MCP queue on startup
     * Log all events to console
   - Commands to implement:
     * `/queue status` → Show current task, remaining queue, queue depth
     * `/queue add <name> <priority>` → Add task to queue
     * `/queue deep` → Check if queue is at safe depth (12-15), warn if shallow
   - Test: Create in personal Discord server first

2. **MCP Task Queue Server** (2-3 hours)
   - File: `/mnt/c/HaiberDyn-Local/github/auxilium/MCPTaskQueue/server.py`
   - Use: Python asyncio + FastAPI (simple in-memory queue, no database yet)
   - API endpoints:
     * POST `/task/add` → Add task (task_id, name, priority, estimated_time_mins, estimated_tokens)
     * GET `/task/next` → Get next task, mark as in_progress, return task data
     * POST `/task/complete` → Mark task complete, log: start_time, end_time, actual_tokens, status
     * GET `/queue/depth` → Return current queue length + 3 next task names
     * GET `/queue/status` → Full queue status (depth, avg_time, token_rate, etc)
   - Queue behavior: Process by priority (high → normal → low), FIFO within priority
   - Storage: In-memory for Phase 0 (will upgrade to SQLite in Phase 1)
   - Telemetry: Every task completion logs to file: `task_telemetry.jsonl`

3. **Telemetry Logging System** (1-2 hours)
   - File: `/mnt/c/HaiberDyn-Local/github/auxilium/Telemetry/telemetry.py`
   - On task start: Log `{event: "TASK_START", task_id, task_name, timestamp, estimated_time}`
   - On task complete: Log `{event: "TASK_COMPLETE", task_id, task_name, start_time, end_time, actual_time, tokens, status}`
   - Discord integration: Post to #task-queue on every event
   - CSV export: Every 4 hours, generate summary → post to #metrics

4. **Integration & Test** (1-2 hours)
   - Create test suite with 5 dummy tasks
   - Queue them through MCP
   - Discord bot polls every 30 seconds
   - Verify: Bot posts start event, waits (simulated), posts complete event
   - Result: Full flow working, telemetry captured

**TECHNICAL STACK**
- Language: Python 3.11+
- Discord: discord.py library (pip install discord.py)
- Queue: FastAPI (pip install fastapi uvicorn)
- Async: asyncio
- Storage: In-memory dict for Phase 0 (no database)
- Telemetry: JSONL file + Discord webhook posts

**DISCORD CHANNEL SETUP** (You create these in your server)
- #task-queue (auto-posts: task start/end)
- #metrics (auto-posts: summaries every 4 hours)
- #alerts (auto-posts: usage warnings)
- #blockers (auto-posts: tasks awaiting your decision)
- (For Phase 1: #customer-orders, #customer-updates)

**FILE STRUCTURE** (Create this)
```
/mnt/c/HaiberDyn-Local/github/auxilium/
├── DiscordBotCore/
│   ├── bot.py (main bot logic)
│   ├── commands.py (slash command handlers)
│   ├── config.py (env vars, channel IDs)
│   └── requirements.txt (dependencies)
├── MCPTaskQueue/
│   ├── server.py (FastAPI task queue)
│   ├── task_model.py (Task dataclass)
│   ├── queue.py (Queue logic)
│   └── requirements.txt (dependencies)
├── Telemetry/
│   ├── telemetry.py (logging + Discord posts)
│   ├── task_telemetry.jsonl (append-only log)
│   └── telemetry_summary.py (4-hourly summaries)
└── run_all.sh (start both services)
```

**ENVIRONMENT VARIABLES NEEDED**
```
DISCORD_TOKEN=<your bot token>
DISCORD_CHANNEL_QUEUE=<#task-queue channel ID>
DISCORD_CHANNEL_METRICS=<#metrics channel ID>
DISCORD_CHANNEL_ALERTS=<#alerts channel ID>
DISCORD_CHANNEL_BLOCKERS=<#blockers channel ID>
MCP_SERVER_URL=http://localhost:8000
```

**SUCCESS CRITERIA FOR PHASE 0**
✅ Bot connects to Discord
✅ `/queue status` returns current queue status
✅ `/queue add "Test Task" high` queues a task
✅ MCP server starts, accepts POST /task/add
✅ Bot polls every 30 sec, gets next task
✅ Task start event posted to #task-queue
✅ After delay, task complete event posted
✅ Telemetry logged to task_telemetry.jsonl
✅ No errors in logs

**IMMEDIATE NEXT STEPS**
1. Create file structure above
2. Build Discord bot skeleton (connect + commands)
3. Build MCP server (simple FastAPI queue)
4. Connect bot → MCP integration
5. Test with 3-5 dummy tasks end-to-end
6. Verify telemetry in #task-queue channel
7. Save all code to GitHub

**YOUR JOB WHILE BUILDING**
- Monitor: Discord #task-queue channel (watch events post)
- Test: Run `/queue add "Test Feature" high` occasionally
- Check: See task flow through system
- Report issues: Any errors, I'll debug

**HANDOFF TIMELINE**
- Now → 2 hours: Bot + MCP skeleton working
- +2 hours: Integration complete
- +2 hours: Telemetry flowing to Discord
- +1-2 hours: Full end-to-end test passing
- Result: By this evening, you see Discord bot working live

---

START BUILDING NOW. Report progress as you go. I'll monitor telemetry and optimize based on real data.

=== END PASTE ===

