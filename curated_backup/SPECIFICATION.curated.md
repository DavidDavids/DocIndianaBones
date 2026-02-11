<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/tools/mcp_servers/polaris/SPECIFICATION.md
PROCESSED: 2026-01-17T04:30:17.502846
NOTE: Original source file may no longer exist at this location.
-->

# Polaris: Technical Specification for GPT-4o Build

> **TAGS**: technical_architecture/architecture (1.00), security/implementation (0.70), operations/deployment (0.30)

> **TYPE**: ambiguous

# Polaris: Technical Specification for GPT-4o Build

**Date:** December 19, 2025  
**Status:** Ready for Implementation  
**Target:** GPT-4o autonomous build session  
**Security Model:** 4-Part Recovery (Digital Confetti + Geographic Distribution)

---

## 1. Architecture Overview

### System Flow (Local-First, Cloud-Backed)

```
Local Master Todo (Source of Truth)
└─ /HaiberDyn/data/polaris/master_todo.json (plaintext, never encrypted locally)
    ├─ Portfolio → Program → Epic → Story → Task hierarchy
    ├─ All statuses (not-started, in-progress, completed, blocked)
    └─ GPT-4o reads/writes here directly

↓ (On sync trigger)

Digital Confetti (Rust Binary)
├─ Read master_todo.json
├─ Bit-interleave with noise using cipher_key pattern
├─ Split into Part A (noisy bits) + Part B (noisy bits)
└─ Both parts are indistinguishable from random data

↓

Cloud Offsite Backup (All US-Based)
├─ Part A → OneDrive (encrypted in transit + at rest by Microsoft)
├─ Part B → Google Drive (encrypted in transit + at rest by Google)
├─ Cipher Key (SSH key format) → Bitwarden vault (encrypted)
└─ Confetti Binary → GitHub (publicly visible, algorithm hidden in compiled code)

↓

Recovery (All 4 parts needed)
├─ Retrieve Part A from OneDrive
├─ Retrieve Part B from Google Drive
├─ Retrieve Cipher Key from Bitwarden vault
├─ Run: confetti-binary restore part_a.bin part_b.bin cipher_key.txt
└─ Output: master_todo.json reconstructed perfectly

Polaris MCP Server
├─ Reads local master_todo.json (always)
├─ Provides 8 MCP tools for hierarchy queries
├─ Never touches cloud (cloud is backup only)
└─ YOU have full visibility + control

GPT-4o Task Execution
├─ Reads: /tasks/definitions/TASK-XXX-details.md (local)
├─ Reads: master_todo.json (local, for context)
├─ Writes: completion status to master_todo.json (local)
└─ Sync daemon handles cloud backup automatically
```

### Key Design Principles

1. **Local First:** master_todo.json lives local, GPT-4o works locally, no latency
2. **Cloud Backup Only:** OneDrive/Google/Bitwarden never hold complete data
3. **Digital Confetti:** Bit-level interleaving makes each part useless alone
4. **Source-or-Binary Protection:** Algorithm hidden, source code geocached physically
5. **4-Part Recovery:** Need all 4 pieces; any single loss = partial recovery only

---

## 2. Digital Confetti Algorithm (Security Foundation)

### Bit-Level Interleaving Cipher

**Purpose:** Split master_todo.json into two parts that are both indistinguishable from random noise.

**Algorithm:**

```
INPUT:
  master_todo.json (binary: 01010101...)
  cipher_key (256-bit: determines which bits go to which part)

PROCESS:
  For each bit in master_todo:
    ├─ cipher_key says: "This bit position goes to Part A"
    │  └─ Part A gets [signal_bit] at this position
    │     Part B gets [random_noise] at this position
    │
    └─ cipher_key says: "This bit position goes to Part B"
       ├─ Part A gets [random_noise] at this position
       └─ Part B gets [signal_bit] at this position

OUTPUT:
  Part A: 50% signal (according to key) + 50% noise = indistinguishable
  Part B: 50% signal (according to key) + 50% noise = indistinguishable

RESULT:
  Part A alone = worthless (doesn't know which bits are signal)
  Part B alone = worthless (doesn't know which bits are signal)
  Both parts + key = perfect reconstruction
```

### Recovery Process

```
INPUT:
  part_a.bin (from OneDrive)
  part_b.bin (from Google Drive)
  cipher_key (from Bitwarden SSH vault)

PROCESS:
  For each bit position in both parts:
    ├─ Ask cipher_key: "Which part has the signal bit here?"
    ├─ If Part A: extract bit from Part A
    ├─ If Part B: extract bit from Part B
    └─ Reconstruct original bit

OUTPUT:
  master_todo.json (100% accurate reconstruction)
```

### Example (8-bit illustration)

```
Original byte: 10110101

Cipher key says: "Part A gets bits [0,1,3,6], Part B gets bits [2,4,5,7]"

Interleaving:
  Part A bit 0: signal_bit(1) | Part B bit 0: noise
  Part A bit 1: signal_bit(0) | Part B bit 1: noise
  Part A bit 2: noise          | Part B bit 2: signal_bit(1)
  Part A bit 3: signal_bit(1) | Part B bit 3: noise
  Part A bit 4: noise          | Part B bit 4: signal_bit(0)
  Part A bit 5: noise          | Part B bit 5: signal_bit(1)
  Part A bit 6: signal_bit(0) | Part B bit 6: noise
  Part A bit 7: noise          | Part B bit 7: signal_bit(1)

Result:
  Part A: 10 1? ?0 ? (looks like random 8-bit data)
  Part B: ?1?1?10? (looks like random 8-bit data)
  
  Only with key + both parts can you recover: 10110101
```

---

## 3. Security Model: 4-Part Recovery Architecture

### The Four Essential Pieces

To reconstruct master_todo.json, attacker must obtain ALL FOUR:

| Piece | Location | Format | Security Notes |
|-------|----------|--------|-----------------|
| **Part A** | OneDrive | Binary blob (looks like noise) | Microsoft encryption in transit + at rest |
| **Part B** | Google Drive | Binary blob (looks like noise) | Google encryption in transit + at rest |
| **Cipher Key** | Bitwarden Vault | SSH key format (disguise) | Encrypted in Bitwarden, only you can decrypt |
| **Source-or-Binary** | GitHub (binary) + Geocached (source) | Compiled Rust binary (algorithm hidden) OR physical thumbdrive (algorithm revealed) | Open source but compiled; source code off-grid |

### Attack Surface Analysis

**Scenario 1: Steal Part A alone**
```
Result: Worthless
Why: 50% signal + 50% noise, no key to determine which is which
Impact: Zero information
```

**Scenario 2: Steal Part B alone**
```
Result: Worthless
Why: 50% signal + 50% noise, no key to determine which is which
Impact: Zero information
```

**Scenario 3: Steal Part A + Part B (but no key)**
```
Result: Worthless
Why: Both parts present, but which bits belong to which?
Impact: Cannot determine signal bits
```

**Scenario 4: Steal Cipher Key alone**
```
Result: Worthless
Why: Key says "take bits 1,2,5,7..." but no data to take from
Impact: Just a roadmap, no data to reconstruct
```

**Scenario 5: Steal Part A + Part B + Key (but no algorithm)**
```
Result: Partially compromised
Why: Have all pieces, but don't know bit-interleaving algorithm
Impact: Could theoretically reverse-engineer from source or binary, but:
  - Binary is Rust-compiled (hard to reverse)
  - Source is physically geocached (need to find it)
  - Requires time + expertise
```

**Scenario 6: Have all 4 pieces**
```
Result: Complete reconstruction possible
Why: All pieces + algorithm = can unlock everything
Impact: Work items fully exposed
Mitigation: This requires:
  ✓ Hacking OneDrive (enterprise cloud)
  ✓ Hacking Google Drive (enterprise cloud)
  ✓ Hacking Bitwarden vault (cryptography)
  ✓ Reverse-engineering Rust binary OR finding geocached thumbdrive
  = Highly coordinated attack across 3 companies + physical search
```

### Why This Works

```
Traditional backup (unencrypted JSON in cloud):
  Steal cloud = lose everything immediately

Traditional backup (single-key encryption):
  Steal cloud + find key = lose everything

Polaris (4-part recovery):
  Steal from cloud #1 = worthless
  Steal from cloud #2 = worthless
  Steal from vault = worthless
  Steal from GitHub = worthless
  Steal all 3 clouds + vault = still need algorithm
  Steal algorithm from GitHub = can try to reverse Rust
  Reverse Rust + find geocached source = complete success
  
  Result: Need 4+ coordinated successes, any ONE can be protected
```

### Storage Locations (US-Based, Geographically Separated)

```
Part A (OneDrive)
  └─ /HaiberDyn/data/polaris/backups/part_a.bin
     Location: Microsoft datacenter (multiple US regions)
     Encryption: Microsoft's AES-256

Part B (Google Drive)
  └─ /HaiberDyn/data/polaris/backups/part_b.bin
     Location: Google datacenter (multiple US regions)
     Encryption: Google's AES-256

Cipher Key (Bitwarden Vault - SSH format disguise)
  └─ Vault entry: "polaris-cipher"
     Displayed as: SSH public key (-----BEGIN SSH PUBLIC KEY-----)
     Actually contains: AES-256 cipher key (encrypted in SSH wrapper)
     Location: Your Bitwarden vault (US-based or self-hosted)

Algorithm (Binary on GitHub)
  └─ /HaiberDyn_Substrate/confetti-rs/target/release/confetti
     Displayed as: Compiled Rust binary, no source code
     Algorithm: Hidden in compiled bytecode (requires reverse engineering)

Algorithm (Source Code - Physical)
  └─ Epoxy-sealed thumbdrive, geocached
     Location: Secret (only you know GPS coordinates)
     Backup: Can rebuild binary if needed
```

---

## 3. Data Model

### JSON Structure (Hierarchical)

File: `/HaiberDyn/data/polaris/work_hierarchy.json`

```json
{
  "version": "1.0",
  "last_updated": "2025-12-19T15:30:00Z",
  "portfolios": [
    {
      "id": "pf-auxilium-001",
      "type": "portfolio",
      "title": "HaiberDyn AI-First Business",
      "description": "Bootstrap AI-autonomous business generating revenue",
      "status": "active",
      "created_at": "2025-12-01T00:00:00Z",
      "programs": [
        {
          "id": "pg-auxilium-eve",
          "type": "program",
          "title": "Auxilium (EVE Online Voice Assistant)",
          "description": "Voice-interfaced AI assistant for EVE Online players",
          "status": "active",
          "created_at": "2025-12-01T00:00:00Z",
          "epics": [
            {
              "id": "ep-phase-1-hardening",
              "type": "epic",
              "title": "Phase 1 - Development Freeze & Security Hardening",
              "description": "Lock down codebase before public beta",
              "status": "in-progress",
              "created_at": "2025-12-18T00:00:00Z",
              "stories": [
                {
                  "id": "st-security-audit",
                  "type": "story",
                  "title": "Security Audit & Hardening",
                  "description": "Add proprietary headers, review for secrets, lock IP",
                  "status": "in-progress",
                  "created_at": "2025-12-18T00:00:00Z",
                  "tasks": [
                    {
                      "id": "TASK-001",
                      "type": "task",
                      "title": "Add proprietary headers to echo_agent Python files",
                      "description": "See TASK-001-details.md for full spec",
                      "status": "completed",
                      "github_issue": 3,
                      "github_labels": ["gpt4o-task", "completed"],
                      "created_at": "2025-12-18T10:00:00Z",
                      "started_at": "2025-12-18T12:00:00Z",
                      "completed_at": "2025-12-18T14:30:00Z",
                      "file_path": "/tasks/definitions/TASK-001-details.md"
                    },
                    {
                      "id": "TASK-002",
                      "type": "task",
                      "title": "Review codebase for secrets/credentials exposure",
                      "status": "in-progress",
                      "github_issue": 4,
                      "github_labels": ["gpt4o-task", "processing"],
                      "created_at": "2025-12-18T10:00:00Z",
                      "started_at": "2025-12-19T09:00:00Z",
                      "file_path": "/tasks/definitions/TASK-002-details.md"
                    },
                    {
                      "id": "TASK-003",
                      "type": "task",
                      "title": "Add proprietary headers to echo_memory Python files",
                      "status": "not-started",
                      "github_issue": 5,
                      "github_labels": ["gpt4o-task", "pending"],
                      "created_at": "2025-12-18T10:00:00Z",
                      "file_path": "/tasks/definitions/TASK-003-details.md"
                    }
                  ]
                },
                {
                  "id": "st-documentation-lock",
                  "type": "story",
                  "title": "Documentation Lock-In & Deployment Readiness",
                  "description": "Lock down docs, verify deployment process",
                  "status": "not-started",
                  "created_at": "2025-12-18T00:00:00Z",
                  "tasks": [
                    {
                      "id": "TASK-004",
                      "type": "task",
                      "title": "Create PROPRIETARY_NOTICE.md",
                      "status": "not-started",
                      "github_issue": 6,
                      "github_labels": ["gpt4o-task", "pending"],
                      "file_path": "/tasks/definitions/TASK-004-details.md"
                    }
                  ]
                }
              ]
            },
            {
              "id": "ep-phase-2-beta",
              "type": "epic",
              "title": "Phase 2 - EVE Beta Launch",
              "description": "Private beta with EVE buddy, feedback cycle",
              "status": "not-started",
              "created_at": "2025-12-18T00:00:00Z",
              "stories": []
            }
          ]
        }
      ]
    }
  ]
}
```

### Status Values
- `not-started` - Queued, ready to start
- `in-progress` - Currently being worked on
- `completed` - Done, will be hidden (but parent stays visible)
- `blocked` - Waiting on external input/decision

### Visibility Rules (Critical)

**When returning hierarchy to user:**

```python
def apply_visibility_rules(hierarchy):
    """
    PORTFOLIO: Always visible (top-level reference)
    PROGRAM: Always visible (current initiative)
    EPIC: Always visible (current phase)
    STORY: Always visible (tactical goals)
    TASK: Hidden if status=completed (clutter reduction, parent stays visible)
    """
    # Implementation in tool: query_hierarchy()
```

---

## 3. MCP Tools (8 Required)

### Tool 1: `query_hierarchy`
**Purpose:** Return full hierarchy with visibility rules applied  
**Input:** `portfolio_id` (optional - default to first active portfolio)  
**Output:** Nested JSON tree with completed tasks hidden

```json
{
  "portfolio": {
    "id": "pf-auxilium-001",
    "title": "HaiberDyn AI-First Business",
    "programs": [
      {
        "id": "pg-auxilium-eve",
        "title": "Auxilium",
        "epics": [
          {
            "id": "ep-phase-1-hardening",
            "title": "Phase 1 - Development Freeze & Security Hardening",
            "progress": "1/7 tasks complete (14%)",
            "stories": [
              {
                "id": "st-security-audit",
                "title": "Security Audit & Hardening",
                "status": "in-progress",
                "progress": "1/3 tasks complete",
                "tasks": [
                  {
                    "id": "TASK-002",
                    "title": "Review codebase for secrets",
                    "status": "in-progress",
                    "github_issue": 4
                  },
                  {
                    "id": "TASK-003",
                    "title": "Add proprietary headers to echo_memory",
                    "status": "not-started",
                    "github_issue": 5
                  }
                ]
              },
              {
                "id": "st-documentation-lock",
                "title": "Documentation Lock-In",
                "status": "not-started",
                "progress": "0/1 tasks started",
                "tasks": [
                  {
                    "id": "TASK-004",
                    "title": "Create PROPRIETARY_NOTICE.md",
                    "status": "not-started",
                    "github_issue": 6
                  }
                ]
              }
            ]
          },
          {
            "id": "ep-phase-2-beta",
            "title": "Phase 2 - EVE Beta Launch",
            "status": "not-started",
            "stories": []
          }
        ]
      }
    ]
  }
}


<!-- BLOCK_SEPARATOR -->

# Tool 1: `query_hierarchy`

> **TAGS**: polaris/implementation (1.00), operations/governance (0.80), tools/integration (0.60)

> **TYPE**: detail

```

### Tool 2: `get_current_context`
**Purpose:** "What am I working on?" Returns parent chain + next steps  
**Input:** None  
**Output:** Plain text summary

```
Portfolio: HaiberDyn AI-First Business
Program: Auxilium (EVE Online Voice Assistant)
Epic: Phase 1 - Development Freeze & Security Hardening [14% complete]
Story: Security Audit & Hardening [IN PROGRESS - 1/3 tasks done]

CURRENT ACTIVE TASK:
  TASK-002: Review codebase for secrets (in-progress)
  GitHub Issue: #4
  Started: 2025-12-19 09:00 UTC

NEXT TASK AFTER CURRENT:
  TASK-003: Add proprietary headers to echo_memory (not-started)
  Blocked by: TASK-002 completion

OTHER QUEUED:
  Story: Documentation Lock-In (0/1 started)
  Story: (next Epic) Phase 2 - EVE Beta Launch (0 tasks queued)
```

### Tool 3: `create_work_item`
**Purpose:** Add new Portfolio/Program/Epic/Story/Task  
**Input:** `type` (portfolio|program|epic|story|task), `title`, `parent_id`, `description`, `optional: github_issue`  
**Output:** New item ID + confirmation

```json
{
  "success": true,
  "item_id": "st-new-story-001",
  "type": "story",
  "title": "New Story Title",
  "parent_id": "ep-phase-1-hardening",
  "message": "Story created and linked to Epic"
}
```

### Tool 4: `update_status`
**Purpose:** Mark item status (not-started|in-progress|completed|blocked)  
**Input:** `item_id`, `new_status`  
**Output:** Confirmation + what changed

```json
{
  "success": true,
  "item_id": "TASK-002",
  "old_status": "in-progress",
  "new_status": "completed",
  "action_taken": "Updated Polaris + GitHub Issue (removed 'processing', added 'completed')",
  "parent_story_progress": "2/3 tasks complete (66%)"
}
```

### Tool 5: `complete_task`
**Purpose:** Mark TASK complete + sync to GitHub  
**Input:** `task_id`  
**Output:** Completion confirmation + next task suggestion

```json
{
  "success": true,
  "task_id": "TASK-001",
  "message": "Task marked complete",
  "github_sync": "Issue #3 labels updated: -processing +completed",
  "parent_story": "Security Audit & Hardening",
  "story_progress": "1/3 done (33%)",
  "next_queued_task": "TASK-002: Review codebase for secrets",
  "archived": true,
  "note": "TASK-001 archived from view, story stays visible"
}
```

### Tool 6: `list_active_stories`
**Purpose:** Show what's actively being worked on (by epic)  
**Input:** `epic_id` (optional)  
**Output:** Array of active stories + task status

```json
{
  "epic_id": "ep-phase-1-hardening",
  "epic_title": "Phase 1 - Development Freeze & Security Hardening",
  "active_stories": [
    {
      "id": "st-security-audit",
      "title": "Security Audit & Hardening",
      "status": "in-progress",
      "progress": "1/3 tasks complete",
      "active_tasks": [
        {
          "id": "TASK-002",
          "title": "Review codebase for secrets",
          "status": "in-progress",
          "github_issue": 4
        },
        {
          "id": "TASK-003",
          "title": "Add proprietary headers to echo_memory",
          "status": "not-started",
          "github_issue": 5
        }
      ]
    }
  ],
  "upcoming_stories": [
    {
      "id": "st-documentation-lock",
      "title": "Documentation Lock-In & Deployment Readiness",
      "status": "not-started",
      "tasks_queued": 1
    }
  ]
}
```

### Tool 7: `show_path_to_root`
**Purpose:** Why are we doing this? Full context chain  
**Input:** `item_id` (Portfolio/Program/Epic/Story/Task)  
**Output:** Full chain from item to Portfolio

```
TASK-002: Review codebase for secrets
    └─ Story: Security Audit & Hardening
        └─ Epic: Phase 1 - Development Freeze & Security Hardening
            └─ Program: Auxilium (EVE Online Voice Assistant)
                └─ Portfolio: HaiberDyn AI-First Business

WHY THIS MATTERS:
We're hardening the codebase before public beta launch so:
  - No credentials exposed in repo
  - IP clearly marked as proprietary
  - Legal notice in place
  - Ready for streamer beta seeding (Jan 27)
```

### Tool 8: `search_by_title`
**Purpose:** Find work items across all portfolios  
**Input:** `query` (text search)  
**Output:** Array of matching items with context

```json
{
  "query": "headers",
  "results": [
    {
      "id": "TASK-001",
      "title": "Add proprietary headers to echo_agent Python files",
      "status": "completed",
      "parent_story": "Security Audit & Hardening",
      "parent_epic": "Phase 1 - Development Freeze & Security Hardening",
      "parent_program": "Auxilium",
      "github_issue": 3
    },
    {
      "id": "TASK-003",
      "title": "Add proprietary headers to echo_memory Python files",
      "status": "not-started",
      "parent_story": "Security Audit & Hardening",
      "parent_epic": "Phase 1 - Development Freeze & Security Hardening",
      "parent_program": "Auxilium",
      "github_issue": 5
    }
  ]
}
```

### Tool 9: `get_simplified_tasks` (Human/LLM Interface)

**CRITICAL:** This tool is for humans, GPT-4o, and other LLMs. It returns tasks in simplified Tasker format, NOT the internal 9-layer model.

**Purpose:** Bridge between internal agent architecture and human-friendly task format  
**Input:** 
- `status` (optional: "not-started", "in-progress", "completed", "blocked")
- `query` (optional: "blocked", "next", "today")
**Output:** Array of tasks in simplified format

**Example Output (Tasker-compatible format):**
```json
{
  "tasks": [
    {
      "id": "TASK-002",
      "title": "Review codebase for secrets",
      "description": "Scan all Python files for API keys, credentials, etc.",
      "steps": [
        "Search for common credential patterns (API keys, tokens)",
        "Check environment variable usage in code",
        "Review third-party integrations for hardcoded secrets",
        "Generate report with findings"
      ],
      "acceptance_criteria": [
        "All Python files in scope scanned",
        "Comprehensive report generated",
        "No false positives reported",
        "Developer can review and prioritize"
      ],
      "blocked_by": [],
      "blocks": ["TASK-003"],
      "estimated_minutes": 45,
      "difficulty": "medium",
      "status": "in-progress",
      "parent_story": "st-security-audit",
      "next_task": "TASK-003",
      "tags": ["security", "urgent"]
    },
    {
      "id": "TASK-003",
      "title": "Add proprietary headers to echo_memory",
      "description": "Add copyright/proprietary headers to all echo_memory Python files",
      "steps": [
        "Create proprietary header template",
        "Identify all echo_memory Python files",
        "Add header to each file",
        "Verify formatting"
      ],
      "acceptance_criteria": [
        "All echo_memory Python files have header",
        "Header matches template exactly",
        "No whitespace issues"
      ],
      "blocked_by": ["TASK-002"],
      "blocks": [],
      "estimated_minutes": 30,
      "difficulty": "easy",
      "status": "not-started",
      "parent_story": "st-security-audit",
      "next_task": null,
      "tags": ["security"]
    }
  ],
  "summary": {
    "total_tasks": 2,
    "by_status": {
      "in-progress": 1,
      "not-started": 1,
      "completed": 0
    },
    "blocked_count": 1,
    "next_recommended": "TASK-002 (current) then TASK-003"
  }
}
```

**Translation Details (see [TASK_SIMPLIFICATION_LAYER.md](TASK_SIMPLIFICATION_LAYER.md)):**
- Internal 9-layer model stored internally
- Simplified format returned to humans/LLMs
- All querying happens on internal format, simplification on output only
- Supports round-trip: simplified → store as internal → query and simplify again

**Validation Checklist:**
- [ ] Simplified format matches Tasker structure
- [ ] No data loss in translation (9-layer → simplified → query)
- [ ] `steps` extracted from execution substeps
- [ ] `acceptance_criteria` extracted from completion criteria
- [ ] `estimated_minutes` derived from token budget (1 min ≈ 500 tokens)
- [ ] `difficulty` inferred from budget size
- [ ] All task IDs, statuses, dependencies preserved
- [ ] Returns array with summary metadata

---

## 4. GitHub Integration

### On Startup
1. Read `/HaiberDyn/data/polaris/work_hierarchy.json`
2. Query GitHub Issues with labels: `gpt4o-task`
3. For each issue: extract TASK ID from title (e.g., "TASK-001")
4. Update Polaris hierarchy with GitHub status:
   - GitHub label `pending` → Polaris status `not-started`
   - GitHub label `processing` → Polaris status `in-progress`
   - GitHub label `completed` → Polaris status `completed`

### Sync Rules
- **One-way read:** Polaris reads GitHub Issue status, updates internally
- **Two-way on complete:** When you mark task complete via Polaris, update GitHub Issue labels
- **Format:** GitHub Issue title format: `TASK-XXX: Description`

### File References
- Each task points to: `/tasks/definitions/TASK-XXX-details.md`
- Each task references: GitHub Issue number (in body or title)

---

## 5. Session Integration

### Start of Session (Manual or Auto)

User in VS Code Copilot Chat asks:
```
@Polaris what am I working on?
```

Polaris returns:
```
Portfolio: HaiberDyn AI-First Business
Program: Auxilium (EVE Voice Assistant)
Epic: Phase 1 - Development Freeze & Security Hardening (14% done)
Story: Security Audit & Hardening (IN PROGRESS - 1/3 tasks)

Active task: TASK-002 (Review codebase for secrets) [started 2 hours ago]

Next: TASK-003 (Add proprietary headers to echo_memory)
Queued: TASK-004, TASK-005 (Documentation stories)

Last session: 2025-12-19 09:00 UTC (5 hours ago)
```

### During Session

```
@Polaris mark TASK-002 complete
```

Response:
```
✅ TASK-002 completed
Story progress: 2/3 tasks done (66%)
Next task: TASK-003 (Add proprietary headers to echo_memory)

Shall I queue this for GPT-4o to pick up?
```

### End of Session

Auto-save: Polaris writes all changes to `/HaiberDyn/data/polaris/work_hierarchy.json`

---

## 6. File Structure

```
/HaiberDyn/tools/mcp_servers/polaris/
├── README.md (this file - user-facing overview)
├── SPECIFICATION.md (this document - for builder)
├── polaris_server.py (MCP server implementation - GPT-4o builds)
├── polaris_tools.py (8 tool implementations - GPT-4o builds)
├── github_sync.py (GitHub API integration - GPT-4o builds)
├── requirements.txt (Python dependencies)
└── README_IMPLEMENTATION.md (POST-BUILD: How to wire it in)

/HaiberDyn/data/polaris/
├── work_hierarchy.json (main file - persisted state)
└── [optional: separate .json files per portfolio if hierarchy gets large]
```

---

## 7. Implementation Notes for GPT-4o

### Confetti Rust Binary (confetti-rs)

**Location:** `/HaiberDyn/tools/mcp_servers/polaris/confetti/`

**Two Executables:**

1. **`confetti split`** - Create backup
   ```bash
   ./confetti split /path/to/master_todo.json cipher_key_hex
   
   Output:
   - /path/to/part_a.bin (Part A)
   - /path/to/part_b.bin (Part B)
   ```

2. **`confetti restore`** - Recover from backup
   ```bash
   ./confetti restore /path/to/part_a.bin /path/to/part_b.bin cipher_key_hex
   
   Output:
   - Stdout: reconstructed JSON (pipe to file if needed)
   ```

**Cipher Key Format:** Hex-encoded 256-bit AES key
```
Example: 3f8a2c4e9b1d7f6a5e2c3b4a8d1f7e9a3c5b6d8e1f2a3b4c5d6e7f8a9b1c2d
```

### Sync Manager (sync_polaris.py)

**Purpose:** Orchestrate local → cloud sync

**Functions:**
- `split_and_sync()` - Encrypt master_todo.json, split, upload parts
- `verify_sync()` - Check all 3 cloud parts uploaded successfully
- `restore_from_cloud()` - Download parts, verify, pass to confetti
- `schedule_sync()` - Run sync hourly/daily (background daemon)

### Master Todo Manager (master_todo_manager.py)

**Purpose:** High-level orchestration

**Functions:**
- `create_task()` - Add Task to master_todo.json + trigger sync
- `complete_task()` - Mark Task complete + trigger sync
- `update_status()` - Generic status update + sync
- `get_current_context()` - Return what you're working on
- `query_hierarchy()` - Show full tree with visibility rules

### Polaris MCP Server (polaris_server.py)

**Purpose:** Provide 8 MCP tools to VS Code / Copilot

**No Changes:** Same 8 tools as before, but reads local master_todo.json instead of GitHub

### Local File Structure

```
/HaiberDyn/data/polaris/
├── master_todo.json (source of truth)
├── cipher_key.encrypted (AES-256 with master passphrase)
├── confetti_pattern.json (bit distribution rules, regenerated from key)
└── backups/ (temporary during sync, then deleted)
    ├── part_a.bin.bak
    └── part_b.bin.bak

/HaiberDyn/tools/mcp_servers/polaris/
├── confetti/
│   ├── Cargo.toml
│   ├── src/main.rs
│   └── target/release/confetti (compiled binary)
├── sync_polaris.py
├── master_todo_manager.py
├── polaris_server.py
└── polaris_tools.py

GitHub (public):
/HaiberDyn_Substrate/confetti-rs/
└── target/release/confetti (binary only, no source)
```

### Workflow: Create & Sync

```
1. User runs: python master_todo_manager.py create_task \
     --type task \
     --title "Research EVE market" \
     --parent story_security_001

2. Python adds to master_todo.json locally

3. sync_polaris.py trigger (scheduled or manual):
   a. Read master_todo.json
   b. Call: confetti split master_todo.json cipher_key_hex
   c. Output: part_a.bin, part_b.bin
   d. Upload part_a.bin → OneDrive
   e. Upload part_b.bin → Google Drive
   f. Verify both uploaded
   g. Delete local temporary files
   h. Log: "Sync complete"

4. GPT-4o reads master_todo.json locally (already has latest)

5. Next day, attacker steals from OneDrive = gets noise
```

### Workflow: Complete & Sync

```
1. GPT-4o completes task in master_todo.json

2. sync_polaris.py trigger:
   a-h. Same as above (split, upload, verify)

3. Polaris MCP server reflects updated status on next query

4. You see: "TASK-001 complete, 2/3 tasks done in Story"
```

### Workflow: Restore from Disaster

```
PC dies. New PC arrives.

1. Download part_a.bin from OneDrive
2. Download part_b.bin from Google Drive
3. Open Bitwarden vault, copy SSH key
4. Extract cipher key from SSH wrapper
5. Run: ./confetti restore part_a.bin part_b.bin cipher_key_hex > master_todo.json
6. Restore master_todo.json to: /HaiberDyn/data/polaris/
7. Continue working

Total time: 5 minutes
Data loss: Zero
```

### Critical Implementation Details

1. **Cipher Key Encryption:** Use AES-256-GCM with master passphrase (PBKDF2 derived)
2. **SSH Key Wrapper:** Confetti outputs cipher key in PEM-format SSH public key (not actually a key, just looks like one)
3. **Bit Distribution:** Use SHA-256(cipher_key) iteratively to determine bit positions (deterministic, same every time)
4. **Noise Generation:** Cryptographically secure random (not Math.random)
5. **Rust Binary:** Strip symbols, use `--release` optimization
6. **No Logging:** Confetti should not log anything (security)
7. **Timestamps:** All ISO 8601 UTC
8. **Error Handling:** Fail loudly if any cloud upload fails; don't proceed



<!-- BLOCK_SEPARATOR -->

# Structured Logging Architecture

> **TAGS**: technical_architecture/implementation (1.00), memory/operations (0.30), security/operations (0.20)

> **TYPE**: detail

### Structured Logging Architecture

**LOCKED REQUIREMENT:** Use `structlog` Python library for all logging. This is NOT optional.

**IMPORTANT:** See [STRUCTURED_LOGGING_GUIDE.md](STRUCTURED_LOGGING_GUIDE.md) for exact implementation patterns. Do NOT improvise.

**Why Structured Logging:**
- Machine-readable JSON output (queryable, not grep-spaghetti)
- Learning loops: Substrate agents can analyze decision patterns
- Observability: Trace failures to root cause without hunting log files
- Performance: Tagged events faster than string formatting
- Consistency: No accidental plain-text logs polluting JSON

**Implementation Details:**

```python
# At module startup
import structlog

structlog.configure(
    processors=[
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.ProcessorFormatter.wrap_for_formatter,
    ],
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger()
```

**Logging Patterns (DO NOT improvise):**

```python
# Task execution start
logger.msg(
    "task_started",
    task_id="TASK-001",
    task_title="Review codebase",
    executor_type="gpt4o",
    budget_tokens=10000,
    timestamp_utc=datetime.utcnow().isoformat(),
)

# Decision points (learning loops feed on these)
logger.msg(
    "decision_point",
    task_id="TASK-001",
    decision="choose_search_strategy",
    options=["semantic", "keyword", "hybrid"],
    chosen="semantic",
    confidence=0.92,
    reasoning="Semantic performs better on similar tasks",
)

# Checkpoints (observability layer)
logger.msg(
    "checkpoint_saved",
    task_id="TASK-001",
    checkpoint_id="ckpt-001-search",
    elapsed_seconds=45,
    progress_percent=33,
    state_hash="abc123def456",  # For resumption verification
)

# Errors (NOT exceptions - structured)
logger.msg(
    "task_failed",
    task_id="TASK-001",
    error_type="FileNotFoundError",
    error_message="Cannot find /path/to/file",
    recovery_action="checkpoint_load",
    recovery_checkpoint="ckpt-001-search",
    impact="task_resumable",
)

# Completion (with metrics)
logger.msg(
    "task_completed",
    task_id="TASK-001",
    status="success",
    elapsed_seconds=180,
    tokens_used=4532,
    checkpoints_saved=3,
    decisions_made=7,
    quality_score=0.95,
)
```

**File Locations:**
- Structured logs (JSON): `/HaiberDyn/data/polaris/logs/polaris-{YYYY-MM-DD}.jsonl`
- One JSON object per line (JSONL format for streaming)
- Rotate daily at UTC midnight
- Keep 30 days of logs (older auto-delete)

**Console Output (Human Readable):**
```python
# Use structlog's ConsoleRenderer for interactive debugging
# But ONLY to stdout, never mixed with JSON logs
import sys
from structlog.dev import ConsoleRenderer

if sys.stdin.isatty():  # Running in terminal
    logger = structlog.wrap_logger(
        structlog.PrintLoggerFactory(file=sys.stdout),
        processors=[ConsoleRenderer()],
    )
```

**Query Pattern (for Substrate learning loops):**
```bash
# All decisions in task TASK-001
jq '.[] | select(.task_id=="TASK-001" and .event_type=="decision_point")' polaris-2025-12-19.jsonl

# All failures and their recovery actions
jq '.[] | select(.event_type=="task_failed")' polaris-*.jsonl

# Performance metrics by task type
jq 'group_by(.task_type) | map({task_type: .[0].task_type, avg_time: (map(.elapsed_seconds) | add / length)})' polaris-*.jsonl
```

**Validation:** Before task completes, GPT-4o MUST NOT create any plain-text .log files. Structured JSON only.

### Testing Checklist

- [ ] Confetti can split 1MB JSON without corruption
- [ ] Confetti can restore from Part A + Part B + Key
- [ ] Part A and Part B individually look like random data
- [ ] SSH wrapper looks like valid SSH public key to casual inspection
- [ ] sync_polaris.py uploads both parts to OneDrive + Google
- [ ] sync_polaris.py verifies uploads before marking complete
- [ ] Master todo manager can create/update/complete tasks
- [ ] Polaris MCP provides all 8 tools
- [ ] Can simulate disaster recovery (delete master_todo.json, restore from parts)
- [ ] Compiled binary has no debug symbols (strip it)
- [ ] Structured logging with `structlog` initialized at all module startups
- [ ] All task events logged to `/HaiberDyn/data/polaris/logs/polaris-{YYYY-MM-DD}.jsonl`
- [ ] No plain-text .log files created (JSON only)
- [ ] Log rotation works: daily file + 30-day retention
- [ ] All decision points include confidence + reasoning (for learning loops)
- [ ] All checkpoints include state_hash (for resumption verification)
- [ ] jq queries work on log files (structured data queryable)

---

## 8. User Workflow Examples

### Example 1: Starting a Sprint

```
User: @Polaris show me phase 1 status
Polaris: [shows hierarchy with progress percentages]

User: What's blocked?
Polaris: [searches for status=blocked items]

User: Queue TASK-003 through TASK-005 for GPT-4o
Polaris: [marks as pending, updates GitHub]
        GPT-4o will see these when it checks pending queue next
```

### Example 2: Context Check Mid-Session

```
User: I'm getting distracted. What am I supposed to be doing?
Polaris: [returns full path + why it matters]

User: Ok, show me next task
Polaris: [returns next in queue with full spec file path]
```

### Example 3: Completion Flow

```
User: I finished reviewing the codebase
Polaris: @Polaris mark TASK-002 complete

Polaris: ✅ Task complete
         Story progress: 2/3 (66%)
         Next: TASK-003
         Should I tell GPT-4o?

User: Yes

Polaris: [updates GitHub labels, adds TASK-003 to pending queue]
         GPT-4o will pick it up on next sync
```

---

## 8. Deployment & Next Steps

### Phase 1: Build (GPT-4o)
1. **confetti-rs** (Rust binary)
   - Bit-interleaving cipher
   - SSH key wrapper for cipher key
   - Split + restore commands

2. **sync_polaris.py** (Python)
   - OneDrive SDK integration
   - Google Drive SDK integration
   - Dropbox SDK integration
   - Part A/B verification

3. **master_todo_manager.py** (Python)
   - CRUD operations on master_todo.json
   - Trigger sync on changes
   - Hierarchy management

4. **polaris_tools.py** (Python)
   - 8 MCP tool implementations
   - Visibility rule engine
   - Query hierarchy with filtering

5. **polaris_server.py** (Python)
   - MCP server implementation
   - Expose 8 tools to VS Code

### Phase 2: Setup (Manual)
1. Create Bitwarden vault entry "polaris-cipher" (SSH format)
2. Generate cipher key (256-bit random)
3. Encrypt cipher key with master passphrase
4. Store cipher_key.encrypted locally
5. Create geocache with source code thumbdrive

### Phase 3: Integration
1. Update `.claude/settings.local.json` to register Polaris MCP
2. Create session-load protocol (auto-invoke on startup)
3. Wire into Copilot Chat
4. Test end-to-end (create, sync, restore)

### Phase 4: Ongoing
1. Run sync daemon hourly
2. Verify cloud uploads daily
3. Keep geocached thumbdrive safe
4. Maintain local backups

---

## 9. Security Summary

**What's Protected:**
- master_todo.json (local plaintext = readable if PC stolen, but cloud backup indecipherable)
- All work items (split across 3 US cloud providers)
- Cipher key (encrypted locally, hidden in SSH wrapper in vault)
- Algorithm (compiled binary + geocached source)

**Assumptions:**
- Microsoft, Google, Bitwarden not compromised simultaneously
- Your master passphrase is strong + you don't forget it
- Geocached thumbdrive remains hidden
- Rust binary hard enough to reverse (engineer + time required)

**Defense-in-Depth:**
```
Attacker needs ANY ONE of:
  ✓ Steal all 3 clouds + reverse binary (hard)
  ✓ Steal all 3 clouds + find geocache (requires detective work)
  ✓ Compromise your PC + find master passphrase (know it off-grid)

Result: Multiple independent defenses, any ONE can be lost
```

---

## 10. Build Readiness

**GPT-4o can now build:**
1. Confetti Rust binary ✅
2. Sync manager Python ✅
3. Master todo manager Python ✅
4. Polaris MCP server Python ✅
5. Local file structure ✅

**You need to do:**
1. Create Bitwarden vault entry for cipher key
2. Generate + store cipher key locally
3. Create geocache with source thumbdrive
4. Set up cloud credentials (OneDrive, Google Drive, Dropbox)

**Architecture is locked. Ready to build.**

