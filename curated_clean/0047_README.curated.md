<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/EveAuxiliumAPI/scripts/README.md
PROCESSED: 2026-01-17T16:55:23.036118
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), tools/integration (0.80), security/governance (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# Build Validation Tools

This directory contains scripts to validate and test the .NET 9 requirements for the EveAuxiliumAPI project.

## validate-dotnet-version.sh / validate-dotnet-version.ps1

These scripts prevent .NET 8 regressions by checking for any .NET 8 references in:
- Project files (*.csproj, *.fsproj, *.vbproj)
- Documentation (*.md, *.cs)
- Configuration files (*.json, *.yml, *.yaml)

**Usage:**
```bash
# Linux/macOS
./scripts/validate-dotnet-version.sh

# Windows
.\scripts\validate-dotnet-version.ps1
```

## test-net9-endpoints.sh

This script verifies that the application runs correctly on .NET 9 and tests key endpoints:
- Health check endpoint for reliable startup detection
- Swagger UI accessibility
- OpenAPI specification generation
- Public endpoints functionality
- Authentication endpoints availability

The script uses health check polling instead of fixed delays to ensure reliable testing.

**Usage:**
```bash
./scripts/test-net9-endpoints.sh
```

## DAPR Development Scripts

### scripts/dapr/start-with-dapr.sh

Starts the application with DAPR sidecar for local development:
- Validates DAPR CLI installation
- Initializes DAPR runtime if needed
- Starts Redis container for state store
- Launches application with DAPR integration enabled

**Usage:**
```bash
./scripts/dapr/start-with-dapr.sh
```

### scripts/dapr/stop-dapr.sh

Stops the DAPR development environment:
- Stops DAPR sidecar
- Stops Redis container
- Optionally removes Redis container and data

**Usage:**
```bash
./scripts/dapr/stop-dapr.sh
```

## GitHub Actions Integration

To add automatic validation in CI, create `.github/workflows/validate-dotnet.yml`:

```yaml
name: Validate .NET Version
on: [push, pull_request]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v4
    - name: Setup .NET 9
      uses: actions/setup-dotnet@v4
      with:
        dotnet-version: '9.0.x'
    - name: Validate .NET version references
      run: ./scripts/validate-dotnet-version.sh
    - name: Test .NET 9 endpoints
      run: ./scripts/test-net9-endpoints.sh
```

## Integration with Build Process

Add validation to your build pipeline by running these scripts before deployment:

```bash
# Validate no .NET 8 regressions
./scripts/validate-dotnet-version.sh

# Build and test
dotnet build
./scripts/test-net9-endpoints.sh
```
