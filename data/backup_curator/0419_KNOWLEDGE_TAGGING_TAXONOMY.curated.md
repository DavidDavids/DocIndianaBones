<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/KNOWLEDGE_TAGGING_TAXONOMY.md
PROCESSED: 2026-01-17T16:55:26.797575
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), security/requirements (0.20)

> **TYPE**: ambiguous

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# KNOWLEDGE TAGGING TAXONOMY
## Authoritative System for Knowledge Organization - December 24, 2025

**Type**: AUTHORITATIVE SYSTEM DESIGN  
**Authority**: Extracted from PHASE_3_KNOWLEDGE_INJECTION_DESIGN.md + user requirements  
**Source**: HaiberDyn/Substrate/docs/v3/PHASE_3_KNOWLEDGE_INJECTION_DESIGN.md  
**Status**: PINNED - Master reference for all tagging decisions

---

## OVERVIEW

Every knowledge chunk (document, section, code, architectural decision) needs structured metadata so:
1. Agents can traverse knowledge graphs automatically
2. Context injection engine knows what's important
3. Machines can read and process knowledge
4. Humans can understand the system

---

## METADATA FIELDS (Required for Every Chunk)

### 1. **ID** (Unique Identifier)

**Format**: `CATEGORY-###-DESCRIPTIVE-NAME`

**Example**: `SECURITY-001-THREAT-MODEL`

**Rules**:
- Immutable (never changes once assigned)
- Globally unique
- Human-readable (descriptive name)
- Machine-parseable (dash-separated)

### 2. **Category** (Knowledge Domain)

**Valid values** (7 core categories):
- `PHILOSOPHY` - Vision, principles, constraints, trade-offs, rationale
- `ARCHITECTURE` - Design patterns, system design, components, integration, scalability
- `OPERATIONS` - Workflows, procedures, execution, monitoring, deployment
- `GOVERNANCE` - Policy, rules, decisions, authority, approval, exceptions
- `SECURITY` - Threat models, vulnerabilities, authentication, encryption, compliance, audit
- `ECONOMICS` - Cost, value, pricing, ROI, effort, timeline, resources
- `TEMPORAL` - Temporal reasoning, scheduling, timelines, dependencies, critical path

### 3. **Type** (Knowledge Kind)

**Valid values**:
- `ARCHITECTURAL` - System design, structure, patterns
- `OPERATIONAL` - How-to, procedures, execution steps
- `COMPLIANCE` - Rules, regulations, audit requirements
- `EDUCATIONAL` - Background, context, learning material
- `RESEARCH` - Investigation findings, analysis, synthesis

### 4. **Criticality** (System Importance)

**Valid values** (ordered):
- `BLOCKING` - System won't work without this knowledge
- `HIGH` - Significant impact if violated
- `MEDIUM` - Important but not system-blocking
- `LOW` - Context or reference material

### 5. **Topics** (Semantic Tags)

**Format**: Array of lowercase keywords with hyphens

**Examples**: `["threat-model", "adversaries", "attack-vectors", "asset-classification"]`

**Standardized vocabulary** (not exhaustive, but consistent across system):

#### Security Domain Topics:
- threat, vulnerability, attack, breach, threat-actor
- permission, authentication, authorization, access-control
- encryption, key-management, data-protection
- compliance, audit, incident, risk, security-policy

#### Operations Domain Topics:
- workflow, procedure, task, execution, step
- scheduling, monitoring, logging, deployment
- debugging, troubleshooting, recovery, runbook

#### Architecture Domain Topics:
- design, pattern, system, component, interface
- integration, scalability, performance, reliability
- data-flow, message-passing, concurrency, distribution

#### Governance Domain Topics:
- policy, rule, decision, authority, responsibility
- approval, exception, escalation, override
- tracking, audit, accountability, transparency

#### Economic Domain Topics:
- cost, value, pricing, investment, return
- effort, timeline, resource, capacity, constraint
- trade-off, optimization, efficiency, waste

#### Philosophy Domain Topics:
- principle, vision, goal, mission, value
- constraint, assumption, boundary, trade-off
- rationale, justification, context, heritage

#### Temporal Domain Topics:
- schedule, timeline, roadmap, deadline
- dependency, critical-path, sequencing, timing
- freshness, staleness, decay, lifecycle

### 6. **Dependencies** (Required Knowledge)

**Format**: Array of chunk IDs this chunk depends on

**Example**: `["SECURITY-002-PERMISSION-ARCH", "SECURITY-003-ENCRYPTION-STANDARDS"]`

**Meaning**: To understand this chunk, these other chunks must be read first

### 7. **Referenced-by** (Cross-References)

**Format**: Array of chunk IDs that reference this chunk

**Example**: `["PHILOSOPHY-001-COMPARTMENTALIZATION", "OPERATIONS-015-ACCESS-PROCEDURES"]`

**Meaning**: These other chunks depend on or reference this one

### 8. **Source** (Origin)

**Format**: `FILENAME:START_LINE-END_LINE` or `FILENAME:SECTION_NAME`

**Example**: `SECURITY_ARCHITECTURE.md:1-200` or `PHILOSOPHY.md:Compartmentalization`

**Meaning**: Where this knowledge came from (for validation against original)

---

## COMPLETE METADATA EXAMPLE

```markdown
## CHUNK_ID: SECURITY-001-THREAT-MODEL

**Metadata**:
- **ID**: SECURITY-001-THREAT-MODEL
- **Category**: SECURITY
- **Source**: SECURITY_ARCHITECTURE.md, lines 1-200
- **Type**: ARCHITECTURAL
- **Criticality**: BLOCKING
- **Topics**: [threat-model, adversaries, attack-vectors, asset-classification, risk-assessment]
- **Dependencies**: None (foundational)
- **Referenced-by**: [SECURITY-002-PERMISSION-ARCH, SECURITY-003-ENCRYPTION-STANDARDS, OPERATIONS-001-WORKFLOW]

---

## Content

[Actual knowledge content here...]

[Chunk continues with complete information...]
```

---

## TAGGING WORKFLOW

### When Creating New Knowledge:

1. Assign unique ID (CATEGORY-###-DESCRIPTIVE-NAME)
2. Classify: Which category does this belong to?
3. Classify: What type is this? (ARCHITECTURAL, OPERATIONAL, etc.)
4. Assess: How critical is this? (BLOCKING, HIGH, MEDIUM, LOW)
5. Extract topics: What semantic keywords apply?
6. Identify dependencies: What other chunks must be read first?
7. Note source: Where did this knowledge originate?

### When Discovering Existing Knowledge:

1. Check if it already has metadata
2. If not: Assign ID and metadata
3. If yes: Verify metadata is accurate
4. Add to reference documentation
5. Update referenced-by in dependencies

### During Context Injection (Automatic):

System uses metadata to:
- Category-based: "This task is OPERATIONS, inject all OPERATIONS + dependencies"
- Topic-based: "Task mentions 'encryption', inject all chunks with [encryption] topic"
- Dependency-chain: "This chunk depends on X, Y, Z; load those automatically"

---

## MACHINE-READABLE STORAGE FORMAT

```json
{
  "id": "SECURITY-001-THREAT-MODEL",
  "category": "SECURITY",
  "type": "ARCHITECTURAL",
  "criticality": "BLOCKING",
  "topics": ["threat-model", "adversaries", "attack-vectors", "asset-classification"],
  "dependencies": [],
  "referenced_by": ["SECURITY-002-PERMISSION-ARCH"],
  "source": "SECURITY_ARCHITECTURE.md:1-200",
  "content": "[Full markdown content]",
  "chunk_number": 1,
  "total_chunks": 9,
  "created_date": "2025-12-23",
  "content_hash": "abc123def456"
}
```

---

## CATEGORY CLASSIFICATION RULES

**Use PHILOSOPHY when**:
- Explaining WHY something exists
- Documenting principles or values
- Describing constraints or trade-offs
- Providing historical context

**Use ARCHITECTURE when**:
- Describing system design
- Documenting patterns or structure
- Explaining how components integrate
- Defining interfaces or contracts

**Use OPERATIONS when**:
- Explaining HOW to do something
- Documenting procedures or workflows
- Providing step-by-step instructions
- Describing execution details

**Use GOVERNANCE when**:
- Setting policy or rules
- Documenting approval processes
- Defining authority structures
- Describing exceptions or overrides

**Use SECURITY when**:
- Addressing threats or vulnerabilities
- Documenting protection mechanisms
- Describing access control
- Explaining compliance requirements

**Use ECONOMICS when**:
- Discussing costs or resources
- Analyzing value or ROI
- Planning timelines or effort
- Optimizing efficiency

**Use TEMPORAL when**:
- Addressing time-based decay
- Documenting schedules or dependencies
- Planning critical paths
- Managing lifecycle

---

## CRITICALITY ASSESSMENT RULES

**BLOCKING**: System non-functional without this
- Examples: Threat model (security foundation), permission architecture (access control foundation)
- Question: "Does the system work without this?" → NO
- Action: Auto-inject into every related task

**HIGH**: Significant impact if violated or ignored
- Examples: Encryption standards, incident response procedures
- Question: "Does system risk major failure without this?" → YES
- Action: Always inject for related tasks, flag if missing

**MEDIUM**: Important but system continues functioning
- Examples: Monitoring procedures, optimization guidelines
- Question: "Does system degrade significantly without this?" → SOMEWHAT
- Action: Inject for relevant tasks, optional for others

**LOW**: Context or reference material
- Examples: Background research, historical decisions, optional learning
- Question: "Does understanding require this?" → NOT ESSENTIAL
- Action: Link if relevant, don't auto-inject

---

## TOPIC VOCABULARY (Extensible)

**This is the standardized semantic vocabulary for the entire system.**

Organized by domain, allows free-form matching:

### Security Topics:
`threat`, `vulnerability`, `attack`, `breach`, `threat-actor`, `permission`, `authentication`, `authorization`, `access-control`, `encryption`, `key-management`, `data-protection`, `compliance`, `audit`, `incident`, `risk`, `security-policy`, `vulnerability-assessment`, `penetration-testing`, `zero-trust`, `defense-in-depth`

### Operations Topics:
`workflow`, `procedure`, `task`, `execution`, `step`, `scheduling`, `monitoring`, `logging`, `deployment`, `debugging`, `troubleshooting`, `recovery`, `runbook`, `operational-readiness`, `performance-tuning`, `incident-response`, `change-management`, `capacity-planning`

### Architecture Topics:
`design`, `pattern`, `system`, `component`, `interface`, `integration`, `scalability`, `performance`, `reliability`, `data-flow`, `message-passing`, `concurrency`, `distribution`, `fault-tolerance`, `load-balancing`, `caching`, `database`, `api`, `microservice`, `monolithic`, `distributed-system`

### Governance Topics:
`policy`, `rule`, `decision`, `authority`, `responsibility`, `approval`, `exception`, `escalation`, `override`, `tracking`, `audit`, `accountability`, `transparency`, `governance-model`, `decision-framework`, `approval-chain`

### Economic Topics:
`cost`, `value`, `pricing`, `investment`, `return`, `roi`, `effort`, `timeline`, `resource`, `capacity`, `constraint`, `trade-off`, `optimization`, `efficiency`, `waste`, `budget`, `staffing`, `license`, `infrastructure`

### Philosophy Topics:
`principle`, `vision`, `goal`, `mission`, `value`, `constraint`, `assumption`, `boundary`, `trade-off`, `rationale`, `justification`, `context`, `heritage`, `competitive-advantage`, `strategic-direction`, `market-positioning`

### Temporal Topics:
`schedule`, `timeline`, `roadmap`, `deadline`, `dependency`, `critical-path`, `sequencing`, `timing`, `freshness`, `staleness`, `decay`, `lifecycle`, `versioning`, `history`, `evolution`, `deprecation`

---

## APPLICATION TO PHASE_0 ASSESSMENT

**How to tag files as we read Phase_0 Batch 2**:

1. Read a document/file
2. Assign category (which 7 domains does it belong to?)
3. Assign type (ARCHITECTURAL, OPERATIONAL, COMPLIANCE, EDUCATIONAL, RESEARCH?)
4. Assess criticality (BLOCKING, HIGH, MEDIUM, LOW?)
5. Extract topics (which semantic keywords apply?)
6. Document dependencies (what must be read first?)
7. Note source (filename and lines)
8. Record in PHASE_0_ASSESSMENT_LOG.md

---

## STATUS & NEXT STEPS

**Status**: AUTHORITATIVE TAXONOMY DEFINED

**Ready for**:
1. Phase_0 Batch 2 assessment (tag everything we read)
2. Creating authoritative documents (use this format)
3. Building context injection engine (understands this metadata)
4. Training agents (can traverse this knowledge graph)

**Not yet done** (future):
- Enriching all 27,635 existing chunks with metadata
- Building memory system extensions
- Implementing context injection engine
- Creating agent traversal API

---

**Created**: December 24, 2025  
**Authority**: HIGHEST - System design document  
**Git Status**: [ABOUT TO COMMIT]


