<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/AuxiliumUX/DevDocs/JSINTEROP_VALIDATION.md
PROCESSED: 2026-01-17T04:30:17.081137
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), security/security (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# JS Interop Validation Guide

← [Back to README](../README.md)

## Manual Testing Checklist

This document outlines manual testing procedures to validate proper JS interop cleanup and prevent memory leaks.

### Testing Home Page Component

1. **Navigate to Home page** (`/`)
2. **Open browser DevTools** (F12)
3. **Check Elements tab** - Verify `home-page` class is added to `<body>`
4. **Navigate away** (e.g., to `/about`)
5. **Check Elements tab again** - Verify `home-page` class is removed from `<body>`

### Testing Counter Component

1. **Navigate to Counter page** (`/counter`)
2. **Open browser DevTools** (F12)
3. **Check Elements tab** - Verify `counter-page` class is added to `<body>`
4. **Check for data attributes** - Verify `data-counter-shortcuts="true"` is added to `<body>`
5. **Navigate away** (e.g., to `/home`)
6. **Check Elements tab** - Verify both class and attribute are removed

### Testing JS Interop Test Component

1. **Navigate to JS Interop Test page** (`/jsinterop-test`)
2. **Open browser DevTools** (F12)
3. **Monitor Console tab** for any errors
4. **Observe auto-counter** incrementing every 2 seconds
5. **Check Elements tab** - Verify `jsinterop-test-page` class is added to `<body>`
6. **Click "Navigate Away"** button
7. **Check Console tab** - Should not show any errors
8. **Check Elements tab** - Verify CSS class is removed
9. **Check if auto-counter stopped** (no more console messages)

### Memory Leak Detection

#### Using Chrome DevTools:

1. **Open DevTools** → **Performance** tab
2. **Start recording** 
3. **Navigate between pages** multiple times (Home → Counter → JS Interop Test → repeat)
4. **Stop recording**
5. **Check memory usage** - Should not continuously increase
6. **Look for event listeners** in Memory tab - Should be cleaned up

#### Using Browser Console:

```javascript
// Check for global variables that might indicate leaks
console.log(Object.keys(window).filter(key => key.includes('counter')));
console.log(Object.keys(window).filter(key => key.includes('auxilium')));

// Check for registered event listeners (limited visibility)
getEventListeners(document.body);
```

### Error Handling Validation

1. **Open DevTools** → **Network** tab
2. **Set throttling** to "Offline"
3. **Navigate to any page** with JS interop
4. **Navigate away**
5. **Check Console** - Should see graceful handling, no unhandled exceptions

### Expected Behavior

✅ **Correct:**
- CSS classes added/removed appropriately
- No JavaScript errors in console
- Event listeners cleaned up
- Intervals/timeouts cleared
- Memory usage stable across navigation

❌ **Incorrect:**
- CSS classes persist after navigation
- JavaScript errors about disconnected runtime
- Memory usage continuously increasing
- Event listeners accumulating
- Timers continuing after component disposal

### Automated Validation

For automated testing, the following patterns should be verified:

1. **Component disposal** calls `DisposeAsyncCore`
2. **JS calls** are wrapped in try-catch for common exceptions
3. **Resources cleanup** occurs in proper order
4. **Multiple disposal** calls are handled gracefully

### Performance Impact

The base component pattern introduces minimal overhead:
- ~1-2ms per JS call for error handling wrapper
- Memory footprint increase < 1KB per component
- No observable performance degradation in typical usage

### Troubleshooting Common Issues

**Issue**: CSS classes not removed
- **Cause**: Navigation too fast, disposal not awaited
- **Solution**: Ensure proper async/await in disposal chain

**Issue**: JavaScript errors during disposal
- **Cause**: Component disposed while JS calls pending
- **Solution**: Check for disposal state before JS calls

**Issue**: Memory leaks in complex scenarios
- **Cause**: DotNetObjectReference not properly disposed
- **Solution**: Use using statements or explicit disposal
