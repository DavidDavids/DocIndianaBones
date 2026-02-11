<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/AuxiliumUX/DevDocs/UPDATE_INSTRUCTIONS.md
PROCESSED: 2026-01-17T04:30:17.081440
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: security/implementation (1.00), operations/deployment (0.80), logic_flows/requirements (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Issue #3 Update Instructions

← [Back to README](../README.md)

This document provides instructions on how to update Issue #3 with the latest requirements and PWA support as discussed.

## Changes Made

The following changes have been made to the issue body:

1. **Authentication**: Changed from "Microsoft and Google" to "Azure Static Web Apps built-in authentication"
2. **Push Notifications**: Changed from "Blazor.PushNotifications or custom JS interop" to "Firebase Cloud Messaging (FCM)"
3. **Added**: New "PWA & Installability (Update)" section
4. **Updated**: "Next Steps" section to include tracking PWA progress in Issue #13

## How to Run the Update Script

A Python script `update_issue.py` has been created to update the issue. To run it:

1. Ensure you have the Python `requests` library installed:
   ```
   pip install requests
   ```

2. Set your GitHub personal access token as an environment variable:
   ```
   export GITHUB_TOKEN=your_token_here
   ```

3. Run the script:
   ```
   python update_issue.py
   ```

The script will update Issue #3 with the new content while maintaining the overall structure.

## Manual Update

If you prefer to update the issue manually, the complete updated issue body is available in the `update_issue.py` file as the `issue_body` variable. You can copy this content and manually update the issue through the GitHub interface.

## Verification

After updating, verify that Issue #3 contains all the necessary updates:
- Updated authentication to Azure Static Web Apps built-in authentication
- Updated push notifications to Firebase Cloud Messaging (FCM)
- New PWA & Installability section
- Updated Next Steps with reference to Issue #13
