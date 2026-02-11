<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/02_Operational_UC2_ReusableProcedures.md
PROCESSED: 2026-01-17T04:30:17.358840
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), memory/architecture (0.80), logic_flows/requirements (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Use Case: Reusable Procedures and Patterns

**Domain**: Operational Memory
**Tier**: WARM (actively used procedures) + COLD (archived procedures)
**Priority**: High
**Status**: Core functionality

## Overview

Many operational tasks follow similar patterns - deployment procedures, debugging approaches, testing patterns, data processing workflows. The agent must learn and reuse these patterns, enabling the user to accomplish routine tasks faster by building on previous successful approaches.

## Goals

- Capture successful operational procedures
- Enable reuse of patterns across similar tasks
- Reduce repetition for commonly repeated workflows
- Track procedure effectiveness and evolution
- Surface applicable procedures when relevant task is detected
- Build procedure library over time

## Actors

- **User**: Performing tasks that follow patterns
- **Echo Agent**: Recognizes patterns and suggests reuse
- **Memory System**: Stores procedures in WARM with variant tracking
- **Procedure Library**: Indexed procedures for rapid retrieval

## Preconditions

- User has completed similar task at least once before
- Procedure has been explicitly marked as "successful" or learned pattern
- Procedure details are stored in WARM memory
- Pattern recognition can identify when procedure is applicable

## Main Flow

1. User completes a new deployment procedure successfully
2. Agent recognizes the multi-step process was successful
3. Agent stores procedure in WARM as reusable: "Production deployment - Node.js to EC2"
4. Agent captures:
   - Step-by-step instructions
   - Preconditions and success criteria
   - Variations discovered
   - Common pitfalls and how to avoid them
   - Links to relevant scripts/documentation
5. Days later, user starts similar deployment
6. Agent detects scenario matches stored procedure
7. Agent proactively offers: "This looks like a prod deployment. Want me to walk you through the standard procedure?"
8. User approves or modifies
9. Agent executes procedure, adapting for current context
10. Procedure succeeds faster with fewer errors
11. User reports any variations from standard procedure
12. Procedure in WARM is updated with new variation

## Alternate Flows

### Procedure Adaptation

1. Standard procedure exists but current situation has variables
2. Agent: "The standard proc is X, but we need to adapt for Y because Z"
3. User approves adaptation
4. Adapted version is stored as a variant of base procedure
5. Base procedure and variants tracked together in transformation chain

### Procedure Consolidation

1. Multiple similar procedures exist in WARM
2. Agent detects they're 85%+ identical
3. Agent suggests consolidation: "These three deploy procedures could be one"
4. User reviews and approves consolidation
5. Procedures merged with conditionals for variations
6. Older variants archived to COLD

### Procedure Failure Analysis

1. Procedure is followed but fails unexpectedly
2. Agent captures failure details
3. Post-mortem analysis determines why procedure failed
4. Procedure in WARM is updated with additional precondition or warning
5. Cause of failure documented in procedure notes

## Success Criteria

- Second execution of same procedure takes 50% less time
- Agent correctly identifies applicable procedures 95%+ of the time
- Procedure library grows to 50+ reusable patterns after 6 months
- Procedure success rate (first attempt success) exceeds 90%
- User doesn't have to repeat instructions for standard procedures

## Exceptions

- Procedure no longer applicable (technology changed)
- Procedure created by different user, availability/permissions unclear
- Procedure has too many variables to be generalizable
- User intentionally modifies procedure for learning/experimentation

## Related Memories

- Deployment procedures and their variants
- Testing patterns and automation scripts
- Data processing workflows
- Debugging checklists
- Code review procedures
- Documentation generation workflows
- Troubleshooting decision trees

## Tier Transitions

```
Successful Task Completion (HOT)
    ↓ (identified as reusable pattern)
Emerging Procedure (WARM, low confidence)
    ↓ (successful reuse 3+ times)
Established Procedure (WARM, high confidence)
    ↓ (replaced by newer procedure)
Historical Procedure (COLD)
```

## Governance Notes

- **Shareability**: Procedures marked as shareable can be accessed by other agents/users with appropriate permissions
- **Immutability**: Procedure versions preserved; variants don't overwrite originals
- **Attribution**: Track who discovered the procedure and who has used it
- **Testing**: Procedures should be testable/reproducible
- **Deprecation**: Old procedures marked deprecated but preserved in COLD

