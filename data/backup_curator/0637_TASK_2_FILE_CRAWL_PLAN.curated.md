<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs_Reorganized/TASK_2_FILE_CRAWL_PLAN.md
PROCESSED: 2026-01-17T16:55:28.879182
NOTE: Original source file may no longer exist at this location.
-->

# TASK 2: FILE-BY-FILE CRAWL PLAN

> **TAGS**: memory/implementation (1.00), operations/deployment (0.80), security/governance (0.20)

> **TYPE**: detail

# TASK 2: FILE-BY-FILE CRAWL PLAN
**Date:** December 19, 2025  
**Purpose:** Map all HaiberDyn_Docs files to reorganized topic structure  
**Total Files to Process:** 21 root-level + subfolders (architecture/, operations/, governance/)

---

## TOPIC MAPPING STRUCTURE

### Confirmed 5 Layers + 2 Expansions:
1. **1_PHILOSOPHY** - Core principles and values
2. **2_PROCESS** - Development methodology and stages
3. **3_ECONOMICS** - Cost analysis and business metrics
4. **4_EVOLUTION** - Agent operating model and collaboration
5. **5_TEMPORAL_AWARENESS** - Knowledge management and cutoff awareness
6. **6_SECURITY_AND_CONFIDENTIALITY** - Security governance (NEW - extracted)
7. **7_DECISION_FRAMEWORK_AND_GATES** - Product development template (NEW - expanded)

---

## ROOT-LEVEL FILES CRAWL PLAN (21 files)

### LOCKED CORE DOCUMENTS (Keep as-is, extract into topics)
These 8 files contain all business-level strategy. Extract content into topic folders.

| File | Current Size | Primary Topic | Secondary Topics | Status | Notes |
|------|--------------|--------|----------|--------|-------|
| **MASTER_PLAN.md** | 1402 lines | 1_PHILOSOPHY | 2_PROCESS, 3_ECONOMICS, 4_EVOLUTION, 7_DECISION_FRAMEWORK | ⏳ NEEDS REVIEW | Contains mixed content - known pollution. Requires careful extraction. Lines 1-100 strategy OK. Audit remainder. |
| **BUSINESS_PORTFOLIO.md** | 356 lines | 3_ECONOMICS | 7_DECISION_FRAMEWORK | ✅ READY | Gate 1 output. Business strategy. Extract economic data + decision framework sections. |
| **PHASE_1_SELECTION.md** | ? lines | 2_PROCESS | 3_ECONOMICS, 7_DECISION_FRAMEWORK | ✅ READY | Gate 2 output. Timeline + process. Extract stage planning + success criteria. |
| **INFRASTRUCTURE_SPEC.md** | ? lines | 2_PROCESS | 6_SECURITY_AND_CONFIDENTIALITY | ✅ READY | Gate 3 output. Technical architecture. Extract process specs + security requirements. |
| **PRODUCT_SPEC_1_AUXILIUM.md** | ? lines | 2_PROCESS | 3_ECONOMICS | ✅ READY | Gate 4 output. Product specifications. Extract process definition + pricing model. |
| **DOCUMENTATION_GOVERNANCE.md** | ? lines | 7_DECISION_FRAMEWORK | 1_PHILOSOPHY | ✅ READY | Governance rules for documentation (meta but strategic). Extract framework rules. |
| **CONTEXT_LOADER.txt** | 225 lines | Multiple | See Note | ⚠️ POLLUTED | Contains business framework + task items. Extract task items (already done in Task 1). Keep framework content. |
| **SESSION_CONTEXT.md** | ? lines | OPERATIONS | N/A | ⏳ REVIEW | Status doc (task-level). Should move to operations/. Don't extract into reorganized. |

---

### FRAMEWORK GOVERNANCE DOCUMENTS (Core framework - extract to topics)

| File | Current Size | Primary Topic | Secondary Topics | Status | Notes |
|------|--------------|--------|----------|--------|-------|
| **END_TO_END_PRODUCT_DEVELOPMENT.md** | 645 lines | 7_DECISION_FRAMEWORK | 2_PROCESS, 1_PHILOSOPHY | ✅ READY | CRITICAL: This is the Decision Framework Template. 7 stages with gates. Extract all into 7_DECISION_FRAMEWORK folder. |
| **AI_AGENT_COLLABORATION_FRAMEWORK.md** | ? lines | 4_EVOLUTION | 7_DECISION_FRAMEWORK | ✅ READY | Agent roles + collaboration model. Extract into 4_EVOLUTION folder. |
| **AGENT_EVOLUTION_MANIFESTO.md** | ? lines | 4_EVOLUTION | 2_PROCESS | ✅ READY | Prototype vs. Production distinction. Extract into 4_EVOLUTION folder. |
| **TANGENT_CAPTURE_PROTOCOL.md** | ? lines | 7_DECISION_FRAMEWORK | 2_PROCESS | ✅ READY | Systematic tangent capture. Extract into 7_DECISION_FRAMEWORK folder (execution template). |
| **TANGENT_LOG.md** | ? lines | OPERATIONS | N/A | ⏳ REVIEW | Living log of discovered paths (task-level tracking). Don't extract into reorganized. |
| **TEMPORAL_AWARENESS.md** | ? lines | 5_TEMPORAL_AWARENESS | 4_EVOLUTION | ✅ READY | Knowledge cutoff + temporal awareness. Extract all into 5_TEMPORAL_AWARENESS folder. |
| **COST_OF_CHANGE_FRAMEWORK.md** | ? lines | 3_ECONOMICS | 1_PHILOSOPHY | ✅ READY | NIST research + economic analysis. Extract all into 3_ECONOMICS folder. |

---

### SUPPORTING GOVERNANCE DOCUMENTS (Extract selectively)

| File | Current Size | Primary Topic | Secondary Topics | Status | Notes |
|------|--------------|--------|----------|--------|-------|
| **SESSION_REFRESH_PROTOCOL.md** | ? lines | OPERATIONS | N/A | ⏳ REVIEW | Session management procedure (task-level). Don't extract. Review if it contains strategic governance. |
| **GOVERNANCE_FRAMEWORK_README.md** | 255 lines | 7_DECISION_FRAMEWORK | Multiple | ✅ READY | Navigation guide. Extract overview section into 7_DECISION_FRAMEWORK as "Index". |
| **CODING_STANDARDS.md** | ? lines | 4_EVOLUTION | 2_PROCESS | ✅ READY | Development standards. Extract into 4_EVOLUTION folder. |
| **DEVELOPMENT_GOVERNANCE_FRAMEWORK_SUMMARY.md** | ? lines | 7_DECISION_FRAMEWORK | Multiple | ✅ READY | Summary of governance framework. Extract overview + structure into 7_DECISION_FRAMEWORK. |
| **CONSOLIDATION_MATRIX.md** | 241 lines | OPERATIONS | N/A | ⏳ MOVE | Documentation consolidation tracking (meta task-level doc). Move to operations/ folder formally. Don't extract content into reorganized. |
| **PORTFOLIO_TASKING_LOOP.md** | 228 lines | OPERATIONS | 2_PROCESS | ⏳ REVIEW | Build execution + tasking loop (task-level details). Might belong in operations/ not reorganized. Review in Task 5. |

---

## SUBFOLDER CRAWL PLAN

### architecture/ subfolder (12 files)
**Status:** Requires evaluation per your instructions (business-level vs. design-level for Substrate project)

Files to review:
- AGENT_HIERARCHY.md - Belongs to 4_EVOLUTION? Or Substrate project docs?
- GOVERNANCE_MODEL.md - Extract to 7_DECISION_FRAMEWORK?
- ARCHITECTURE_OVERVIEW.md - Extract to 2_PROCESS?
- SYSTEM_CONSTRAINTS.md - Extract to 6_SECURITY_AND_CONFIDENTIALITY?
- VISION.md - Extract to 1_PHILOSOPHY?
- SUBSTRATE.md - DESIGN-LEVEL? (Substrate project?)
- Others - Evaluate in Task 5

**Action:** Mark for Task 5 review per your instruction

### operations/ subfolder (~40 files)
**Status:** Task-level tracking docs (belongs in operations/, not reorganized)

Files identified:
- AGENT_SESSION_HANDOFF.md (mixed: has architecture that should extract)
- SESSION_*.md files
- PHASE_*.md files
- WEEKLY_SUMMARY.md
- Various task status/tracking docs

**Action:** Review in Task 5 which belong to reorganized vs. should stay in operations/

### governance/ subfolder (1 file)
- MCP_SERVER_READY.md - Extract to 2_PROCESS or 6_SECURITY?

---

## EXTRACTION STRATEGY FOR EACH TOPIC

### 1_PHILOSOPHY Folder (Content Sources)
**From:** MASTER_PLAN.md, THE_VITRUVIAN_PRINCIPLES.md, TEMPORAL_AWARENESS.md, AI_AGENT_COLLABORATION_FRAMEWORK.md
**Consolidate into:**
- `Vitruvian_Principles.md` - Core philosophy (Firmitas, Utilitas, Venustas)
- `Strategic_Vision.md` - Business vision + objectives
- `Agent_Operating_Philosophy.md` - How agents think/operate

### 2_PROCESS Folder (Content Sources)
**From:** END_TO_END_PRODUCT_DEVELOPMENT.md, PHASE_1_SELECTION.md, INFRASTRUCTURE_SPEC.md, TANGENT_CAPTURE_PROTOCOL.md
**Consolidate into:**
- `Product_Development_Stages.md` - 7 stages (Magellan framework)
- `Build_and_Delivery_Process.md` - How to execute
- `Tangent_Capture_Process.md` - How to handle discoveries

### 3_ECONOMICS Folder (Content Sources)
**From:** BUSINESS_PORTFOLIO.md, COST_OF_CHANGE_FRAMEWORK.md, PRODUCT_SPEC_1_AUXILIUM.md, MASTER_PLAN.md (revenue sections)
**Consolidate into:**
- `Cost_of_Change_Economics.md` - NIST framework + analysis
- `Business_Portfolio_Evaluation.md` - 9 businesses scored
- `Pricing_and_Revenue_Models.md` - Pricing strategy

### 4_EVOLUTION Folder (Content Sources)
**From:** AGENT_EVOLUTION_MANIFESTO.md, AI_AGENT_COLLABORATION_FRAMEWORK.md, CODING_STANDARDS.md, architecture/AGENT_HIERARCHY.md
**Consolidate into:**
- `Agent_Operating_Model.md` - Prototype vs. Production
- `Collaboration_Framework.md` - Agent roles + decision authority
- `Development_Standards.md` - Coding + quality standards

### 5_TEMPORAL_AWARENESS Folder (Content Sources)
**From:** TEMPORAL_AWARENESS.md
**Consolidate into:**
- `Knowledge_Cutoff_and_Verification.md` - How to handle knowledge gaps
- `Temporal_Awareness_Protocol.md` - When to verify current reality

### 6_SECURITY_AND_CONFIDENTIALITY Folder (Content Sources)
**From:** MASTER_PLAN.md (Agent Strategic Guidelines), INFRASTRUCTURE_SPEC.md (security requirements), architecture/SYSTEM_CONSTRAINTS.md
**Consolidate into:**
- `Confidentiality_and_IP_Protection.md` - How to handle proprietary data
- `Security_Governance.md` - System-wide security constraints

### 7_DECISION_FRAMEWORK_AND_GATES Folder (Content Sources)
**From:** END_TO_END_PRODUCT_DEVELOPMENT.md, DOCUMENTATION_GOVERNANCE.md, GOVERNANCE_FRAMEWORK_README.md, TANGENT_CAPTURE_PROTOCOL.md
**Consolidate into:**
- `Product_Development_Decision_Framework.md` - 7 gates + decision template
- `Documentation_Governance_Framework.md` - Rules for doc organization
- `Decision_Gate_Checklist.md` - What to evaluate at each gate

---

## CONTENT MAPPING TRACKER

**Purpose:** Track each piece of content as it's moved from source → destination

**Format:**
```
| Source File | Section | Lines | Content Title | Destination Topic | Destination File | Status | Accounted-For |
```

**Location:** Will be maintained in `CONTENT_MAPPING.md` in reorganized folder as work progresses

---

## CRAWL EXECUTION ORDER

1. **PRIORITY 1 (Core Framework):** END_TO_END_PRODUCT_DEVELOPMENT.md → 7_DECISION_FRAMEWORK
2. **PRIORITY 2 (Business Strategy):** MASTER_PLAN.md + BUSINESS_PORTFOLIO.md → all topics
3. **PRIORITY 3 (Governance):** DOCUMENTATION_GOVERNANCE.md, GOVERNANCE_FRAMEWORK_README.md → 7_DECISION_FRAMEWORK
4. **PRIORITY 4 (Agent Model):** AGENT_EVOLUTION_MANIFESTO.md, AI_AGENT_COLLABORATION_FRAMEWORK.md → 4_EVOLUTION
5. **PRIORITY 5 (Economics & Process):** COST_OF_CHANGE_FRAMEWORK.md, INFRASTRUCTURE_SPEC.md, PHASE_1_SELECTION.md → 3_ECONOMICS, 2_PROCESS
6. **PRIORITY 6 (Awareness & Standards):** TEMPORAL_AWARENESS.md, CODING_STANDARDS.md → 5_TEMPORAL_AWARENESS, 4_EVOLUTION
7. **PRIORITY 7 (Architecture Review):** architecture/ folder → Task 5 review
8. **PRIORITY 8 (Operations Review):** operations/ folder → Task 5 review

---

## NEXT STEP: Task 2 Execution

Begin with PRIORITY 1 files and work through systematically, maintaining CONTENT_MAPPING.md as extraction progress.

