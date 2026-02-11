<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/v3/CONSTRAINTS_AND_GOVERNANCE_MAP.md
PROCESSED: 2026-01-17T04:30:17.487645
NOTE: Original source file may no longer exist at this location.
-->

# Constraints & Governance Map

> **TAGS**: security/architecture (1.00), operations/implementation (0.70), ai_compatibility/philosophy (0.30)

> **TYPE**: ambiguous

# Constraints & Governance Map
**Phase 3 of Comprehensive Context Gathering**  
**For**: Superintelligence Architecture Review  
**Date**: December 23, 2025

---

## Executive Summary

HaiberDyn operates under three layers of constraints:

1. **Security Constraints** (Asset Protection) - What data/systems must never leave secure infrastructure
2. **Governance Constraints** (Operational Rules) - Policies that guide all decisions and must be enforced
3. **Compliance Constraints** (Regulatory) - Laws and frameworks that bind the business

**Key Principle**: These constraints are not optional add-ons. They must be **structurally embedded in architecture**, not bolted on after the fact.

---

## Layer 1: Security Constraints (Asset Classification)

### Threat Model: Identified Adversaries

**Primary Threats** (Most likely, most resourced):
1. **Cloud Infrastructure Providers** (AWS, GCP, Azure teams)
   - Access to running instances
   - Privilege to view container memory
   - Threat: Code and model theft
   - **Mitigation**: Never run Substrate core in cloud managed by others

2. **Supply Chain Attackers** (Compromised dependencies, GitHub, tools)
   - Access to source code repositories
   - Ability to inject malicious code
   - Threat: Backdoor insertion into codebase
   - **Mitigation**: Minimal dependencies, vendor verification, SCA scanning

3. **Network Sniffers** (ISP, WiFi, man-in-the-middle)
   - Intercept unencrypted communication
   - Threat: Credential/key theft, model data exfiltration
   - **Mitigation**: TLS 1.3 everywhere, mutual certificates, application-layer encryption

4. **Disgruntled Employees / Supply Chain Insiders**
   - Physical access to infrastructure
   - Access to deployment credentials
   - Threat: Theft of Substrate instance, credential theft
   - **Mitigation**: Access controls, credential rotation, physical security

5. **Nation-State Actors**
   - Sophisticated, well-resourced, patient
   - Multiple attack vectors (network, supply chain, insiders)
   - Threat: Complete system compromise
   - **Mitigation**: Defense in depth, compartmentalization, regular security audit

6. **Competitors**
   - Seeking business logic and voice quality secrets
   - Threat: Reverse engineering of voice model or personality system
   - **Mitigation**: Obfuscation, polymorphic code, canary tokens in leaked code

### Asset Classification & Protection Tiers

**TIER 1: CROWN JEWELS** (Never Leave Secure Infrastructure)
- **Assets**:
  - Substrate core system (task queue, agent execution, memory)
  - Auxilium plugin system (domain-aware modules)
  - Reasoning algorithms (decision-making logic)
  - Polylinquistic models (voice, language understanding)
  
- **Constraints**:
  - ❌ Never deployed to cloud managed by 3rd party (AWS, GCP, Azure)
  - ✅ Only on hardware we control (Jetson, on-premises)
  - ✅ Source code repository private, access restricted
  - ✅ Execution environment isolated (no internet access)
  - ✅ All secrets encrypted (no plaintext in memory/storage)
  
- **Architectural Implication**: 
  - Substrate core must be portable to own hardware
  - Cannot depend on cloud vendor features (RDS, Lambda, etc.)
  - Must run unchanged on Jetson (coming Phase 4.6)

**TIER 2: VALUABLE** (Protected Cloud, Not Crown Jewels)
- **Assets**:
  - NaturalAssistant cloud orchestration (task routing, authentication)
  - Customer insights and analytics (aggregated, anonymized)
  - Operational telemetry (system health, performance)
  
- **Constraints**:
  - ✅ Can run in protected cloud environment
  - ✅ TLS 1.3 encryption in transit
  - ✅ Encryption at rest (database, storage)
  - ✅ Audit logging of all access
  - ❌ Cannot contain business logic (routing/auth only)
  - ❌ Cannot be reverse-engineered to extract Substrate secrets
  
- **Architectural Implication**:
  - Clear separation: Cloud = orchestration only, not reasoning
  - Cloud services are "sterilized" (no IP, easily replaceable)

**TIER 3: OPERATIONAL** (Standard Protection)
- **Assets**:
  - Customer data (conversations, preferences, user info)
  - API tokens and service credentials
  - Deployment configurations
  
- **Constraints**:
  - ✅ Standard encryption in transit + at rest
  - ✅ Access controls (authentication, authorization)
  - ✅ Regular backups
  - ✅ Audit logging
  - ✅ Compliance with GDPR/privacy frameworks
  
- **Architectural Implication**:
  - Customer data encrypted end-to-end (users control decryption)
  - Credentials managed via vault system (not in code)

**TIER 4: ACCEPTABLE LOSS** (Can Be Reverse-Engineered)
- **Assets**:
  - Edge component code (mobile app, device firmware)
  - Client-side implementations
  - UI code
  
- **Constraints**:
  - ✅ Hardened but assume will be reverse-engineered
  - ✅ Useless without cloud/Substrate (stateless edge)
  - ✅ Obfuscated and polymorphic (slow down reversal)
  - ✅ Canary tokens embedded (detect if stolen code is used)
  
- **Architectural Implication**:
  - Edge always dependent on cloud (no standalone capability)
  - Can be open-source without exposing Substrate

### Attack Vectors & Mitigations

| Attack Vector | Risk | Mitigation | Owner |
|---|---|---|---|
| **Code Theft** (copy Substrate from cloud) | CRITICAL | Never in cloud | Infra |
| **Reverse Engineering** (extract voice model) | HIGH | Obfuscation + canary tokens | Security |
| **Network Sniffing** (intercept comms) | HIGH | TLS 1.3 + mutual certs | Infra |
| **Credential Compromise** (steal API keys) | CRITICAL | Vault system + rotation | Security |
| **Memory Dumps** (extract VRAM/model) | HIGH | Encrypted key material | Security |
| **Supply Chain** (compromised dependency) | CRITICAL | SCA + vendor verification | DevOps |
| **Physical Access** (direct to Jetson) | MEDIUM | Encryption + access logs | Ops |
| **Insider Threat** (disgruntled employee) | CRITICAL | Least privilege + audit | Security |

### What Must ALWAYS Be In Agent Context (Security)

These security constraints must be **injected into every agent prompt** via push-based context injection:

1. **Data Classification Rules**
   - "Customer data is TIER 3 (standard protection)"
   - "Substrate source code is TIER 1 (crown jewel)"
   - "Never export Tier 1 or 2 assets outside controlled infrastructure"

2. **Encryption Requirements**
   - "All customer data must be encrypted at rest"
   - "All external communication requires TLS 1.3"
   - "Master keys must be stored in secure vault, never in code"

3. **Access Control Rules**
   - "Use capability-based permissions (not role-based)"
   - "Elevation requests must be audited"
   - "Hard blocklist for forbidden operations (no override)"

4. **Audit & Logging**
   - "All security-relevant decisions must be logged with timestamp, actor, decision"
   - "Logs must be immutable (append-only, cryptographically signed)"
   - "No sensitive data in logs (redact credentials, PII)"

5. **Supply Chain Security**
   - "Dependencies must be pinned and verified"
   - "Third-party code requires security review before integration"
   - "No code from untrusted sources"

---

## Layer 2: Governance Constraints (Operational Rules)

### Policy Framework: What Agents Must Enforce

**Policy Types & Examples**:

#### Type 1: Access Control Policies
```
Policy: Tool Access by Agent Type
├─ RESEARCHER agents: Web search, fetch, summarize
├─ CODER agents: Code analysis, generation, git operations
├─ PLANNER agents: Task decomposition, memory read
├─ System agents: Full access
└─ Constraint: Agents cannot elevate permissions outside defined scope
```

#### Type 2: Data Handling Policies
```
Policy: Customer Data Usage
├─ Can read: To serve customer's request
├─ Can write: If explicit user authorization
├─ Can delete: Only with 30-day retention period + audit
├─ Cannot: Export to external systems, sell, train models on
└─ Constraint: All customer data operations must be logged
```

#### Type 3: Business Rules
```
Policy: Cost Control
├─ Task budget: $5 maximum per user task
├─ Model routing: Use cheaper models unless quality requires premium
├─ Approval required: If estimated cost exceeds $10
└─ Constraint: No override without explicit business justification
```

#### Type 4: Compliance Policies
```
Policy: GDPR Compliance
├─ Right to Access: User can request all their data within 30 days
├─ Right to Delete: User can request deletion of all personal data
├─ Data Minimization: Collect only what's needed
├─ Consent: Explicit opt-in for processing personal data
└─ Constraint: Violations result in automatic escalation
```

#### Type 5: Quality Gates
```
Policy: Code Change Validation
├─ Test coverage required: >80% before merge
├─ Code review required: 2 approvals minimum
├─ Integration test required: Must pass before deployment
└─ Constraint: Cannot bypass gates (automation enforces)
```

### Document Governance: What Cannot Change

**The 8 Locked Official Documents** (Non-Negotiable):
1. **MASTER_PLAN.md** - Strategy, philosophy, gates
2. **BUSINESS_PORTFOLIO.md** - Business evaluation
3. **PHASE_1_SELECTION.md** - Top 3 selected, 8-week sprint
4. **INFRASTRUCTURE_SPEC.md** - Technical architecture
5. **PRODUCT_SPEC_1_AUXILIUM.md** - Product specification
6. **PRODUCT_SPEC_2.md** - Secondary product (future)
7. **PRODUCT_SPEC_3.md** - Tertiary product (future)
8. **BUILD_READY.md** - Final gate approval

**Governance Rules for Locked Documents**:

- ❌ CANNOT: Delete, rename, reorder, reorganize gates
- ❌ CANNOT: Change gate numbers retroactively
- ❌ CANNOT: Merge gates without explicit decision
- ✅ CAN: Add new sub-gates BELOW existing gates
- ✅ CAN: Expand existing gates with additional requirements
- ✅ CAN: Add new gates only at bottom

**Authority to Modify**:
- **MASTER_PLAN**: Only strategic decision-maker
- **PRODUCT_SPEC**: Only product owner
- **INFRASTRUCTURE_SPEC**: Only technical lead
- **BUILD_READY**: Technical lead + Product owner consensus

**Why This Matters for Agents**:
- Agents must not modify strategic decisions unilaterally
- Must escalate gate changes to humans for review
- Cannot "optimize away" requirements via document editing
- Provides immutable decision trail

### File Placement Governance (Reentrant Enforcement)

**Root Directory**: Only 10 essential files permitted
- Workspace config, README, VERSION
- START_HERE documents (current session only)
- No consolidation files, no research, no work files

**Subdirectories**: Enforce document placement before first write
- `consolidation_output/` ← Category consolidations, deduped files
- `sessions/YYYY-MM-DD/` ← Session summaries, context, termination state
- `phases/` ← Phase execution records, reentry state
- `research/` ← Research findings, analysis, investigations
- `planning/` ← Plans, progress, scope, strategic documents
- `archive/` ← Old/superseded work
- `processing/` ← Intermediate work, temp files, to_ingest

**Enforcement Mechanism**:
Every phase script validates output paths:
```python
PROHIBITED_ROOT_FILES = ['CONSOLIDATION_*.md', 'SESSION_SUMMARY_*.md', 'PHASE_*.md']
if file_path.parent == repository_root:
    if file_name matches PROHIBITED_ROOT_FILES:
        raise ValueError("Document placement violation")
```

**What This Prevents**:
- Root directory from becoming cluttered (entry point clarity)
- Documents from being lost (organized by type + date)
- Reentrance confusion (consistent structure across sessions)
- Human confusion about what's current vs. archived

### What Must ALWAYS Be In Agent Context (Governance)

1. **Policy Evaluation Rules**
   - "Check all applicable policies before task execution"
   - "If multiple policies apply, evaluate in precedence order"
   - "Flag conflicts and escalate to humans"

2. **Decision Authority**
   - "You (agent) can execute tasks within assigned scope"
   - "For cost > $10, escalate for human approval"
   - "For customer data access, log and audit"
   - "For critical system changes, require consensus (Consensus agent)"

3. **Escalation Paths**
   - "Unknown policy situation → escalate to Psychologist agent"
   - "Business decision required → escalate to human stakeholder"
   - "Security violation detected → STOP immediately, audit, escalate"

4. **Document Structure Requirements**
   - "Root directory contains only config + START_HERE files"
   - "Your outputs must go to designated subdirectories"
   - "Locked documents cannot be modified without human approval"

5. **Session Continuity**
   - "Persistent state must survive context compression"
   - "Use `/ACTIVE_WORK_TODO.md` for session continuation"
   - "Archive old sessions to `sessions/YYYY-MM-DD/`"

---

## Layer 3: Compliance Constraints (Regulatory)

### Applicable Frameworks

**GDPR (General Data Protection Regulation)**
- **Applies to**: Any EU resident user data
- **Key Requirements**:
  - Right to Access (provide all data within 30 days)
  - Right to Erasure ("right to be forgotten")
  - Data Minimization (collect only necessary data)
  - Consent (explicit opt-in for processing)
- **Penalty**: €20M or 4% of annual revenue (whichever higher)
- **Architectural Implication**: 
  - User data marked with explicit retention period
  - Automatic deletion after retention expires
  - Audit trail for all access/modifications
  - Consent flags tracked separately

**HIPAA (Health Insurance Portability & Accountability Act)**
- **Applies to**: If Mental Health module stores health information
- **Key Requirements**:
  - Access controls (authenticate, authorize)
  - Audit controls (log all access)
  - Encryption (at rest and in transit)
  - Breach notification (inform users within 60 days)
- **Penalty**: $100-50,000 per violation, plus criminal liability
- **Architectural Implication**:
  - Health data in separate, isolated storage
  - BAA agreements with any cloud providers
  - Automatic breach detection + notification system

**SOX (Sarbanes-Oxley)**
- **Applies to**: If operating as public company or seeking IPO
- **Key Requirements**:
  - Financial controls and audit trails
  - Change management procedures
  - Access controls for financial systems
- **Penalty**: Criminal liability for executives, company delisting
- **Architectural Implication**:
  - Immutable audit trail for all financial transactions
  - Change approval workflow for financial systems
  - Quarterly compliance audits

**PCI DSS (Payment Card Industry Data Security Standard)**
- **Applies to**: If processing payment card data
- **Key Requirements**:
  - Network security (firewall, encryption)
  - Access controls (authentication, least privilege)
  - Audit logging
- **Penalty**: $5,000-100,000 per month per violation
- **Architectural Implication**:
  - Payment data never stored in Substrate
  - Payment processing via PCI-compliant third party only
  - All payment transactions logged separately

**ISO 27001 (Information Security Management)**
- **Applies to**: Enterprise customers require certification
- **Key Requirements**:
  - Information security policies
  - Risk assessment and management
  - Access control
  - Encryption
  - Incident management
- **Certification**: 3-year validity, requires annual audit
- **Architectural Implication**:
  - Comprehensive security documentation
  - Regular security assessments
  - Incident response procedures



<!-- BLOCK_SEPARATOR -->

# What Must ALWAYS Be In Agent Context (Compliance)

> **TAGS**: agent/security (1.00), operations/implementation (0.70), business_vision/governance (0.30)

> **TYPE**: ambiguous

### What Must ALWAYS Be In Agent Context (Compliance)

1. **Data Classification**
   - "Customer personal data is GDPR-regulated if user is EU resident"
   - "Health information is HIPAA-regulated"
   - "Payment card data must never be stored locally"

2. **Retention Policies**
   - "Customer data retained for [X days] then deleted"
   - "Audit logs retained for [X years] per compliance"
   - "No permanent storage without explicit legal basis"

3. **Access Control**
   - "Customer data can only be accessed by authorized agents"
   - "Elevated access requires explicit justification and audit"
   - "Third parties must sign BAA (Business Associate Agreement)"

4. **Breach Response**
   - "If breach detected: STOP, isolate, audit, notify stakeholders"
   - "Breach notification required within 60 days (HIPAA) or 72 hours (GDPR)"
   - "Document all actions taken for legal defense"

5. **Consent & Transparency**
   - "Obtain explicit consent before processing personal data"
   - "Provide privacy policy explaining data usage"
   - "Honor opt-out requests within 30 days"

---

## Integration: How Constraints Flow Into Architecture

### Three-Layer Injection (Push-Based)

All constraints above MUST be **automatically injected into agent prompts** via knowledge injection engine:

**Layer 1: Category-Based Injection**
```
When task is SECURITY domain:
├─ Auto-inject all SECURITY chunks (threat model, encryption, access control)
├─ Auto-inject GOVERNANCE chunks (if referenced by SECURITY)
└─ Auto-inject COMPLIANCE chunks (GDPR, HIPAA relevant to task)
```

**Layer 2: Topic-Based Injection**
```
When task mentions "customer data":
├─ Inject GDPR constraints
├─ Inject data classification rules
├─ Inject retention policies
└─ Inject breach response procedures
```

**Layer 3: Dependency-Chain Injection**
```
When pulling "access control" constraint:
├─ Inject "capability-based permissions" (dependency)
├─ Inject "audit logging" (shared dependency)
├─ Inject "credential management" (prerequisite)
└─ Inject "security threat model" (context)
```

### Enforcement: Where Constraints Are Checked

**At Task Creation** (Pre-execution)
- Evaluate policies for this task
- Inject all applicable constraints
- Check for policy conflicts
- Calculate cost and require approval if > threshold
- Log decision + constraints applied

**At Tool Execution** (Per-operation)
- Check permission tags
- Verify agent has required capabilities
- Log who did what, when
- Check for data classification violations
- Reject if violates security tier rules

**At Data Access** (Per-operation)
- Verify access authorization
- Log access (audit trail)
- Check retention period (auto-delete if expired)
- Encrypt data at rest
- Encrypt in transit

**At Decision Point** (Governance)
- If decision would violate policy, flag and escalate
- If multiple policies conflict, consult Consensus agent
- If escalation to human required, interrupt execution
- Log all decisions + justification

---

## Summary: Constraints Map

| Layer | Type | Who Checks | When | Consequence |
|-------|------|-----------|------|------------|
| **Security** | Asset protection | Infra + Security | Deploy-time | Code doesn't run in wrong location |
| **Security** | Encryption | Crypto library | Runtime | No unencrypted data flows |
| **Governance** | Policy evaluation | Policy engine | Task creation | Violating policies blocked |
| **Governance** | Access control | Permission system | Tool execution | Wrong agent can't access tools |
| **Governance** | Document integrity | Version control | Checkin | Locked docs can't be modified |
| **Compliance** | GDPR | Memory system | Retention expiry | Data auto-deleted after period |
| **Compliance** | HIPAA | Access control | Health data access | Only authorized agents access |
| **Compliance** | Audit logging | Event system | All operations | All actions recorded immutably |

**Key Principle**: Constraints are not "rules to follow later" - they are **structural requirements that make certain behaviors impossible**.

A good architecture makes security + governance + compliance **the path of least resistance**, not the burden.

