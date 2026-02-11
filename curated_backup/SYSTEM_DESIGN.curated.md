<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/SYSTEM_DESIGN.md
PROCESSED: 2026-01-17T04:30:18.001928
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.60), logic_flows/integration (0.40)

> **TYPE**: ambiguous

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Three-Tier System Architecture

## Overview

This document describes how we manage the evolution of HaiberDyn system from vision to implementation.

## Three Tiers

### Level 1: VISION (User owns this)
- What does the system DO for users?
- High-level blocks and major components
- Your macro view of the system
- Written in plain language, diagrams
- NO implementation details

### Level 2: INTERMEDIATE ARCHITECTURE (AI writes, User approves)
- How Level 1 components connect
- Technology choices and rationale
- Detailed but still human-readable specs
- Tied to Level 1 with traceable IDs
- Links down to Level 3

### Level 3: CODE (AI implements)
- Actual implementation
- Traceable comments linking back to Level 2
- Implementation details
- Should not surprise based on Level 2

## The Process

1. **Phase 1 - Audit**: AI reads swamp_cleanup/ and processing/ directories
   - Report findings: what worked, what broke, why it broke
   - Create PROCESSING_LOG.md
   - User reviews log

2. **Phase 2 - Extract Level 1**: User refines vision
   - What does system do?
   - What are major components?
   - How do they interact at macro level?
   - User writes/refines, AI stays silent

3. **Phase 3 - Level 1 Approval**: User says "APPROVED"
   - Cannot proceed to Level 2 without this

4. **Phase 4 - Build Level 2**: AI writes specs from Level 1
   - One component at a time
   - User reviews and approves each
   - Cannot proceed to implementation without approval

5. **Phase 5 - Implement Level 3**: AI codes from Level 2
   - Follow traceable specs
   - Link code back to Level 2
   - User tests from UI
   - If works: move to next component
   - If breaks: trace back to which Level 2 assumption was wrong

## Key Principle

**User sees the system at their level of detail (Level 1).**
**AI translates that to implementation details below.**
**Traceability ensures no drift between vision and code.**

