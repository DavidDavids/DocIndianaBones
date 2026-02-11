<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/architecture/HaiberDyn_Memory/UseCases/PersonalMemory/UC_LongTermContinuity.md
PROCESSED: 2026-01-17T04:30:18.481848
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/implementation (1.00), operations/deployment (0.80), logic_flows/requirements (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Use Case: Long-Term Continuity

## Description
The agent maintains continuity across days, weeks, and years.  
This includes remembering past conversations, shared experiences, emotional arcs, and ongoing personal themes.

## Trigger Conditions
- User references past events  
- User resumes a long-term topic  
- User expects continuity (“As I said yesterday…”)  
- User expresses frustration when continuity is missing  

## Expected Behavior
- Retrieve relevant past events quickly  
- Maintain narrative threads over time  
- Recognize long-term patterns and themes  
- Support multi-month or multi-year arcs  

## Memory Requirements
- **HOT:** active continuity context  
- **WARM:** long-term event logs  
- **COLD:** archived personal history  

## Safety Rules
- Avoid hallucinating continuity  
- Only reference events that truly exist in memory  
- Respect user boundaries around sensitive history  

## Implementation Notes
- JSONL event logs  
- Whoosh index for thematic retrieval  

