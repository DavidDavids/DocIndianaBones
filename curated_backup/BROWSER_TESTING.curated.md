<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/BROWSER_TESTING.md
PROCESSED: 2026-01-17T04:30:17.379540
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), memory/testing (0.60), agent/architecture (0.40)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Browser Testing for HaiberDyn Operations Center

## The WSL Browser Challenge

**Why Windows browsers can't be controlled from WSL:**
- Playwright uses IPC (inter-process communication) to control browsers
- WSL and Windows have separate process spaces - IPC pipes don't cross the boundary
- Remote debugging ports (CDP) aren't accessible from WSL to Windows processes

**The Simple Solution:**
Just open your Windows browser and navigate to http://localhost:5000 manually!

## Quick Manual Testing Checklist

### ✅ All Current Issues FIXED - Test These:

1. **Agent Name Uniqueness** ✅
   - Go to Agents page
   - Try creating agent named "EchoOne" (should reject with error)
   - Create agent with unique name (should succeed)

2. **Memories Show Agent Names** ✅  
   - Go to Memories page
   - Memory cards should show "🤖 AgentName" (not agent-id)
   - Example: Should see "🤖 EchoOne" instead of "🤖 agent-de2551e0"

3. **Operations Page Layout** ✅
   - Go to Operations page
   - Service Configurations section should show:
     - Maximum 5 config items per card
     - "+N more config items..." message if more exist
     - No horizontal scrolling
     - Clean vertical layout

4. **Role-Based Access** ✅
   - Create User page should have Role dropdown
   - Options: "Admin - Full access" and "User - Read-only"
   - Users table should show role column

5. **Existing Users**
   - admin (admin role)
   - david (admin role) - Password: SecurePass123!
   - testuser (user role) - Password: TestPass123!

6. **Existing Agent**
   - EchoOne (agent-de2551e0)
   - Model: qwen2.5-coder
   - API Key: ema_YWdlbnQtZGUyNTUxZTB8ZGYxM2VhNjQ1ZGRkNDExM3xaemhrK01PMXZiK0pDSU1WSE1nb2dRPT0=

## Automated Testing (Headless)

We have Playwright tests that work perfectly in headless mode:

```bash
# Quick screenshot test of all pages
.venv/bin/python test_fixes.py

# Detailed test with validation
.venv/bin/python test_detailed.py

# Check screenshots folder
ls -lh screenshots/
```

Screenshots are saved for review:
- memories_fixed.png
- operations_fixed.png  
- users_after.png
- etc.

## For Future: Native Windows Playwright

If you want automated browser control in Windows:

1. Install Python on Windows (not WSL)
2. Install Playwright: `pip install playwright`
3. Install browsers: `playwright install chromium`
4. Run tests from Windows PowerShell/CMD
5. Browsers will be fully controllable

But honestly, manual testing in your browser works great for development!

## Testing URLs

- Login: http://localhost:5000
- Dashboard: http://localhost:5000/dashboard
- Users: http://localhost:5000/users
- Agents: http://localhost:5000/agents
- Memories: http://localhost:5000/memories
- Operations: http://localhost:5000/operations
- Backup: http://localhost:5000/backup

All services are accessible from Windows browsers since they're bound to 0.0.0.0 in Docker.

