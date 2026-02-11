<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/AUTHORITATIVE_STATEMENTS_DEC24.md
PROCESSED: 2026-01-17T04:30:17.977084
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), state_management/requirements (0.20)

> **TYPE**: ambiguous

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# AUTHORITATIVE STATEMENTS - December 24, 2025
## Vision & Constraint Clarifications from User Direction

**Date**: December 24, 2025
**Type**: AUTHORITATIVE CONSTRAINTS & ARCHITECTURAL DIRECTION
**Source**: Direct user statements during discovery session
**Authority Level**: HIGHEST - Vision-defining

---

## STATEMENT 1: HEMISPHERIC ARCHITECTURE STATUS

**Actual Status** (correcting previous understanding):
- ✅ Hemispheric Component (Component 4) WAS BUILT in last session
- ✅ Design is solid and worth preserving
- ❌ User caught it early and DEACTIVATED it (not activated in execution)
- 🔮 ASPIRATIONAL - reserved for future datacenter infrastructure
- 🎯 KEEP CODE intact (don't lose work), but KEEP DEACTIVATED (don't activate)

**Infrastructure Requirement**:
- ❌ NOT for laptop execution (current)
- ❌ NOT for Jetson (arriving today, still limited)
- ✅ YES for datacenter-level infrastructure (TBD timeline, end of month+ for storage at earliest)

**Risk Mitigated**: Previous session mixed aspirational code into operational code. Now caught and deactivated. Must prevent recurrence.

---

## STATEMENT 2: INFRASTRUCTURE CONSTRAINT HIERARCHY

**Current Layered Infrastructure**:

1. **Laptop** (now - current development)
   - Limited capacity
   - Full operational Substrate instance
   - For: local development, testing, lightweight tasks

2. **Jetson** (arriving TODAY)
   - Better than laptop, still constrained
   - Can handle increased workloads
   - For: specific computational tasks
   - Arrives: December 24, 2025 (this week)

3. **Storage** (arriving end of month)
   - Storage infrastructure
   - Doesn't solve execution constraints
   - For: data persistence, knowledge base
   - Arrives: ~December 31, 2025

4. **Datacenter** (TBD future - months out)
   - Cloud-level resources
   - Where hemispheric specialization operates
   - Where multi-model coordination happens
   - For: aspirational/research components
   - Timeline: Unknown (dependent on project scale)

**Critical Insight from User** (newly articulated):
> "Substrate should be able to be a DISTRIBUTED framework so it can cross machine boundaries"

This means:
- ✅ Substrate runs on multiple machines
- ✅ Laptop instance communicates with Jetson instance
- ✅ Both coordinate with datacenter when available
- ❌ NOT monolithic Substrate on single machine
- 🎯 Enables graceful scaling: laptop → laptop+Jetson → laptop+Jetson+datacenter

**Implication**: Code written now should assume Substrate can be distributed, not assume it's all on one machine.

---

## STATEMENT 3: CHAT PROMPTS ARE AUTHORITATIVE KNOWLEDGE

**Critical Process Clarification**:

User statement:
> "Make sure we're saving what we find and things that knowledge I add through these chat prompts... because when I say something here about something we're looking at etc... its AUTHORITATIVE to the vision and should be captured."

**This means**:
- ✅ Statements in chat are VISION-LEVEL authority (not implementation suggestions)
- ✅ Should be captured in machine-readable form
- ✅ Should be tagged as AUTHORITATIVE for future reference
- ✅ Takes precedence over previous documents
- ❌ Don't treat as casual conversation

**Example from this session**:
- "Hemispheric is aspirational" - AUTHORITATIVE CONSTRAINT
- "Substrate should be distributed" - AUTHORITATIVE ARCHITECTURAL INSIGHT
- "Tag everything with taxonomy" - AUTHORITATIVE PROCESS DIRECTIVE

**Process Going Forward**:
1. Capture authoritative statements immediately after conversation
2. Tag with source/date/context
3. Make machine-readable (for eventual Substrate indexing)
4. Reference in future decisions
5. Don't lose these through compression

---

## STATEMENT 4: KNOWLEDGE TAGGING TAXONOMY EXISTS

**User Statement**:
> "Yes you will find once you get deep enough there is a plan to have a tagging taxonomy for knowledge... we might need you to search though the docs and find that earlier than later so that you can ask me and tag things as we go."

**What This Means**:
- ✅ Tagging system was designed (exists in docs somewhere)
- ✅ Need to find it: search root for "taxonomy" or related terms
- ✅ Once found: ask user for clarification/confirmation
- ✅ Then use it to tag EVERYTHING as we discover:
  - `[ASPIRATIONAL]` - future datacenter feature
  - `[BUILD-NOW]` - operational on current infrastructure
  - `[HISTORICAL]` - reference/learning from past
  - `[AUTHORITATIVE-CHAT]` - from user statements (like this)
  - Other tags from discovered taxonomy

**Current Phase_0 Impact**:
- Must find taxonomy before Batch 2 assessment
- Will tag everything we read according to taxonomy
- Prevents confusion: what's aspirational vs. what's for laptop vs. what's historical

---

## STATEMENT 5: PARTNERSHIP PROTOCOLS EXIST

**User Statement**:
> "You are going to find a ton of stuff as we go that are protocols that have been created as part of our partnership that are outside the boundaries of coding etc."

**What This Means**:
- ✅ Multiple protocols exist for partnership (not just coding protocols)
- ✅ Some are for tracking (like tagging taxonomy)
- ✅ Some are for process (like pinning, tangent tracking)
- ✅ Need to find and understand them
- ✅ They're discoverable in existing docs

**Examples mentioned**:
- TANGENT PROTOCOL - tracking when I get off-track during epiphanies
- TANGENT PROTOCOL LOG - where off-tracks are recorded
- PINNING PROTOCOL - saving knowledge before exploration

**These should be found early in Phase_0 because they affect how I operate.**

---

## STATEMENT 6: SUBSTRATE IS KNOWLEDGE SYSTEM ULTIMATELY

**User Statement**:
> "The purpose of the documents ultimately as I said is for them to be machine readable because my goal is eventually to move away from docs stored in the file system to docs stored in the file system fronted and indexed and injectable knowledge by Substrate."

**What This Means**:
- ✅ Current docs in filesystem are TEMPORARY
- ✅ End state: Substrate holds knowledge
- ✅ Filesystem docs are FRONTEND to Substrate
- ✅ Must be machine-readable (not prose, but structured)
- ✅ Must be indexable (searchable by Substrate)
- ✅ Must be injectable (usable in prompts/queries)

**Implication for this work**:
- Docs we create should be machine-readable (markdown with structure)
- Should be taggable/categorizable
- Should be designed to eventually move to Substrate
- Not throwaway; these are building blocks of knowledge system

---

## AUTHORITY HIERARCHY (For This Project)

**From highest to lowest authority**:

1. **AUTHORITATIVE-CHAT** (User statements in conversation)
   - Example: "Hemispheric is aspirational"
   - Priority: HIGHEST
   - When to use: Always trust these, update other docs if they conflict

2. **ARCHITECTURAL** (Vision documents, problem statements)
   - Example: HEMISPHERIC_SPECIALIZATION_ARCHITECTURE.md
   - Priority: HIGH
   - When to use: As foundation for decisions

3. **PROTOCOL** (How partnership works, pinning, tagging, etc.)
   - Example: TANGENT PROTOCOL, PINNING PROTOCOL
   - Priority: HIGH
   - When to use: As rules for how I operate

4. **IMPLEMENTATION** (Phase 4 code, component documentation)
   - Example: metadata_schema.py, temporal_reasoning.py
   - Priority: MEDIUM
   - When to use: Reference for current capabilities, but override by authoritative

5. **REFERENCE** (Analysis, synthesis, research)
   - Example: ARCHITECTURE_RECOVERY_ANALYSIS_DEC23.md
   - Priority: MEDIUM
   - When to use: For context and validation

6. **HISTORICAL** (Previous attempts, archived work)
   - Example: Old checkpoint files, previous session attempts
   - Priority: LOW
   - When to use: Only for learning from what failed

---

## NEXT SESSION REMINDER

**When next session starts**:
1. Read this file first (it's authority)
2. Know that infrastructure layering is: laptop → Jetson → storage → datacenter
3. Know that hemispheric is deactivated/aspirational
4. Know that chat statements take precedence over docs
5. Know that tagging taxonomy exists and needs to be found
6. Know that partnership protocols exist and need to be understood

---

**Status**: PINNED - Ready for future reference
**Authority Level**: HIGHEST
**Date Created**: December 24, 2025
**Git Status**: Committed and pushed (before exploration)


