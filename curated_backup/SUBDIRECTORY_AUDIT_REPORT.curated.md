<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/SUBDIRECTORY_AUDIT_REPORT.md
PROCESSED: 2026-01-17T04:30:17.449172
NOTE: Original source file may no longer exist at this location.
-->

# Subdirectory Audit & Reorganization Plan

> **TAGS**: operations/documentation (1.00), logic_flows/implementation (0.30), business_vision/governance (0.20)

> **TYPE**: ambiguous

# Subdirectory Audit & Reorganization Plan

**Date:** December 19, 2025  
**Status:** Audit complete, awaiting approval before deletion

---

## Summary

HaiberDyn_Docs currently has 5 subdirectories. Based on governance principles (ORG-level only, no product-specific content), here's what should happen:

| Folder | Status | Action | Reason |
|--------|--------|--------|--------|
| **architecture/** | ⚠️ MIXED | **REVIEW THEN DELETE** | Mostly old ORG agent architecture; Echo-specific parts should move to product repo |
| **automation/** | ❌ DEAD | **DELETE** | Old task automation prompts (Rule 8: dead tracking docs) |
| **deployment/** | ✅ KEEP | **Move to governance/** | DOCKER_GUIDE.md is ORG-level deployment reference |
| **echo/** | ❓ PRODUCT | **MOVE to HaiberDyn/Echo/** | Echo-specific docs should live in product repo, not ORG |
| **pipes/** | ⚠️ MIXED | **REVIEW** | Open WebUI integration - is this ORG platform or Echo product? |

---

## Detailed Analysis

### 1. architecture/ — STATUS: DELETE (with review)

**Contents:**
- ARCHITECTURE_OVERVIEW.md (ORG-level agent ecosystem map)
- ARCHITECTURE_SUMMARY.md (appears to be duplicate/Rule 7 violation)
- AGENT_HIERARCHY.md, AGENT_LIFECYCLE.md (ORG agent patterns)
- COMMUNICATION_MODEL.md, GOVERNANCE_MODEL.md (ORG patterns)
- HaiberDyn_Memory/ folder (44+ files - Echo-specific platform patterns)

**Assessment:**
- **ORG-level content:** ARCHITECTURE_OVERVIEW.md could be reference material, but is it still accurate?
- **Product-specific content:** HaiberDyn_Memory/ is Echo platform content (should move to HaiberDyn/Echo/)
- **Duplicate content:** ARCHITECTURE_SUMMARY.md (Rule 7 violation - delete)
- **Aged:** Docs dated before consolidation; unclear if still maintained

**Recommendation:**
```
❌ DELETE entire folder
   ├─ ARCHITECTURE_OVERVIEW.md (archive if needed)
   ├─ HaiberDyn_Memory/ (move to HaiberDyn/Echo/ repo)
   └─ All others (likely stale, not referenced in core docs)
```

**For David's Review:** Should ARCHITECTURE_OVERVIEW.md be archived as reference? Or fully deleted?

---

### 2. automation/ — STATUS: DELETE (dead docs)

**Contents:**
- COPILOT_AGENT_TASKS_AUTONOMOUS.md
- COPILOT_DIRECT_PROMPT.md
- COPILOT_CLI_PROMPT.md
- COPILOT_FINAL_PROMPT.md
- COPILOT_WORKER_PROMPT.md
- COPILOT_GPT4O_AGENTS_PROMPT.md
- TASKSET_AGENTS_CODING.md
- TASKSET_WEEK_01_GPT4O.md
- MCP_SERVER_READY.md
- Others...

**Assessment:**
- **Rule 8 violation:** These are old task automation docs, completed work tracking
- **Stale:** Dates suggest old phase (TASKSET_WEEK_01, PHASE_B, etc.)
- **Not referenced:** No links in core docs
- **MCP_SERVER_READY.md:** Could be useful, but if it's setup doc, belongs in product repo or HaiberDyn/Substrate/

**Recommendation:**
```
❌ DELETE entire folder
   └─ Exception: If MCP_SERVER_READY.md is current setup guide, 
      move to HaiberDyn/Substrate/ docs
```

**For David's Review:** Should MCP_SERVER_READY.md be kept? Is it still the current setup guide?

---

### 3. deployment/ — STATUS: KEEP (move to governance folder)

**Contents:**
- DOCKER_GUIDE.md (deployment reference)

**Assessment:**
- **ORG-level:** Yes, deployment guidance is org-wide
- **Maintained:** Yes, still relevant
- **Should consolidate:** Could be section in END_TO_END_PRODUCT_DEVELOPMENT.md Stage 7 (deployment), or stay as standalone reference

**Recommendation:**
```
✅ KEEP deployment/ folder
   OR move DOCKER_GUIDE.md to governance/ folder
```

**For David's Review:** Should DOCKER_GUIDE.md stay in separate deployment/ folder, or move to governance/?

---

### 4. echo/ — STATUS: MOVE (product-specific)

**Contents:**
- admin/ (API routes, UI updates)
- agent/ (Echo agent implementation)
- assessments/ (Echo assessment results)
- deployment/ (Echo deployment guides)
- (40+ Echo-specific files)

**Assessment:**
- **Product-specific:** 100% Echo-specific content
- **Should not be in HaiberDyn_Docs:** According to namespace hierarchy, should be in HaiberDyn/Echo/ repo
- **ORG repo vs. Product repo:** ORG-level (HaiberDyn_Docs) should only have governance
- **Large folder:** ~50 files of Echo docs

**Recommendation:**
```
🚚 MOVE entire echo/ folder to HaiberDyn/Echo/docs/
   └─ All 50 files stay, just in product repo instead
```

**Impact:** Zero content loss. Just reorganized into correct namespace.

---

### 5. pipes/ — STATUS: REVIEW (unclear ownership)

**Contents:**
- COMMUNITY_SHARING.md (how to share with Open WebUI community)
- PIPELINE_RULES.md
- GITHUB_README_TEMPLATE.md
- README.md (Open WebUI integration for Echo)

**Assessment:**
- **Echo-specific?** Documentation is for Echo system integration with Open WebUI
- **Community code?** Mentions "community-standard format"
- **ORG-level or product-level?** Seems Echo-specific (deployment aspect)

**Recommendation:**
```
❓ Either:
   A) DELETE (if not maintained/not needed)
   B) MOVE to HaiberDyn/Echo/docs/ (if Echo-specific integration guide)
   C) KEEP as reference (if ORG-wide deployment pattern)
```

**For David's Review:** Is pipes/ still active? Is it Echo-specific or ORG-wide deployment?

---

## Proposed Final Structure

**After cleanup:**

```
HaiberDyn_Docs/
├── [8 core strategy docs]
├── DOCUMENTATION_GOVERNANCE.md
├── CODING_STANDARDS.md
├── SESSION_REFRESH_PROTOCOL.md
├── SESSION_CONTEXT.md
├── CONTEXT_LOADER.txt
│
├── governance/                    (NEW - organize process docs)
│   ├── END_TO_END_PRODUCT_DEVELOPMENT.md
│   ├── AI_AGENT_COLLABORATION_FRAMEWORK.md
│   ├── TANGENT_CAPTURE_PROTOCOL.md
│   ├── TANGENT_LOG.md
│   └── DOCKER_GUIDE.md            (if moved from deployment/)
│
├── operations/                    (KEEP - session history)
│   └── [all current session docs]
│
└── archive/                       (KEEP - historical reference)
    └── [archived docs]
```

**Cleanup actions:**
```
1. ✅ architecture/ → DELETE (archive ARCHITECTURE_OVERVIEW.md if needed)
2. ✅ automation/ → DELETE (keep MCP_SERVER_READY.md for review)
3. ✅ deployment/ → MOVE DOCKER_GUIDE.md to governance/ (delete empty folder)
4. ✅ echo/ → MOVE to HaiberDyn/Echo/docs/
5. ❓ pipes/ → REVIEW (delete or move to Echo)
```

---

## What Needs Your Decision

Before I execute cleanup, please clarify:

1. **ARCHITECTURE_OVERVIEW.md** - Archive or delete?
2. **MCP_SERVER_READY.md** - Still active setup guide? Where should it live?
3. **DOCKER_GUIDE.md** - Keep in separate deployment/ folder or move to governance/?
4. **pipes/** - Active or delete? Echo-specific or ORG-wide?

Once you confirm, I can:
- Delete dead folders
- Move product-specific content to HaiberDyn/Echo/
- Create governance/ folder and organize process docs
- Commit cleanly with detailed WHY messages

---

## Rule Compliance Check

This cleanup enforces:
- ✅ **Rule 7 (No summary-doc cruft):** Deleting ARCHITECTURE_SUMMARY.md duplicate
- ✅ **Rule 8 (Document lifecycle):** Deleting old task automation docs
- ✅ **Governance principle:** ORG-level docs only in HaiberDyn_Docs
- ✅ **Namespace hierarchy:** Product docs in product repos
- ✅ **Zero knowledge loss:** Content moves to correct location, nothing discarded

---

**Awaiting your decisions on the 4 items above, then I'll execute cleanup.**

