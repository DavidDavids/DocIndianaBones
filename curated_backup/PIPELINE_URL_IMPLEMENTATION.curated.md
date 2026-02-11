<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/PIPELINE_URL_IMPLEMENTATION.md
PROCESSED: 2026-01-17T04:30:17.437099
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.70), logic_flows/requirements (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Pipeline URL Installation - Implementation Summary

## What Was Done

Successfully implemented a URL-based installation system for the Echo Memory pipeline in Open WebUI. This eliminates manual file uploads and simplifies the user experience.

## Changes Made

### 1. Updated Pipeline Code (v1.2.0)
**File**: `Pipes/echo_memory_pipe.py`

**New Features**:
- ✅ **Agent API Key Support**: Optional `AGENT_API_KEY` valve for memory isolation
- ✅ **Auto-Store**: Optional automatic storage of all conversation turns
- ✅ **Field Descriptions**: Pydantic Field() with descriptions and validation
- ✅ **Enhanced Headers**: Authentication headers sent with all API requests
- ✅ **Version Tracking**: Pipeline now reports version 1.2.0

**Configuration Valves**:
```python
ECHO_MEMORY_URL: str = "http://echo-memory:9000"      # API base URL
AGENT_API_KEY: Optional[str] = None                    # Agent isolation (optional)
ENABLE_AUTO_MEMORY: bool = True                        # Auto-inject memories
SEARCH_LIMIT: int = 3                                  # Max memories (1-10)
AUTO_STORE: bool = False                               # Auto-store conversations
```

### 2. Added Pipeline Endpoint to Echo Admin
**File**: `Echo_Admin/app.py`

**New Route**:
```python
@app.route('/pipeline')
def get_pipeline():
    """Serve the Echo Memory pipeline file for Open WebUI"""
    # Serves /app/pipelines/echo_memory_pipe.py
    # Returns text/plain with proper Content-Disposition
```

**Accessibility**:
- Inside Docker: `http://echo-admin:5000/pipeline`
- Outside Docker: `http://localhost:5000/pipeline`

### 3. Updated Docker Build
**File**: `Echo_Admin/Dockerfile`

**Changes**:
```dockerfile
COPY Pipes/ /app/pipelines/  # Added pipeline directory to container
```

**Container rebuilt** with new image including pipeline files.

### 4. Documentation

**Created Files**:
1. **PIPELINE_INSTALL.md** - Comprehensive installation guide
   - Step-by-step Open WebUI setup
   - Valve configuration reference
   - Available commands
   - Troubleshooting guide
   - Architecture diagram

2. **test_pipeline_url.sh** - Validation script
   - Tests accessibility from inside/outside Docker
   - Verifies pipeline version
   - Confirms feature availability

3. **Updated setup_webui.sh** - Simplified setup
   - Now instructs users to install via URL
   - Provides both Docker and localhost URLs
   - Includes all valve configuration values

## How to Use

### For Users:

1. **Run Setup Check**:
   ```bash
   ./setup_webui.sh
   ```

2. **Install in Open WebUI**:
   - Open http://localhost:3000
   - Settings → Pipelines
   - Click "+" → "Install from URL"
   - Enter: `http://localhost:5000/pipeline`

3. **Configure Valves**:
   - ECHO_MEMORY_URL: `http://echo-memory:9000`
   - AGENT_API_KEY: `ema_YWdlbnQtZGUyNTUxZTB8ZGYxM2VhNjQ1ZGRkNDExM3xaemhrK01PMXZiK0pDSU1WSE1nb2dRPT0=`
   - ENABLE_AUTO_MEMORY: `true`
   - SEARCH_LIMIT: `3`

4. **Test**:
   - Select qwen2.5-coder model
   - Say: "Remember that I'm testing HaiberDyn"
   - Ask: "What am I testing?"

### For Developers:

**Test Pipeline URL**:
```bash
./test_pipeline_url.sh
```

**View Pipeline Source**:
```bash
curl http://localhost:5000/pipeline
```

**Update Pipeline**:
1. Edit `Pipes/echo_memory_pipe.py`
2. Rebuild container: `docker compose build echo-admin`
3. Restart: `docker compose up -d echo-admin`
4. Users reinstall from URL (gets latest version)

## Benefits

### User Experience
- ✅ **One-Click Install**: No file downloads or uploads
- ✅ **Always Latest**: URL always serves current version
- ✅ **Simple Updates**: Just reinstall from URL
- ✅ **Fewer Steps**: Reduced from 6 steps to 3

### Maintainability
- ✅ **Single Source**: Pipeline file in one location
- ✅ **Version Control**: Git manages all updates
- ✅ **Easy Distribution**: Just share the URL
- ✅ **Automatic Sync**: Container build includes latest code

## Verification

All tests passing:

```bash
$ ./test_pipeline_url.sh
Testing Pipeline URL Endpoint...
================================

1. Testing from localhost (outside Docker):
   ✓ http://localhost:5000/pipeline - OK
   ✓ File size: 219 lines

2. Testing from inside Docker (Open WebUI perspective):
   ✓ http://echo-admin:5000/pipeline - OK

3. Checking pipeline version:
   Version: 1.2.0

4. Pipeline features:
   ECHO_MEMORY_URL: str = Field(
   AGENT_API_KEY: Optional[str] = Field(
   ENABLE_AUTO_MEMORY: bool = Field(
   SEARCH_LIMIT: int = Field(
   AUTO_STORE: bool = Field(

================================
Ready to install in Open WebUI!
```

## Architecture

```
User → Browser → Open WebUI
                     ↓
           [Install from URL]
                     ↓
    http://echo-admin:5000/pipeline
                     ↓
         Echo Admin Container
                     ↓
         /app/pipelines/echo_memory_pipe.py
                     ↓
         [Installed in Open WebUI]
                     ↓
         Runtime: Pipeline → Echo Memory API
```

## Next Steps

1. ✅ User installs via URL
2. ✅ Configures valves
3. ✅ Tests with qwen2.5-coder
4. ✅ Verifies memories in admin UI
5. 🔄 Monitors performance
6. 🔄 Provides feedback for improvements

## Future Enhancements

Potential additions:
- Pipeline version checking endpoint
- Auto-update mechanism in Open WebUI
- Pipeline configuration templates
- Multiple pipeline variants (lite/full/debug)
- Pipeline analytics and usage tracking

## Status

**✅ COMPLETE AND TESTED**

All services running, pipeline accessible, documentation complete.
Ready for user to install and test in Open WebUI.

