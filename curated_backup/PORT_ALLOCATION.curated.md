<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/PORT_ALLOCATION.md
PROCESSED: 2026-01-17T04:30:17.439143
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.70), security/governance (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Port Allocation - DO NOT USE PORT 8000 RANGE

**CRITICAL: Avoid 8000-8009 - too many services conflict there**

## Echo Services

| Service | Port | Status |
|---------|------|--------|
| Memory API | 7700 | ✓ Active |
| Admin UI | 5000 | ✓ Active |  
| Agent | 12377 | ✓ Active |
| Ollama | 11434 | External |

All internal services redirected away from 8000 range to prevent conflicts with:
- System processes
- Development tools
- Other Docker containers

