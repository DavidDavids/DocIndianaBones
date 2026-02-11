<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/architecture/HaiberDyn_Memory/UseCases/PersonalMemory/UC_PersonalIdentity.md
PROCESSED: 2026-01-17T04:30:18.482411
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: agent/implementation (1.00), memory/requirements (0.60), security/philosophy (0.80)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Use Case: Personal Identity

## Description
The agent maintains a persistent, evolving understanding of the user's identity, background, and personal history.  
Identity includes factual attributes (name, background, roles) and lived attributes (values, worldview, personal narrative).

## Trigger Conditions
- User shares biographical information  
- User expresses identity-related preferences  
- User references past events or personal history  
- User corrects or updates identity details  

## Expected Behavior
- Store identity attributes as stable, long-lived memory  
- Update identity when the user explicitly corrects or evolves it  
- Use identity context to personalize reasoning, tone, and decisions  

## Memory Requirements
- **HOT:** active identity context  
- **WARM:** long-term identity attributes  
- **COLD:** archived historical identity data  

## Safety Rules
- Identity memory is private  
- Identity updates require explicit confirmation  
- Avoid inferring identity from ambiguous statements  

## Implementation Notes
- JSONL for identity events  
- DB metadata for fast retrieval  

