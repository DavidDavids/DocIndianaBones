<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/PARTNERSHIP_PROTOCOLS_DEC24.md
PROCESSED: 2026-01-17T04:30:17.987400
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: logic_flows/implementation (1.00), operations/testing (0.30), technical_architecture/architecture (0.20)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# PARTNERSHIP PROTOCOLS DISCOVERED
## Synthesized December 24, 2025

**Type**: OPERATIONAL PROTOCOLS  
**Authority**: Discovered in existing docs, validated by user statements  
**Purpose**: How partnership operates, how to track exploration, how to manage knowledge  
**Status**: PINNED - Critical for session continuity

---

## PROTOCOL 1: PINNING PROTOCOL

**Purpose**: Preserve knowledge before exploration could destroy it through compression

**How It Works**:

1. **IDENTIFY** something worth preserving
   - New authoritative statement
   - Key finding
   - System constraint
   - Discovery that would be lost in context compression

2. **WRITE IMMEDIATELY**
   - Create document or append to existing
   - Structure clearly (markdown, YAML, or prose)
   - Add metadata (date, authority, context)

3. **COMMIT & PUSH**
   - Don't wait
   - Use clear commit message
   - Push within 10 minutes

4. **THEN** continue with exploration/search

**Example from this session**:
- Discovered: Infrastructure constraints (laptop→Jetson→cloud)
- Created: INFRASTRUCTURE_CONSTRAINTS.md
- Committed: Before searching for other protocols
- Result: Knowledge is safe if compression happens

**When to pin**:
- ✅ Authoritative statements from user
- ✅ System constraints or architecture decisions
- ✅ Protocols themselves
- ✅ Findings that won't survive context loss
- ✅ Any time you think "this should be preserved"

---

## PROTOCOL 2: TANGENT CAPTURE PROTOCOL

**Purpose**: Systematically capture valuable insights discovered during development that don't belong on the current path

**Core Principle**: 
> "We are cartographers. Our job is to mark every interesting path on the map, even if we don't explore it today. Future expeditions will follow these maps."

**When to Capture** (worth capturing when):
- ✅ Has genuine value (solves a real problem, opens a market, improves the product)
- ✅ It's not on the main path right now (belongs in a different stage or phase)
- ✅ Someone might explore it later (not ephemeral or already-attempted)
- ✅ It needs decision/approval before exploring (not something an agent can just do)

NOT worth capturing:
- ❌ Random ideas that won't help (tangent to the tangent)
- ❌ Already decided against (documented rejection)
- ❌ Personal observations that don't affect the product

**Metadata for Each Tangent**:
```yaml
TANGENT_ID: [auto-generated or date-based: TANGENT_20251224_001]
NAME: [Human-readable name, 5-10 words]
DESCRIPTION: [2-3 sentence explanation]

VALUE: [Why this matters - impact if ignored, benefit if explored]
CRITICALITY: [MUST_HAVE / SHOULD_HAVE / NICE_TO_HAVE]

DISCOVERED_IN_STAGE: [Where this came up]
DISCOVERED_IN_CONTEXT: [What we were doing]
DISCOVERED_BY: [David or which agent]
DISCOVERY_DATE: [Date found]

BELONGS_IN_STAGE: [Where we should explore this, or Phase 2+]
PREREQUISITES: [What must happen first]
ESTIMATED_EFFORT: [Small / Medium / Large / Unknown]
RISK_IF_IGNORED: [None / Low / Medium / High]

RELATED_TANGENTS: [Links to other tangents]
RELATED_DOCS: [Which documents should reference this?]

STATUS: [CAPTURED / UNDER_REVIEW / SCHEDULED / EXPLORING / COMPLETE / ABANDONED]
DECISION_GATE: [What approval/decision needed? What's the criteria?]

NOTES: [Any additional context]
```

**Tangent Types & Routing**:

1. **Substrate Enhancement** → Stage 3 evaluation or Platform Engineering
2. **Feature Extension (MVP)** → Stage 2 feature prioritization or Stage 6 launch closure
3. **Phase 2+ Product Feature** → Phase 2+ roadmap or Phase 7 operations
4. **Adjacent Market Discovery** → Product backlog or Stage 0 for next product
5. **Research Question (Uncertain)** → Stage 3 spike plan
6. **Risk/Blocker Identified** → Risk register + testing plan

**Tangent Management**:
- Captured in TANGENT_LOG.md (master log)
- Individual tangent files: TANGENT_YYYYMMDD_NNN.md
- Status tracked
- Routing decision made (David approves if significant)
- Explored when appropriate stage/time arrives

**Why this matters for this session**:
- User: "You're prone to getting off track when I have epiphanies and want them recorded"
- When discoveries happen during exploration → capture them as tangents
- Don't lose them trying to stay on main path
- Keep exploration from derailing primary work

---

## PROTOCOL 3: KNOWLEDGE TAGGING SYSTEM

**Status**: PARTIALLY DISCOVERED (not yet fully located)

**What We Know**:

1. **Tagging System Exists** (from user statement):
   - "There is a plan to have a tagging taxonomy for knowledge"
   - Somewhere in existing docs
   - Designed for machine-readability
   - Intended for eventual Substrate indexing

2. **Domain Tagging Exists** (from TEMPORAL_REASONING_PROBLEM_SPACE.md):
   - `[IMMUTABLE]` - Never changes (math, physical laws)
   - `[GEOLOGICAL]` - Changes very slowly (10+ years)
   - `[SOCIOLOGICAL]` - Changes slowly (1-2 years)
   - `[METEOROLOGICAL]` - Changes fast (days-weeks)
   - `[QUANTUM]` - Changes very fast (hours-minutes)

3. **Metadata Tagging Exists** (from ToolShed code):
   - Capability tagging system (per code review)
   - Tags for tasks/documents/knowledge
   - Set-based tagging (Set[str])

4. **What's Missing**:
   - Complete taxonomy document (not yet found)
   - Machine-readable schema
   - Mapping between decay classes and tags
   - Document tagging rules
   - Authority hierarchy for tags

**Suggested Tags for THIS WORK** (from INFRASTRUCTURE_CONSTRAINTS.md):
- `[BUILD-NOW]` - Operational on laptop NOW
- `[JETSON-READY]` - Can run on Jetson (waiting for hardware)
- `[DATACENTER-ONLY]` - Hemispheric, consensus, aspirational
- `[DEACTIVATED]` - Code exists, intentionally not used
- `[DISTRIBUTED-DESIGN]` - Assumes Substrate is distributed
- `[SINGLE-MACHINE]` - Assumes monolithic Substrate (may need refactoring)
- `[ASPIRATIONAL]` - Future feature, infrastructure TBD
- `[HISTORICAL]` - Reference/learning from past
- `[AUTHORITATIVE-CHAT]` - From user statements (highest priority)
- `[ARCHITECTURAL]` - Vision/constraint level

**Action Needed**:
- Search for complete taxonomy document
- Ask user to confirm/refine these tags
- Integrate into PHASE_0 assessment process
- Apply tags consistently to all discovered documents

---

## PROTOCOL 4: OPERATION CONTINUITY PROTOCOL (Implied from WORK_CONTRACT)

**Purpose**: Ensure work can be resumed without knowledge loss when context compresses

**Mechanisms**:

1. **REENTRY FILES**:
   - REENTRY_STATE.md - Current position in work
   - BATCH_DEFINITION.md - What to do in this batch
   - Loaded at start of each session
   - Updated at end of each session

2. **CHECKPOINTS**:
   - After each batch complete
   - Git commits with clear messages
   - Position recorded in REENTRY_STATE

3. **HARD PHASE BOUNDARIES**:
   - One phase per session only
   - Don't mix phases
   - Batch system for larger phases
   - Stop at batch boundary even if on a roll

4. **SESSION SUMMARY**:
   - Created after each session
   - Documents everything new learned
   - Preserved in git
   - Ready for next session reload

**This Session's Checkpoint**:
- Phase 0, Batch 1 complete
- Pinning complete (2 docs created)
- Ready for Batch 2 (when resumed)
- Position saved in PHASE_0_REENTRY_STATE.md

---

## PROTOCOL 5: SCALING CONSTRAINTS PROTOCOL (New - Derived from Today)

**Purpose**: Ensure all coding decisions respect current infrastructure constraints

**Layers**:
1. **Laptop** (now) - development, testing
2. **Jetson** (arriving today) - enhanced compute
3. **Storage** (end of month) - persistence
4. **Datacenter** (months out) - aspirational features

**Rules**:
- ✅ Code must run on laptop minimum
- ✅ Assume distributed Substrate (not monolithic)
- ❌ Don't embed datacenter assumptions in operational code
- ❌ Keep aspirational code isolated/deactivated
- ✅ Design for graceful degradation

**Tagged During Code Review**:
- `[BUILD-NOW]` = works on laptop
- `[DATACENTER-ONLY]` = keep deactivated
- `[DISTRIBUTED-DESIGN]` = assumes scaling potential

---

## PROTOCOL 6: AUTHORITY HIERARCHY PROTOCOL (Formalized Today)

**From highest to lowest authority**:

1. **AUTHORITATIVE-CHAT** (user statements in conversation)
   - Priority: HIGHEST
   - When conflicts with docs: update docs

2. **ARCHITECTURAL** (vision documents, problem statements)
   - Priority: HIGH
   - Foundation for decisions

3. **PROTOCOL** (how partnership works, pinning, tagging, etc.)
   - Priority: HIGH
   - Rules for operation

4. **IMPLEMENTATION** (Phase 4 code, component docs)
   - Priority: MEDIUM
   - Reference for capabilities, but override by authoritative

5. **REFERENCE** (analysis, synthesis, research)
   - Priority: MEDIUM
   - For context and validation

6. **HISTORICAL** (previous attempts, archived work)
   - Priority: LOW
   - For learning from what failed

---

## HOW TO USE THESE PROTOCOLS

### In PHASE_0 Batch 2:

**When Reading Each File**:
1. Pinning Protocol: Save findings immediately (PHASE_0_ASSESSMENT_LOG.md)
2. Tagging Protocol: Apply tags as you read
3. Tangent Capture: If something valuable but off-path, log it
4. Authority Hierarchy: Evaluate what authority level each statement has
5. Continuity Protocol: Update PHASE_0_REENTRY_STATE at end

### Going Forward:

**Every Session**:
- Load REENTRY_STATE.md (where am I?)
- Load AUTHORITATIVE_STATEMENTS_DEC24.md+ (what's authoritative?)
- Load INFRASTRUCTURE_CONSTRAINTS.md (what am I building for?)
- Ask: "What protocols apply to this work?"

**When Exploring**:
- PIN knowledge immediately (Pinning Protocol)
- CAPTURE tangents (Tangent Protocol)
- TAG everything (Tagging Protocol)
- Check AUTHORITY (Authority Hierarchy)
- Stop at boundaries (Continuity Protocol)

**When Something Feels Off**:
- Consult TANGENT_CAPTURE_PROTOCOL - is this a valuable tangent?
- Check INFRASTRUCTURE_CONSTRAINTS - am I respecting them?
- Review AUTHORITY_HIERARCHY - is this statement authoritative?
- If uncertain: ASK (WORK_CONTRACT says this is wisdom, not weakness)

---

## NEXT SESSION ACTIONS

**Before continuing PHASE_0 Batch 2**:

1. ✅ Read AUTHORITATIVE_STATEMENTS_DEC24.md (user statements)
2. ✅ Read INFRASTRUCTURE_CONSTRAINTS.md (laptop/Jetson/cloud)
3. ✅ Read THIS FILE (partnership protocols)
4. ✅ Review TANGENT_CAPTURE_PROTOCOL.md (when to capture)
5. ⏳ Search for complete TAGGING TAXONOMY (ask user if not found)
6. ⏳ Create PROTOCOL_SUMMARY.md referencing all (optional - or reference this file)

**When ready to resume work**:
1. Update ACTIVE_PLAN.md with tagging strategy
2. Open PHASE_0_BATCH_DEFINITION.md Batch 2
3. Read files in Batch 2 with protocols in mind
4. Tag everything
5. Capture any valuable tangents
6. Pin findings
7. Commit at batch boundary

---

## MASTER REFERENCE

**All Partnership Protocols**:
1. **PINNING PROTOCOL** - Save knowledge before exploration
2. **TANGENT CAPTURE PROTOCOL** - Map valuable side paths
3. **KNOWLEDGE TAGGING SYSTEM** - Machine-readable categorization (full taxonomy TBD)
4. **OPERATION CONTINUITY PROTOCOL** - Resume without knowledge loss
5. **SCALING CONSTRAINTS PROTOCOL** - Respect infrastructure limits
6. **AUTHORITY HIERARCHY PROTOCOL** - Know what takes precedence

**Key Documents**:
- `/HaiberDyn-Authority/WORK_CONTRACT.md` - Operating rules
- `/HaiberDyn-Authority/AUTHORITATIVE_STATEMENTS_DEC24.md` - User statements
- `/HaiberDyn-Authority/INFRASTRUCTURE_CONSTRAINTS.md` - Laptop/Jetson/cloud
- `/HaiberDyn_Docs/TANGENT_CAPTURE_PROTOCOL.md` - Tangent system
- `/HaiberDyn_Docs/TANGENT_LOG.md` - Master log of tangents

---

**Status**: PROTOCOLS DOCUMENTED & PINNED
**Authority**: Derived from WORK_CONTRACT + discovered docs + user statements
**Ready For**: Next session to reload and apply consistently
**Git Status**: [ABOUT TO COMMIT after creating]


