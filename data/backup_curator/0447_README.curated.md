<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/README.md
PROCESSED: 2026-01-17T16:55:27.064834
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/implementation (1.00), operations/documentation (0.70), state_management/temporal (0.30)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# HaiberDyn Authority - Project Management Structure

This directory contains the authoritative source for HaiberDyn system architecture and implementation.

## Directory Structure

```
HaiberDyn-Authority/
├── WORK_CONTRACT.md          (Rules AI assistant follows - READ EVERY SESSION)
├── ACTIVE_PLAN.md            (What we're doing this session - READ EVERY SESSION)
├── SYSTEM_DESIGN.md          (How the 3-tier system works)
├── README.md                 (this file)
├── PROCESSING_LOG.md         (Audit of previous attempts - to be created)
│
├── LEVEL_1_VISION/
│   ├── SYSTEM_VISION.md      (What does the system DO? - User owns)
│   ├── MAJOR_COMPONENTS.md   (What are the big blocks? - User owns)
│   └── USER_STORIES.md       (How do users interact? - User owns)
│
├── LEVEL_2_ARCHITECTURE/
│   ├── APPROVED_ARCHITECTURE.md (How components connect - AI writes, User approves)
│   ├── COMPONENT_SPECS.md       (Detailed specs per component - AI writes, User approves)
│   ├── TECH_DECISIONS.md        (Why technology choices - AI writes, User approves)
│   └── TRACEABILITY_MAP.md      (Links Level 1 → Level 2 → Level 3)
│
└── LEVEL_3_CODE/
    └── (Actual implementation files with traceable comments)
```

## How To Use This

### For the User:
1. **Read** WORK_CONTRACT.md to understand the rules
2. **Review** ACTIVE_PLAN.md before each session starts
3. **Own** Level 1 files - this is your vision layer
4. **Approve** Level 2 files before implementation proceeds
5. **Test** Level 3 code and provide feedback
6. **Correct** anything that doesn't match your vision

### For the AI Assistant:
1. **Read** WORK_CONTRACT.md at start of EVERY session
2. **Read** ACTIVE_PLAN.md before doing anything
3. **Respect** scope locks - only write in HaiberDyn-Authority/
4. **Ask** when uncertain - escalate before guessing
5. **Commit** frequently - save work offsite
6. **Stop** if told to - no pushback on reversions

## Key Files To Know

| File | Owner | Purpose |
|------|-------|---------|
| WORK_CONTRACT.md | AI + User | Rules for this project |
| ACTIVE_PLAN.md | User (AI reads) | Today's specific work |
| SYSTEM_DESIGN.md | Shared | How the 3-tier system works |
| SYSTEM_VISION.md | User | What the system does |
| APPROVED_ARCHITECTURE.md | AI (User approves) | How it's built |

## Before Any Work Starts

AI Assistant must verify:
- [ ] WORK_CONTRACT.md is read and understood
- [ ] ACTIVE_PLAN.md exists and is approved
- [ ] Git working tree is clean
- [ ] Know which Level and which files allowed
- [ ] Know the specific success criteria

## Red Flags

If you see this, something is wrong:
- Files being created outside HaiberDyn-Authority/
- Multiple levels being worked on in one session
- No commits for more than 30 minutes
- Vague escalation questions
- Work proceeding without ACTIVE_PLAN approval
- Missing proprietary headers on new files

If you see red flags: Say "WORK_CONTRACT VIOLATION" and I stop everything.

## Questions?

Review WORK_CONTRACT.md and SYSTEM_DESIGN.md.  
If still unclear, ask explicitly before proceeding.

