<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/operations/VERSION_SCHEME.md
PROCESSED: 2026-01-17T04:30:18.499103
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.70), state_management/requirements (0.30)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# HaiberDyn Versioning Scheme

**Effective Date**: 2025-12-18

---

## Version Format

```
MAJOR.MINOR.MICRO.BUILDID

Examples:
  1.1.0.0      = Phase B.1 (base pre-prod)
  1.1.0.1      = Phase B.1 (first build)
  1.1.1.0      = Phase B.1.1 (dev start)
  1.1.1.352.1  = Phase B.1.1 (Julian day 352, build 1)
  1.1.1.352.2  = Phase B.1.1 (Julian day 352, build 2)
  1.2.0.0      = Phase B.2 (base pre-prod when ready)
  1.2.1.0      = Phase B.2.1 (dev start)
  1.2.1.353.1  = Phase B.2.1 (Julian day 353, build 1)
```

---

## Component Breakdown

| Position | Name | Purpose | Range | Notes |
|----------|------|---------|-------|-------|
| 1 | MAJOR | Phase | 1-9 | B.1=1, B.2=2, etc |
| 2 | MINOR | Sub-release | 0-9 | 0=baseline, 1+=hotfixes |
| 3 | MICRO | Release status | 0 (pre-prod) / 1+ (dev) | 0=stable, 1+=dev |
| 4 | BUILDID | Julian date + build counter | 0-365.999 | YY+day.counter |

---

## Examples

### Pre-Production (Stable for Testing)

```
v1.1.0.0   = Phase B.1, Release 0, Stable, Build 0
            (Ready for user testing)

v1.1.0.1   = Phase B.1, Release 0, Stable, Build 1
            (First rebuild of stable)

v1.1.1.0   = Phase B.1, Release 1, Dev start
            (Development began on B.1.1)
```

### Development (Next Features)

```
v1.1.1.352.1  = Phase B.1.1, Dev, Julian day 352 (Dec 18), Build 1
               (Started Phase B.1.1 development on Dec 18)

v1.1.1.352.2  = Phase B.1.1, Dev, Julian day 352, Build 2
               (Rebuilt same day after fixes)

v1.1.1.353.1  = Phase B.1.1, Dev, Julian day 353 (Dec 19), Build 1
               (Next day development continues)

v1.2.1.001.1  = Phase B.2, Dev, Julian day 001 (Jan 1), Build 1
               (Dev started new year on B.2.1)
```

### Migration to Pre-Prod

```
v1.1.1.0      = Phase B.1.1 ready for pre-prod testing
               (Remove Julian date + counter when stable)

v1.1.1.1      = Phase B.1.1, Rebuild 1
               (Hotfix or rebuild needed)

v1.2.0.0      = Phase B.2 ready for pre-prod testing
               (Major release to pre-prod)
```

---

## Workflow Example

### Day 1: Create Pre-Prod Release

```bash
# Phase B.1 is stable for testing
git tag -a v1.1.0.0 -m "Phase B.1: Semantic RAG - Ready for testing"
git push origin v1.1.0.0

# Update VERSION file
echo "1.1.0.0" > VERSION
git add VERSION && git commit -m "Version: 1.1.0.0"
```

### Day 1: Start Phase B.2 Development

```bash
# Calculate Julian date
# Dec 18, 2025 = day 352 of year
# Build counter starts at 1

git tag -a v1.1.1.352.1 -m "Start Phase B.1.1 dev (advanced features)"
git push origin v1.1.1.352.1

# Update VERSION file
echo "1.1.1.352.1" > VERSION
git add VERSION && git commit -m "Version: 1.1.1.352.1 (dev start)"
```

### Day 1-2: Development Continues (Same Day)

```bash
# Multiple builds same day
git tag -a v1.1.1.352.2 -m "Phase B.1.1: HNSW implementation"
git push origin v1.1.1.352.2

echo "1.1.1.352.2" > VERSION
git add VERSION && git commit -m "Version: 1.1.1.352.2 (HNSW indexing)"
```

### Day 2: Next Day Development

```bash
# Dec 19, 2025 = day 353
git tag -a v1.1.1.353.1 -m "Phase B.1.1: Batch operations"
git push origin v1.1.1.353.1

echo "1.1.1.353.1" > VERSION
git add VERSION && git commit -m "Version: 1.1.1.353.1 (day 353, build 1)"
```

### Week 1: Ready for Pre-Prod

```bash
# Development stable, ready to move to pre-prod
# Remove Julian date + counter when promoting
git tag -a v1.1.1.0 -m "Phase B.1.1: Advanced Indexing - Ready for pre-prod"
git push origin v1.1.1.0

echo "1.1.1.0" > VERSION
git add VERSION && git commit -m "Version: 1.1.1.0 (pre-prod ready)"

# Deploy to pre-prod
docker-compose -f docker-compose.prod.yml build --no-cache
docker-compose -f docker-compose.prod.yml down
docker-compose -f docker-compose.prod.yml up -d
```

---

## Julian Date Calculation

### Quick Reference (2025)

```
Dec 18 = Day 352
Dec 19 = Day 353
Dec 20 = Day 354
...
Dec 31 = Day 365

Jan 1 = Day 001
Jan 2 = Day 002
...
```

### Python Script

```python
from datetime import datetime

def get_julian_day(date=None):
    """Get Julian day (1-365/366) for date"""
    if date is None:
        date = datetime.now()

    jan_1 = datetime(date.year, 1, 1)
    julian_day = (date - jan_1).days + 1
    return julian_day

# Usage
print(get_julian_day())  # Today's Julian day
# Output for Dec 18: 352
```

### Shell Script

```bash
#!/bin/bash
# Get Julian day for version string

JULIAN_DAY=$(date +%j)
BUILD_NUM=${1:-1}

echo "${JULIAN_DAY}.${BUILD_NUM}"

# Usage
# ./get_version.sh 1
# Output for Dec 18: 352.1
```

---

## Git Tag Convention

### Tag Format

```
v{MAJOR}.{MINOR}.{MICRO}.{JULIAN}.{BUILD}

Examples:
v1.1.0.0              Pre-prod stable
v1.1.1.352.1          Dev day 352, build 1
v1.1.1.352.2          Dev day 352, build 2
v1.2.1.001.1          Dev day 1, build 1
```

### Tag Commands

```bash
# Pre-prod stable release (no Julian date)
git tag -a v1.1.0.0 -m "Phase B.1 ready"
git push origin v1.1.0.0

# Dev release (with Julian date + build counter)
git tag -a v1.1.1.352.1 -m "Phase B.1.1 dev start"
git push origin v1.1.1.352.1

# List all tags
git tag -l "v1.1*"

# Show specific tag
git show v1.1.0.0
```

---

## Automation: VERSION File

Create `VERSION` file at root:

```
1.1.0.0
```

Update on each commit:

```bash
# Dev: auto-increment Julian date + build
./scripts/update_version.sh

# Pre-prod: increment MINOR or PATCH
echo "1.1.0.1" > VERSION
git add VERSION && git commit -m "Version bump to 1.1.0.1"
```

---

## Docker Image Tags

Match version scheme:

```dockerfile
# Pre-prod image
haiberdyn:1.1.0.0
haiberdyn:latest-prod

# Dev image
haiberdyn:1.1.1.352.1
haiberdyn:latest-dev
```

Build commands:

```bash
# Pre-prod
VERSION=$(cat VERSION)
docker build -t haiberdyn:${VERSION} -t haiberdyn:latest-prod .
docker push haiberdyn:${VERSION}

# Dev
VERSION=$(cat VERSION)
docker build -t haiberdyn:${VERSION} -t haiberdyn:latest-dev .
```

---

## Summary

**Pre-Production Versions**:
- `MAJOR.MINOR.0.0` - No Julian date, static
- Example: `1.1.0.0`, `1.1.0.1`, `1.1.1.0`

**Development Versions**:
- `MAJOR.MINOR.1.JULIAN.BUILD` - With Julian date + counter
- Example: `1.1.1.352.1`, `1.1.1.353.2`

**Promotion to Pre-Prod**:
- Remove Julian date when stable
- Example: `1.1.1.352.1` → `1.1.1.0`

**Next Phase**:
- Increment MINOR
- Example: `1.1.*` → `1.2.*`

---


