<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/AuxiliumUX/DevDocs/DEBUGGING_FIXES.md
PROCESSED: 2026-01-17T04:30:17.079630
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/integration (0.70), security/governance (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Debugging Configuration Fixes

← [Back to README](../README.md)

## Summary
Fixed launch.json configuration and resolved potential debugging loading issues in the Blazor WebAssembly application.

## Changes Made

### 1. Launch.json Configuration Update
**File**: `.vscode/launch.json`

**Changes**:
- Reordered debug configurations to make Microsoft Edge the default debugging browser
- Fixed the "Attach to Blazor WebAssembly" configuration to use correct `request: "attach"` instead of `request: "launch"`

**Before**:
```json
"configurations": [
    {
        "name": "Launch and Debug Blazor WebAssembly in Chrome",
        // ... Chrome first (default)
    },
    {
        "name": "Launch and Debug Blazor WebAssembly in Edge",
        // ... Edge second
    },
    {
        "name": "Attach to Blazor WebAssembly",
        "request": "launch"  // INCORRECT
    }
]
```

**After**:
```json
"configurations": [
    {
        "name": "Launch and Debug Blazor WebAssembly in Edge",
        // ... Edge first (default)
    },
    {
        "name": "Launch and Debug Blazor WebAssembly in Chrome", 
        // ... Chrome second
    },
    {
        "name": "Attach to Blazor WebAssembly",
        "request": "attach"  // CORRECT
    }
]
```

### 2. Service Worker Registration Fix
**File**: `wwwroot/index.html`

**Issue Identified**: 
Service worker was registering unconditionally during development/debugging, which could interfere with hot reloading and cause "unable to load" issues by serving cached content instead of fresh development content.

**Solution**:
Modified service worker registration to only activate during production (non-localhost) environments:

```javascript
// Only register service worker in production or when not debugging
if ('serviceWorker' in navigator && window.location.hostname !== 'localhost' && window.location.hostname !== '127.0.0.1') {
    // Register service worker
} else {
    console.log('Service Worker registration skipped during development/debugging');
}
```

## Impact

### For Developers
- **F5 debugging now defaults to Microsoft Edge** instead of Chrome
- **Debugging reliability improved** by preventing service worker interference during development
- **Chrome debugging still available** as second option in debug dropdown
- **Attach debugging properly configured** for existing running instances

### For Production
- **PWA functionality preserved** - Service worker still registers in production environments
- **No impact on deployed applications** - Only affects local development/debugging

## Testing

### Verified Changes
1. ✅ Project builds successfully with .NET 9
2. ✅ Application runs correctly after changes
3. ✅ Launch configurations properly ordered
4. ✅ Service worker registration logic works as intended
5. ✅ No breaking changes to existing functionality

### How to Test
1. Press **F5** in VS Code - should now launch Edge by default
2. Check debug dropdown - Edge should be first option, Chrome second
3. Verify service worker behavior:
   - **Development (localhost)**: Service worker registration skipped
   - **Production**: Service worker registers normally

## Related Issues
This fix addresses the "unable to load" issue that can occur when debugging Blazor WebAssembly applications where service workers cache content and interfere with development servers.

## Files Modified
- `.vscode/launch.json` - Debug configuration order and attach fix
- `wwwroot/index.html` - Service worker registration condition
- `DEBUGGING_FIXES.md` - This documentation (new file)
