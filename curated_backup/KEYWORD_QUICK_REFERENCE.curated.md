<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/KEYWORD_QUICK_REFERENCE.md
PROCESSED: 2026-01-17T04:30:17.981990
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: logic_flows/implementation (1.00), operations/documentation (0.80), ai_compatibility/testing (0.20)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# KEYWORD QUICK REFERENCE
## Fast Lookup for File Categorization & Search

**Created**: December 31, 2025  
**Purpose**: Quick reference for keyword-based categorization and search  
**Format**: Organized for rapid lookup during file processing

---

## AT-A-GLANCE KEYWORD LISTS

### PHILOSOPHY Keywords
```
readme, overview, vision, mission, principle, philosophy,
strategy, goal, objective, manifesto, design_documentation
```
**Use when**: Files about WHY the system exists, core values, long-term direction

---

### OPERATIONS Keywords
```
workflow, process, procedure, implementation, deployment,
execution, runtime, operation, instruction, guide, how,
task, handoff, setup, quickstart
```
**Use when**: Files about HOW to do things, execution steps, procedures

---

### ECONOMICS Keywords
```
cost, budget, resource, performance, efficiency,
optimization, benchmark, analysis, report, metric
```
**Use when**: Files about resources, costs, ROI, effort estimation

---

### ARCHITECTURE Keywords (Primary)
```
architecture, design, structure, system, component,
module, interface, api, schema, model, framework
```

### ARCHITECTURE Keywords (HaiberDyn-Specific)
```
substrate, polaris, memory, toolshed, agent
```
**Use when**: System design, technical structure, component specifications
**Special**: Default category for .md files (ARCHITECTURE)

---

### SECURITY Keywords (PHASE 1 - Core 10)
```
security, permission, access, confidential, encryption,
privacy, authentication, authorization, credential, secret
```

### SECURITY Keywords (PHASE 2 - Expanded 14)
```
proprietary, network, token, key, cipher, decrypt,
threat, vulnerability, compliance, control, audit,
governance, risk, tls, certificate, password, breach,
compromise, encrypt, api_key, capability, privilege
```

**Combined List (24 keywords)**:
```
security, permission, access, confidential, encryption,
privacy, authentication, authorization, credential, secret,
proprietary, network, token, key, cipher, decrypt,
threat, vulnerability, compliance, control, audit,
governance, risk, tls, certificate, password, breach,
compromise, encrypt, api_key, capability, privilege
```

**Use when**: Files about security, access control, threat models, compliance

---

### TEMPORAL Keywords
```
history, log, timeline, changelog, git,
version, evolution, progress, session, archive,
previous, completion, status, update, phase
```
**Use when**: Files about history, versioning, timelines, session logs
**Special**: Path containing "temporal" gets +100 boost

---

### GOVERNANCE Keywords
```
governance, decision, policy, rule, gate,
framework, document, inventory, classification, index,
placement
```
**Use when**: Files about policy, decisions, governance frameworks, approval processes

---

## QUICK MATCHING GUIDE

### Step 1: Get the file path
```
Example: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/SECURITY_ARCHITECTURE.md
```

### Step 2: Extract filename and path (lowercase)
```
filename: security_architecture.md
path: haiberdyn-authority/security_architecture.md
```

### Step 3: Check keywords (in order of scoring)

**High-Value Checks (score +10 each)**:
- Path contains: `architecture`? → ARCHITECTURE (+10)
- Path contains: `security`? → SECURITY (+10)
- Path contains: `temporal`? → TEMPORAL (+100, special boost)

**Medium-Value Checks (score +5 each)**:
- Filename contains: `architecture`? → ARCHITECTURE (+5)
- Filename contains: `security`? → SECURITY (+5)
- Filename contains: `policy`? → GOVERNANCE (+5)

**Special Case Checks (+50 or +100)**:
- Path contains `docs/v3/`? → ARCHITECTURE (+100)
- Filename like `phase_*.md`? → ARCHITECTURE (+50)
- Path contains `temporal`? → TEMPORAL (+100)

### Step 4: Select highest score category
```
Example Scoring:
  PHILOSOPHY: 0 points
  OPERATIONS: 0 points
  ECONOMICS: 0 points
  ARCHITECTURE: 10 (path) + 5 (filename) = 15 points ← WINNER
  SECURITY: 10 (path) + 5 (filename) = 15 points (tie)
  TEMPORAL: 0 points
  GOVERNANCE: 0 points

Result: ARCHITECTURE (first tie) or use secondary signals
```

---

## SEMANTIC SEARCH QUICK REFERENCE

### Search Task: "Find encryption-related files"

**Primary Keywords**:
- encryption, encrypt, decryption, decrypt

**Secondary Keywords** (same domain):
- cipher, key, tls, certificate, key-management

**Category**: SECURITY (guaranteed)

**Related Categories**: ARCHITECTURE (design), OPERATIONS (procedures), COMPLIANCE (requirements)

---

### Search Task: "Find workflow files"

**Primary Keywords**:
- workflow, process, procedure

**Secondary Keywords** (same domain):
- execution, task, instruction, guide, step

**Category**: OPERATIONS (primary) or ARCHITECTURE (design docs)

---

### Search Task: "Find project strategy/vision"

**Primary Keywords**:
- vision, mission, strategy, goal, principle

**Secondary Keywords**:
- objective, philosophy, manifesto

**Category**: PHILOSOPHY (primary) or ARCHITECTURE (technical vision)

---

## SPECIAL CASES & EXCEPTIONS

### Cross-Category Keywords

**"governance"**:
- In SECURITY context: Access control governance, security policies
- In GOVERNANCE context: Decision framework, approval processes
- **Resolution**: Use path and surrounding keywords to disambiguate

**"risk"**:
- In SECURITY context: Risk assessment, threat modeling
- In GOVERNANCE context: Risk management policies
- **Resolution**: If other security keywords present, use SECURITY

**"compliance"**:
- In SECURITY context: Compliance requirements, audit trails
- In GOVERNANCE context: Compliance policy frameworks
- **Resolution**: If technical details present, use SECURITY

### Default Rules When No Match

1. **Files ending in `.md`** → Default to **ARCHITECTURE**
2. **Files ending in `.py`, `.sh`** → Default to **OPERATIONS**
3. **Everything else** → Default to **ARCHITECTURE**

### File Extension Handling

| Extension | Default Category | Reason |
|-----------|-----------------|--------|
| .md | ARCHITECTURE | Documentation defaults to design |
| .py | OPERATIONS | Code defaults to implementation |
| .sh | OPERATIONS | Scripts are execution |
| .txt | ARCHITECTURE | Text defaults to documentation |
| .json | ARCHITECTURE | Config/data structure |
| .yaml | OPERATIONS | Deployment/runtime configs |

---

## SCORING REFERENCE TABLE

### Path Keyword Scoring
| Keyword Match | Points | Example |
|---------------|--------|---------|
| In full path | +10 | `/architecture/design.md` |
| In filename only | +5 | `design_architecture.md` |
| Special boost: docs/v3 | +100 | `/docs/v3/architecture.md` |
| Special boost: phase_*.md | +50 | `phase_1_analysis.md` |
| Special boost: temporal path | +100 | `/temporal/schedule.md` |

### Category Score Winners (Examples)

```
Example 1: /HaiberDyn-Authority/SECURITY_ARCHITECTURE.md
  ARCHITECTURE: 10 + 5 = 15
  SECURITY: 10 + 5 = 15
  Result: ARCHITECTURE (alphabetically first or use context)

Example 2: /docs/v3/security_model.md
  SECURITY: 10 + 5 = 15
  ARCHITECTURE: 0
  Special boost (docs/v3): +100 for ARCHITECTURE
  Result: ARCHITECTURE (15 < 100+0=100... wait, needs recalculation)
  
  Recalculation:
  ARCHITECTURE: docs/v3 boost = +100
  SECURITY: 10 + 5 = 15
  Result: ARCHITECTURE (100 > 15)

Example 3: /processing/PHASE_2_VALIDATION_CORRECTIONS.md
  OPERATIONS: "PHASE_2" pattern = +5
  ARCHITECTURE: "CORRECTIONS" not matched
  TEMPORAL: "PHASE" = +10, "CORRECTIONS" not matched
  Result: TEMPORAL (10 > 5) OR check content
```

---

## COMMON FILE PATTERNS BY CATEGORY

### PHILOSOPHY Files
```
README.md
VISION.md
MISSION.md
DESIGN_PHILOSOPHY.md
PRINCIPLES.md
STRATEGY_DOCUMENT.md
MANIFESTO.md
PHILOSOPHY.md
```

### OPERATIONS Files
```
SETUP_GUIDE.md
QUICKSTART.md
WORKFLOW.md
PROCEDURE.md
HOW_TO_*.md
DEPLOYMENT_*.md
IMPLEMENTATION_*.md
SETUP_*.sh
```

### ECONOMICS Files
```
COST_ANALYSIS.md
BUDGET_*.md
PERFORMANCE_REPORT.md
RESOURCE_ALLOCATION.md
EFFICIENCY_*.md
COST_OPTIMIZATION.md
```

### ARCHITECTURE Files (Most Common)
```
ARCHITECTURE.md
ARCHITECTURE_*.md
DESIGN.md
SYSTEM_DESIGN.md
COMPONENT_*.md
API_*.md
SCHEMA_*.md
*_ARCHITECTURE.md
*_DESIGN.md
```

### SECURITY Files
```
SECURITY.md
SECURITY_ARCHITECTURE.md
THREAT_MODEL.md
AUTHENTICATION.md
AUTHORIZATION.md
ENCRYPTION.md
COMPLIANCE.md
SECURITY_POLICY.md
```

### TEMPORAL Files
```
TIMELINE.md
HISTORY.md
CHANGELOG.md
SESSION_*.md
ARCHIVE_*.md
VERSION_HISTORY.md
EVOLUTION.md
PROGRESS_*.md
```

### GOVERNANCE Files
```
GOVERNANCE.md
POLICY.md
DECISION_FRAMEWORK.md
RULES.md
APPROVAL_*.md
GOVERNANCE_*.md
POLICY_*.md
```

---

## PYTHON CODE EXAMPLES

### Simple Categorization (Exact Match)
```python
def categorize_file(filepath):
    keywords = {
        'PHILOSOPHY': ['readme', 'vision', 'mission', 'principle'],
        'OPERATIONS': ['workflow', 'procedure', 'deployment', 'execution'],
        'ECONOMICS': ['cost', 'budget', 'efficiency', 'optimization'],
        'ARCHITECTURE': ['architecture', 'design', 'system', 'component'],
        'SECURITY': ['security', 'encryption', 'authentication', 'threat'],
        'TEMPORAL': ['history', 'timeline', 'version', 'changelog'],
        'GOVERNANCE': ['governance', 'policy', 'decision', 'rule']
    }
    
    filepath_lower = filepath.lower()
    scores = {cat: 0 for cat in keywords.keys()}
    
    for category, kwds in keywords.items():
        for keyword in kwds:
            if keyword in filepath_lower:
                scores[category] += 1
    
    return max(scores, key=scores.get)
```

### Score-Based Categorization (Weighted)
```python
def categorize_file_weighted(filepath):
    # Setup same keywords dict
    
    filepath_lower = filepath.lower()
    filename_lower = os.path.basename(filepath).lower()
    scores = {cat: 0 for cat in keywords.keys()}
    
    for category, kwds in keywords.items():
        for keyword in kwds:
            if keyword in filepath_lower:
                scores[category] += 10  # Path match
            elif keyword in filename_lower:
                scores[category] += 5   # Filename match
    
    # Special case boosts
    if 'docs/v3/' in filepath_lower:
        scores['ARCHITECTURE'] += 100
    if 'phase_' in filename_lower:
        scores['ARCHITECTURE'] += 50
    if 'temporal' in filepath_lower:
        scores['TEMPORAL'] += 100
    
    return max(scores, key=scores.get)
```

### Regex Pattern Matching (Fast)
```python
import re

PATTERNS = {
    'PHILOSOPHY': r'readme|vision|mission|principle|philosophy|strategy',
    'OPERATIONS': r'workflow|process|procedure|deployment|execution|operation',
    'SECURITY': r'security|encryption|auth|permission|access|threat|compliance',
    'ARCHITECTURE': r'architecture|design|system|component|module|framework|api',
}

def categorize_regex(filepath):
    filepath_lower = filepath.lower()
    for category, pattern in PATTERNS.items():
        if re.search(pattern, filepath_lower):
            return category
    return 'ARCHITECTURE'  # Default
```

---

## INTEGRATION CHECKLIST

Use this checklist when implementing keyword-based categorization:

- [ ] Have keyword lists loaded (from JSON or code)
- [ ] Implement path-level keyword matching (+10 points)
- [ ] Implement filename-level keyword matching (+5 points)
- [ ] Add special case boosts (docs/v3=+100, phase=+50, temporal=+100)
- [ ] Default to ARCHITECTURE for .md files
- [ ] Default to OPERATIONS for .py/.sh files
- [ ] Handle ties (use secondary signals or alphabetical)
- [ ] Support regex patterns for batch matching
- [ ] Log categorization decisions (for debugging)
- [ ] Periodically review edge cases with human

---

## NOTES FOR NEXT PHASE

**Phase 3 Focus**: Deduplication and fuzzy semantic matching
- These keywords will be used as seed terms for semantic search
- Fuzzy matching to catch variations (e.g., "encrypt" vs "encryption")
- Expand to n-gram matching for compound terms
- Cross-reference graph building

**Future Integration**: Knowledge Tagging System
- Link to KNOWLEDGE_TAGGING_TAXONOMY.md
- Support for topic-based context injection
- Criticality assessment (BLOCKING, HIGH, MEDIUM, LOW)
- Dependency chain tracking

---

**Quick Link**: See [COMPREHENSIVE_KEYWORD_INDEX.md](COMPREHENSIVE_KEYWORD_INDEX.md) for full details


