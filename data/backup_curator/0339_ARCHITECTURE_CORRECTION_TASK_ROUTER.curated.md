<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/post_review_waste/task/ARCHITECTURE_CORRECTION_TASK_ROUTER.md
PROCESSED: 2026-01-17T16:55:25.908503
NOTE: Original source file may no longer exist at this location.
-->

# Architecture Correction: Task Router → Memory Integration

> **TAGS**: memory/architecture (1.00), technical_architecture/integration (0.80), operations/implementation (0.20)

> **TYPE**: ambiguous

# Architecture Correction: Task Router → Memory Integration

**Status**: Understanding corrected
**Date**: 2025-01-16

---

## What I Was Suggesting (Wrong) ❌

Direct API uploads to Substrate/Memory:
```
User → HTTP POST to /api/v1/upload → Memory Service
```

Problem: This bypasses the architectural layer that should handle memory operations.

---

## What Should Actually Happen (Correct) ✅

The **Polaris MCP → RequestRouter → memory_handler → Substrate/Memory** flow:

```
┌──────────────────────────────────┐
│  Polaris MCP                      │
│  (router_api.py)                 │
└────────────┬─────────────────────┘
             │
             │ MCP receives request
             │ (e.g., store document)
             ▼
┌──────────────────────────────────┐
│  RequestRouter                    │
│  (request_router.py)             │
│                                  │
│  - route()                       │
│  - register_handler()            │
│  - memory_handler() ← NEEDS WORK │
└────────────┬─────────────────────┘
             │
             │ Routes to memory_handler
             │
             ▼
┌──────────────────────────────────┐
│  memory_handler (STUB)            │
│                                  │
│  Currently just returns:         │
│  {"status": "completed"}         │
│                                  │
│  Should:                         │
│  1. Parse memory operation       │
│  2. Call Substrate/Memory API    │
│  3. Return actual result         │
└────────────┬─────────────────────┘
             │
             │ HTTP call
             ▼
┌──────────────────────────────────┐
│  Substrate/Memory Service        │
│  (api_server.py)                 │
│  Port 7711                       │
│                                  │
│  - /api/v1/upload                │
│  - /api/v1/store                 │
│  - /api/v1/search                │
│  - /api/v1/load                  │
│  - /api/v1/delete                │
└────────────┬─────────────────────┘
             │
             ▼
         [Persistent Volume]
     (memory.json + index/)
```

---

## Current Code State

### RequestRouter (request_router.py:221)

```python
async def memory_handler(self, request: RoutedRequest) -> Dict[str, Any]:
    """Handler for memory operations (stays on laptop)"""
    logger.info(f"Processing memory operation: {request.command.get('operation')}")
    
    # Simulate processing
    await asyncio.sleep(0.1)
    
    return {
        "status": "completed",
        "operation": request.command.get('operation'),
        "result": request.command.get('data', {})
    }
```

**Problem**: Just a simulation stub. Doesn't actually call Substrate/Memory.

### Router API Registration (router_api.py:40)

```python
router.register_handler("memory_op", router.memory_handler)
```

This registers the stub handler correctly, but it needs implementation.

---

## What Needs to Happen

### 1. Fix memory_handler to Call Substrate/Memory API

The handler should:

```python
async def memory_handler(self, request: RoutedRequest) -> Dict[str, Any]:
    """Handler for memory operations - calls Substrate/Memory service"""
    
    operation = request.command.get('operation')  # "store", "search", "load", "delete"
    
    if operation == 'store':
        # POST to /api/v1/store
        key = request.command.get('key')
        value = request.command.get('value')
        
    elif operation == 'search':
        # POST to /api/v1/search
        query = request.command.get('query')
        
    elif operation == 'load':
        # POST to /api/v1/load
        key = request.command.get('key')
        
    elif operation == 'upload_document':
        # POST to /api/v1/upload (file upload)
        file_path = request.command.get('file_path')
        namespace = request.command.get('namespace', 'default')
```

### 2. How Document Loading Should Work

When consolidation is complete:

```
1. Consolidated markdown files exist on disk
   /path/to/Phase2_Architecture.md

2. Polaris MCP receives command:
   POST /mcp.haiberdyn.local/tools/upload_documentation
   {
     "file_path": "/local/Phase2_Architecture.md",
     "namespace": "haiberdyn_consolidated",
     "context": "Phase 2 consolidated documentation"
   }

3. Polaris calls RequestRouter.route():
   source="mcp"
   target="local"
   command={
     "type": "memory_op",
     "operation": "upload_document",
     "file_path": "/local/Phase2_Architecture.md",
     "namespace": "haiberdyn_consolidated"
   }

4. RequestRouter calls memory_handler():
   - Reads the file
   - Makes HTTP POST to Substrate/Memory /api/v1/upload
   - Passes through: file content, namespace, context
   - Gets back: file_id, chunks created, memories_created

5. Result returned to Polaris MCP client:
   {
     "status": "success",
     "file_id": "abc123def456",
     "memories_created": 5,
     "message": "Document uploaded and indexed"
   }

6. Document now searchable:
   POST /mcp.haiberdyn.local/tools/search_memory
   {
     "query": "architecture decisions",
     "namespace": "haiberdyn_consolidated"
   }
   → RequestRouter.memory_handler() → Substrate/Memory /api/v1/search
   → Returns matching chunks with scores
```

---

## Key Points

✅ **RequestRouter is the right place** to mediate between Polaris MCP and Substrate/Memory

✅ **memory_handler needs to be implemented** (currently just a stub)

✅ **Substrate/Memory API is already working** (tested: /api/v1/health returns OK)

✅ **Data flows through API, not embedding** - No documents go into containers

✅ **Polaris is stateless** - Just makes HTTP calls to memory service at runtime

---

## Next Steps

1. **Implement memory_handler** in RequestRouter to actually call Substrate/Memory
2. **Fix Polaris Docker build** (stateless - no data embedded)
3. **Test the flow** end-to-end:
   - Polaris MCP receives document upload command
   - Routes to memory_handler
   - memory_handler uploads to Substrate/Memory API
   - Document indexed and searchable

---

## Current File Locations

- **RequestRouter**: [HaiberDyn/Polaris/request_router.py](HaiberDyn/Polaris/request_router.py#L221)
- **Router API**: [HaiberDyn/Polaris/router_api.py](HaiberDyn/Polaris/router_api.py#L40)
- **Substrate/Memory**: [HaiberDyn/Substrate/Memory/api_server.py](HaiberDyn/Substrate/Memory/api_server.py#L1646) (file upload endpoint)

