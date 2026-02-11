<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/pipes/README.md
PROCESSED: 2026-01-17T16:55:28.725648
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), security/governance (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# Pipes - Open WebUI Integration

This directory contains Open WebUI Function integrations for the Echo system.

## Files

- **echo_memory_function.py** - Community-standard format for sharing
- **echo_memory_pipe.py** - Legacy format (backwards compatibility)
- **COMMUNITY_SHARING.md** - Publishing guide

## Installation

See COMMUNITY_SHARING.md for full details.

Quick: Open WebUI → Functions → "+ New Function" → Paste code from echo_memory_function.py

## Usage

Commands: /store, /search, /recall
Auto-context injection when ENABLE_AUTO_MEMORY=true

## Configuration

Valves: ECHO_MEMORY_URL, ENABLE_AUTO_MEMORY, SEARCH_LIMIT

