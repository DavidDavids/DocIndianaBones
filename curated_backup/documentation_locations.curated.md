<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/documentation_locations.md
PROCESSED: 2026-01-17T04:30:17.409326
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.70), state_management/requirements (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Documentation Locations

This file contains the locations of important documentation files for the project. These references should be updated as new documentation is added or moved.

## Docker Deployment
- [docs/DOCKER_DEPLOYMENT_STRATEGY.md](../docs/DOCKER_DEPLOYMENT_STRATEGY.md)
- [docs/DOCKER_GUIDE.md](../docs/DOCKER_GUIDE.md)

## Echo System
- [docs/ECHO_QUICK_START.md](../docs/ECHO_QUICK_START.md)
- [echo_docs/INTELLIGENT_MEMORY_SPEC.md](../echo_docs/INTELLIGENT_MEMORY_SPEC.md)
- [echo_docs/SMART_SUMMARIZATION.md](../echo_docs/SMART_SUMMARIZATION.md)

## Pipeline and Integration
- [echo_docs/PIPELINE_INSTALL.md](../echo_docs/PIPELINE_INSTALL.md)
- [echo_docs/PIPELINE_URL_IMPLEMENTATION.md](../echo_docs/PIPELINE_URL_IMPLEMENTATION.md)
- [echo_docs/OPENWEBUI_INTEGRATION_TRACKING.md](../echo_docs/OPENWEBUI_INTEGRATION_TRACKING.md)

## Memory Design
- [Echo_Memory/GROUNDING_MEMORIES_DESIGN.md](../Echo_Memory/GROUNDING_MEMORIES_DESIGN.md)
- [Echo_Memory/K8S_DEPLOYMENT.md](../Echo_Memory/K8S_DEPLOYMENT.md)

## Browser Testing
- [echo_docs/BROWSER_TESTING.md](../echo_docs/BROWSER_TESTING.md)

---

## Current Project State (Dec 16, 2025)

### Echo System Architecture
- **Echo_Memory**: Persistent storage API on port 9000 (internal 8000)
- **Echo_Admin**: Operations UI on port 5000 - serves filter code at `/pipeline`
- **Echo_Agent**: CLI tool for memory commands (no API, runs REPL)
- **WebUI**: Front-end at port 3000

### Filter Installation
1. Get filter code from: `http://echo-admin:5000/pipeline` (raw Python file)
2. In WebUI Settings → Functions, paste the code
3. Configure with Agent ID (e.g., `agent-de2551e0`)
4. Filter has `inlet()` and `outlet()` methods for memory injection

### Active Issues
- **Filter not executing**: Filter installs but inlet/outlet methods never called
- **Memory not storing/retrieving**: Even if filter worked, memory flow is unclear
- **Root cause**: Need to debug why filter methods don't execute in WebUI

### Architecture Decision (This Session)
- Echo_Agent remains **CLI-only** (no Flask/API for now)
- Filter serves from **Echo_Admin** (already running web service)
- Focus: Get memory flow working end-to-end through the filter
- Future: Echo_Agent becomes orchestrator when memory is solid

### Deprecated/Removed
- Removed sidecar monitoring (was in `/Echo/sidecar/filter_dev_sidecar.py`)
- Removed Flask API from Echo_Agent (reverted to CLI)
- Removed `dev_deploy_filter.py` (not needed)
