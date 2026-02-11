<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/v3/NOTIFICATION_SYSTEM_FEATURE.md
PROCESSED: 2026-01-17T04:30:17.489231
NOTE: Original source file may no longer exist at this location.
-->

# NOTIFICATION SYSTEM FEATURE

> **TAGS**: tools/implementation (1.00), technical_architecture/architecture (0.30), operations/deployment (0.20)

> **TYPE**: detail

# NOTIFICATION SYSTEM FEATURE

**Status**: Planned Feature (Phase 1 Priority)  
**Date**: 2025-12-23  
**Purpose**: Prevent idle time when agent/system needs user decision while user is away  

---

## PROBLEM STATEMENT

**Current bottleneck**: 
- Agent hits decision point and needs user input
- User is away from desk/terminal
- Agent waits idle for hours
- User doesn't know system is blocked
- Productivity gap

**Solution**: 
- Notify user immediately when system needs attention
- Phase 1: Discord webhook (minimum viable)
- Future: Multi-channel (SMS, email, phone, video call)

---

## PHASE 1: DISCORD WEBHOOK NOTIFICATIONS

### Why Discord First?
- ✅ User already has Discord on phone
- ✅ 100% free
- ✅ No backend required
- ✅ No app to build
- ✅ No authentication headaches
- ✅ Plain HTTP from agent/CLI
- ✅ Instant push notifications
- ✅ Minimal viable notification system

### Implementation: Three-Part Setup

#### 1. Discord Webhook Creation
```
Server Settings → Integrations → Webhooks → New Webhook
↓
Copy webhook URL
↓
Store as environment variable: DISCORD_WEBHOOK_URL
```

#### 2. Notification Script
Create `scripts/notify.sh`:
```bash
#!/bin/bash

# notify.sh - Send Discord notification to user
# Usage: ./notify.sh "Message content"

DISCORD_WEBHOOK_URL="${DISCORD_WEBHOOK_URL}"
MESSAGE="${1:-No message provided}"
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

# Format as Discord embed for better readability
PAYLOAD=$(cat <<EOF
{
  "content": null,
  "embeds": [
    {
      "title": "🔔 System Notification",
      "description": "$MESSAGE",
      "color": 3447003,
      "timestamp": "$TIMESTAMP",
      "footer": {
        "text": "HaiberDyn Substrate"
      }
    }
  ]
}
EOF
)

curl -H "Content-Type: application/json" \
     -X POST \
     -d "$PAYLOAD" \
     "$DISCORD_WEBHOOK_URL"
```

#### 3. Agent Integration Points

**When to notify user**:
- [ ] Agent hits a decision point and needs user input (TODO: waiting for human decision)
- [ ] Agent cannot proceed due to missing information
- [ ] Agent encounters an error it can't recover from
- [ ] Agent completes a high-priority task
- [ ] Agent's context budget is running low
- [ ] New constraint/policy change detected
- [ ] Multi-agent conflict detected
- [ ] Task reentry needed (crashed + restarted)

**How to trigger from agent code**:
```python
# In agent task execution
import subprocess

def notify_user(message):
    subprocess.run(
        ["./scripts/notify.sh", message],
        capture_output=True
    )

# Example usage:
try:
    # ... agent work ...
except DecisionNeeded:
    notify_user(f"🛑 Decision needed: {decision_type}\nDetails: {details}")
    # Agent waits or records state and exits
```

**How to trigger from CLI**:
```bash
./scripts/notify.sh "Task complete: Security consolidation finished. Ready for review."
```

**How to trigger from VS Code task**:
```json
{
  "label": "agent-notify-user",
  "type": "shell",
  "command": "./scripts/notify.sh",
  "args": ["Message from agent: ${input:message}"]
}
```

---

## PHASE 2: MULTI-CHANNEL EXPANSION

### Channels to Add (Priority Order)

#### 1. Email (Medium Priority)
- Use Gmail API or SendGrid
- Good for detailed messages
- Async - user reads when ready
- Implementation: 2-3 hours

#### 2. SMS Text (High Priority)
- Use Twilio API ($0.01/message)
- Critical alerts only
- Immediate, personal
- Implementation: 2-3 hours

#### 3. Phone Call (Medium-Low Priority)
- Twilio API voice
- For critical system failures
- Real-time acknowledgment
- Implementation: 3-4 hours

#### 4. Video Call (Low Priority - Future)
- Twilio Video API
- For complex decisions
- Screen sharing capability
- Implementation: 4-5 hours

### Unified Notification Interface

By Phase 2 completion:
```python
from notification_system import NotificationManager

notif = NotificationManager()

# Send to preferred channel
notif.alert(
    title="Decision Needed",
    message="Security consolidation blocked. Need your approval.",
    priority="high",  # high → SMS + Discord, medium → Discord, low → email
    channels=["discord", "sms"],  # or default to user preferences
    requires_response=True,  # Wait for user to acknowledge?
    response_timeout=3600  # seconds
)

# Fallback to alternative channels if first fails
notif.alert_with_fallback(
    title="Critical Error",
    message="System failure detected",
    primary="sms",
    fallback=["discord", "email"]
)
```

---

## NOTIFICATION TYPES & PRIORITIES

### Priority Levels

**🔴 CRITICAL (Immediate action needed)**
- System error, cannot continue
- Security violation detected
- Constraint violation with no recovery
- Channels: SMS + Discord + Email
- Expected response time: ≤ 5 minutes

**🟠 HIGH (Decision needed soon)**
- Agent blocked on TODO item (waiting for human decision)
- Validation needed before proceeding
- Duplicate/conflict detected
- Channels: Discord + Email
- Expected response time: ≤ 1 hour

**🟡 MEDIUM (Attention when convenient)**
- Task milestone completed
- Status update
- Minor decision point
- Channels: Discord
- Expected response time: ≤ 24 hours

**🟢 LOW (FYI only)**
- Background task completed
- Scheduled cleanup finished
- Informational update
- Channels: Discord (optional)
- Expected response time: None

### Notification Types

| Type | Trigger | Priority | Channel | Response? |
|------|---------|----------|---------|-----------|
| Decision Needed | TODO item waiting | HIGH | Discord | Yes |
| Error | Unrecoverable error | CRITICAL | SMS+Discord | Yes |
| Blocked | Missing info/input | HIGH | Discord | Yes |
| Complete | Major task done | MEDIUM | Discord | No |
| Context Low | Token budget critical | CRITICAL | SMS | No |
| Policy Change | New constraint | HIGH | Discord | No |
| Conflict | Multi-agent conflict | CRITICAL | SMS+Discord | Yes |
| Reentry | Agent restarted | MEDIUM | Discord | No |
| Security | Threat/breach detected | CRITICAL | SMS+Email | Yes |

---

## INTEGRATION WITH SUBSTRATE ARCHITECTURE

### Phase 1 Integration Points

**In ACTIVE_WORK_TODO.md**:
- Add `notify_user()` call when marking todo as "waiting for human decision"
- Prevents idle wait - user gets immediate alert

**In Polaris Task System**:
- Task state transitions trigger notifications
- Blocked → notify, Complete → notify, Error → notify

**In Agent Execution Flow**:
- Before entering "await user input" state, notify
- On task reentry after crash, notify with new context

**In Memory Injection Engine**:
- If injected context exceeds budget, notify (requires user decision on priorities)
- If constraints conflict, notify (requires user to resolve)

### Phase 2 Integration Points

**In Substrate Archive**:
- When archiving old documents, send summary email to user
- Multi-hour operations send periodic SMS updates

**In Orchestration Layer**:
- Multi-agent conflict resolution → SMS alert
- Policy violation → SMS immediate response
- System resource exhaustion → Email with details

---

## IMPLEMENTATION ROADMAP

### Phase 1 (This Week - 1 hour setup)
- [ ] Create Discord server channel (2 min)
- [ ] Create Discord webhook (2 min)
- [ ] Store webhook URL securely (5 min)
- [ ] Create `scripts/notify.sh` (10 min)
- [ ] Test notification script (5 min)
- [ ] Document setup in README (10 min)
- [ ] Integrate into agent decision points (20 min)
- [ ] Test end-to-end (agent → Discord) (10 min)

**Effort**: ~1 hour total, high ROI

### Phase 2 (Future - 10-15 hours)
- [ ] Email integration (2-3 hours)
- [ ] SMS integration with Twilio (2-3 hours)
- [ ] Phone call integration (3-4 hours)
- [ ] Unified NotificationManager class (2-3 hours)
- [ ] User preference storage (1-2 hours)
- [ ] Testing all channels (2-3 hours)

**Effort**: ~15 hours total, spread across 2-3 sessions

---

## SECURITY CONSIDERATIONS

### Discord Webhook Security
- Webhook URL is secret (don't commit to git)
- Store as environment variable
- Rotate periodically (Discord allows re-generation)
- Don't include sensitive data in notifications (use generic language)

### Future Security (Phase 2+)
- SMS/Email carry user contact info - require encryption
- Phone/Video calls - require authentication
- Use OAuth for API integrations (Twilio, Gmail)
- Audit notification history (who was notified, when, about what)
- Rate limiting (prevent notification spam)

### Governance Integration
- Notification system itself should respect SECURITY constraints
- Don't notify about topics user lacks authorization for
- Audit trail of all notifications sent
- Compliance with notification policies (quiet hours?)

---

## TESTING STRATEGY

### Phase 1 Testing
```bash
# Test 1: Script directly
./scripts/notify.sh "Test notification"

# Test 2: From Python
python3 -c "
import subprocess
subprocess.run(['./scripts/notify.sh', 'Test from Python'])
"

# Test 3: From agent code
# Run a test agent that hits decision point
# Verify Discord notification received within 2 seconds

# Test 4: Error cases
# Webhook URL invalid → should fail gracefully
# Network down → should retry with backoff
# Message too long → should truncate
```

### Phase 2 Testing (Future)
- Integration tests with Twilio sandbox
- Email delivery tests (test inboxes)
- Phone/video call validation
- Multi-channel failure scenarios
- User preference logic

---

## REFERENCE & FUTURE WORK

**Related to**:
- ACTIVE_WORK_TODO.md (integration point for "TODO: waiting for decision")
- Polaris Task System (task state management)
- Agent Reentry Patterns (notify on restart)
- Governance Framework (notification policies)

**Future exploration**:
- Slack integration (for team notifications)
- PagerDuty integration (for incident management)
- Webhook → HTTP callback to custom service
- Notification dashboard/history
- Do-not-disturb scheduling

---

**Status**: Ready for Phase 1 implementation after user approves  
**Blocker**: None - can be implemented immediately in parallel with other work  
**Priority**: HIGH - solves idle-wait problem immediately  

