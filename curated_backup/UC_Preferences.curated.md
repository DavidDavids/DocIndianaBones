<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/architecture/HaiberDyn_Memory/UseCases/PersonalMemory/UC_Preferences.md
PROCESSED: 2026-01-17T04:30:18.484106
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/implementation (1.00), technical_architecture/requirements (0.80), security/governance (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Use Case: Preferences & Dislikes

## Description
The agent remembers user preferences, dislikes, habits, and stable behavioral patterns.  
This includes explicit preferences (“I like X”) and inferred patterns (“You tend to choose Y”).

## Trigger Conditions
- User expresses a preference  
- User rejects something  
- User repeatedly chooses the same option  
- User corrects the agent’s assumptions  

## Expected Behavior
- Store preferences with confidence levels  
- Update preferences when contradicted  
- Use preferences to anticipate needs and personalize responses  

## Memory Requirements
- **HOT:** active preference context  
- **WARM:** long-term preference store  
- **COLD:** historical preference evolution  

## Safety Rules
- Never assume preference permanence  
- Always allow user override  
- Avoid overfitting on limited data  

## Implementation Notes
- JSONL for preference events  
- DB metadata for preference categories  

