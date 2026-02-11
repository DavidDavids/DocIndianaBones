<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/AuxiliumUX/DevDocs/JSINTEROP_PATTERNS.md
PROCESSED: 2026-01-17T04:30:17.080513
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.50)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# JavaScript Interop and Async Disposal Patterns

← [Back to README](../README.md)

## Overview

This document outlines the standardized patterns for implementing JavaScript interop in Blazor components with proper cleanup and resource management.

## Base Component Pattern

All components that use JavaScript interop should inherit from `JsInteropComponentBase` which provides:

- Standardized `IAsyncDisposable` implementation
- Safe JS invocation methods with error handling
- Automatic cleanup during component disposal

### Usage Example

```csharp
@page "/my-component"
@inherits JsInteropComponentBase

<div>My Component Content</div>

@code {
    protected override async Task OnAfterRenderAsync(bool firstRender)
    {
        if (firstRender)
        {
            // Safe JS invocation - errors are handled automatically
            await SafeInvokeVoidAsync("myJsFunction", "parameter1", 42);
        }
    }

    protected override async ValueTask DisposeAsyncCore()
    {
        // Cleanup JS resources
        await SafeInvokeVoidAsync("cleanup", "myComponent");
        
        // Remove event listeners
        await SafeInvokeVoidAsync("removeEventListener", "resize", "myHandler");
    }
}
```

## Error Handling

The base class automatically handles common JS interop exceptions:

- **JSDisconnectedException**: Occurs when the client disconnects during JS calls
- **ObjectDisposedException**: Occurs when JSRuntime is disposed during shutdown

## Best Practices

### 1. Always Use Safe Methods

```csharp
// ✅ Good - Uses safe wrapper with error handling
await SafeInvokeVoidAsync("myFunction");

// ❌ Avoid - Direct JSRuntime calls without error handling
await JSRuntime.InvokeVoidAsync("myFunction");
```

### 2. Resource Cleanup

Always clean up resources in `DisposeAsyncCore`:

```csharp
protected override async ValueTask DisposeAsyncCore()
{
    // Remove event listeners
    await SafeInvokeVoidAsync("removeEventListener", "scroll", "myScrollHandler");
    
    // Clear intervals/timeouts
    await SafeInvokeVoidAsync("clearInterval", intervalId);
    
    // Cleanup third-party libraries
    await SafeInvokeVoidAsync("destroyLibraryInstance", instanceId);
}
```

### 3. CSS Class Management

For components that add CSS classes to body or other elements:

```csharp
private const string COMPONENT_CSS_CLASS = "my-component-active";

protected override async Task OnAfterRenderAsync(bool firstRender)
{
    if (firstRender)
    {
        await SafeInvokeVoidAsync("eval", $"document.body.classList.add('{COMPONENT_CSS_CLASS}')");
    }
}

protected override async ValueTask DisposeAsyncCore()
{
    await SafeInvokeVoidAsync("eval", $"document.body.classList.remove('{COMPONENT_CSS_CLASS}')");
}
```

### 4. Event Listeners

For components that add event listeners:

```csharp
private readonly string _listenerId = Guid.NewGuid().ToString();

protected override async Task OnAfterRenderAsync(bool firstRender)
{
    if (firstRender)
    {
        // Add event listener with unique identifier
        await SafeInvokeVoidAsync("addResizeListener", _listenerId, DotNetObjectReference.Create(this));
    }
}

protected override async ValueTask DisposeAsyncCore()
{
    // Remove event listener
    await SafeInvokeVoidAsync("removeResizeListener", _listenerId);
}

[JSInvokable]
public void OnResize()
{
    // Handle resize event
}
```

## Memory Leak Prevention

1. **Remove all event listeners** in disposal
2. **Clear intervals and timeouts** 
3. **Dispose DotNetObjectReference instances**
4. **Clean up third-party library instances**
5. **Remove CSS classes** added to global elements

## Testing Cleanup

To verify proper cleanup:

1. Navigate to a component that uses JS interop
2. Check browser dev tools for active event listeners
3. Navigate away from the component
4. Verify event listeners are removed
5. Check for any remaining references or intervals

## Components Using JS Interop

### Current Components

- **Home.razor**: Adds/removes CSS class to body element

### Implementation Checklist

- [x] Home.razor implements proper async disposal
- [x] Base component pattern established
- [x] Error handling standardized
- [x] Documentation created
- [ ] Integration tests for cleanup validation

## Migration Guide

For existing components using JS interop:

1. Change `@inject IJSRuntime JSRuntime` to `@inherits JsInteropComponentBase`
2. Replace `@implements IAsyncDisposable` with inheritance
3. Replace `JSRuntime.InvokeVoidAsync` with `SafeInvokeVoidAsync`
4. Move cleanup logic from `DisposeAsync` to `DisposeAsyncCore`
5. Remove manual error handling (now handled by base class)

## Future Enhancements

- Consider adding logging for debugging JS interop issues
- Add performance monitoring for JS calls
- Create specialized base classes for common patterns (event listeners, intervals, etc.)
