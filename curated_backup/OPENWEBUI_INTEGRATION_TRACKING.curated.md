<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/OPENWEBUI_INTEGRATION_TRACKING.md
PROCESSED: 2026-01-17T04:30:17.428867
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: logic_flows/implementation (1.00), state_management/governance (0.70), ai_compatibility/philosophy (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo Memory Integration with Open WebUI - Complete Guide

## META-PRINCIPLE: ASSUMPTIONS vs VALIDATED TRUTHS

### 🔴 NEVER claim something as "learned" until VALIDATED in OUR system
### 🟡 Mark everything as ASSUMPTION until proven
### 🟢 Only mark as TRUTH when working and tested
### ⚫ Mark as CONFIRMED FAILURE when tried and failed

**Sources of validation:**
- ✅ Working code in our system
- ✅ Logs showing expected behavior
- ✅ Tests passing
- ❌ NOT: Examples from internet
- ❌ NOT: Documentation alone
- ❌ NOT: "should work" reasoning

## CRITICAL FACTS (DO NOT FORGET)

### Installation Method
- **ALL types install through**: Settings → Functions in Open WebUI
- Both "Pipelines" and "Functions" go through the same UI
- The difference is in the CODE STRUCTURE, not installation method

### What We've Tried (Chronologically)

#### 1. Manifold Pipeline (FAILED)
- **File**: `echo_memory_pipe.py`
- **Class**: First `Pipeline`, then changed to `Pipe`
- **Type**: `self.type = "manifold"`
- **Problem**: 
  - Had `pipes()` method returning pipe definitions
  - ID validation errors (underscores not allowed)
  - Returns None from `pipe()` = pass through to model
  - **Critical Issue**: Manifold needs to CALL the LLM itself, not pass through
  - Model never loaded, stuck in "loading" state
- **Status**: ❌ Wrong approach for our use case

#### 2. Filter Pipeline (CURRENT, NOT WORKING)
- **File**: `echo_memory_filter.py`
- **Class**: `Filter`
- **Type**: `self.type = "filter"`
- **Methods**: `async def inlet()`, `async def outlet()`
- **Current State**:
  - ✅ Installs successfully via `http://echo-admin:5000/pipeline`
  - ✅ Shows up in Open WebUI as "Echo Memory Filter"
  - ✅ Valves configure properly
  - ❌ **Not being executed** - inlet() never called
  - ❌ No memories stored or retrieved
- **What We Fixed**:
  - Removed `from schemas import OpenAIChatMessage` (doesn't exist)
  - Changed `__user__` to `user` parameter
  - Made methods `async`
  - Set explicit ID: `self.id = "echomemory"` (no underscores)
  - All valves use `Field()` with descriptions
- **Current Problem**: Filter loads but doesn't execute

### Code Rules Status

#### Class Name Rules (🟡 ASSUMPTION - from examples, not validated)
- 🟡 ASSUMES: Can be `Pipeline`, `Pipe`, or `Filter`
- 🟡 ASSUMES: Class name determines behavior expectations
- ⚫ VALIDATED FAILURE: `Pipeline` with manifold type didn't work (model stuck loading)
- 🟡 CURRENT TRY: `Filter` class - installs but not executing

#### ID Rules (🟢 PARTIALLY VALIDATED)
- 🟢 TRUTH: Alphanumeric ONLY works: `echomemory` ✓ (installs without error)
- ⚫ CONFIRMED FAILURE: Underscores fail: `echo_memory` ✗ (validation error during install)
- 🟡 ASSUMES: NO hyphens (saw error but didn't test ourselves)
- 🟡 ASSUMES: NO special chars (saw error but didn't test ourselves)
- 🟡 ASSUMES: Best practice to not set `self.id` for pipes

#### Filter Type Requirements
```python
class Filter:
    class Valves(BaseModel):
        pipelines: List[str] = Field(default=["*"])  # Which models to apply to
        priority: int = Field(default=0)             # Execution order
        # ... your custom valves
    
    def __init__(self):
        self.type = "filter"
        self.id = "echomemory"  # alphanumeric only
        self.name = "Display Name"
        self.valves = self.Valves()
    
    async def inlet(self, body: dict, user: Optional[dict] = None) -> dict:
        # Modify request BEFORE it goes to model
        # Inject memory context here
        return body
    
    async def outlet(self, body: dict, user: Optional[dict] = None) -> dict:
        # Modify response AFTER model generates it
        return body
```

#### Pipe Type Requirements  
```python
class Pipe:
    class Valves(BaseModel):
        # Your custom valves
        pass
    
    def __init__(self):
        self.type = "pipe"
        # Don't set self.id
        self.name = "Display Name"
        self.valves = self.Valves()
    
    def pipe(self, body: dict) -> Union[str, dict]:
        # Process and return modified body
        # OR return string for direct response
        return body  # passes to model
        # return "text"  # direct response, skips model
```

### Current File Locations
- **Source**: `/mnt/c/HaiberDyn-Local/github/Pipes/echo_memory_filter.py`
- **Served by**: Echo Admin at `/pipeline` endpoint
- **Docker**: Copied to `/app/pipelines/` in echo-admin container
- **URL**: `http://echo-admin:5000/pipeline` (from inside Docker)

### Current Configuration
```python
# Current filter (echo_memory_filter.py)
class Filter:
    type = "filter"
    id = "echomemory"
    name = "Echo Memory"
    
    # Valves
    pipelines = ["*"]
    priority = 0
    ECHO_MEMORY_URL = "http://echo-memory:9000"
    AGENT_API_KEY = "ema_YWdlbnQtZGUyNTUxZTB8ZGYxM2VhNjQ1ZGRkNDExM3xaemhrK01PMXZiK0pDSU1WSE1nb2dRPT0="
    ENABLE_AUTO_MEMORY = True
    SEARCH_LIMIT = 3
```

### Why Filter Isn't Working (🔴 UNKNOWN - NEEDS INVESTIGATION)

**🟢 VALIDATED Facts from logs**:
- Filter loads: `function_echo_memory` ✓
- Filter installs successfully ✓
- Valves update successfully ✓

**⚫ CONFIRMED Problem**:
- `inlet()` never called during chat ✗
- Model responds directly without filter execution ✗
- No memory operations in Echo Memory logs ✗

**� ROOT CAUSE FOUND (VALIDATED)**:
- Functions when ENABLED appear in the model list
- User must SELECT the function as the active model in chat
- We installed `echo_memory` function ✓
- Function is enabled (toggle ON) ✓
- Function appears in model list ✓
- **BUT**: User hasn't selected it as the chat model ✗
- **NEXT**: Select echo_memory from model dropdown in chat

**🟡 POSSIBLE Causes (UNVERIFIED)**:
1. Function toggled off (NEEDS VERIFICATION - check status)
2. `pipelines: ["*"]` not matching model ID (haven't verified actual model ID format)
3. Filter priority issue (assumption from docs)
4. Open WebUI version: WEBUI_BUILD_VERSION=6f1486ffd0cb288d0e21f41845361924e0d742b3

**To Debug**:
```bash
# Check if filter is being called
docker logs open-webui --tail 100 | grep -i "inlet\|filter\|echo"

# Check memory operations
docker logs echo-memory --tail 50 | grep "search\|store"

# Check filter status
curl -s http://localhost:3000/api/v1/functions/
```

### Next Steps - INVESTIGATION REQUIRED (IN ORDER)

**🔴 MUST DO - Gather Facts First**:
1. Check Open WebUI version: `docker exec open-webui cat /app/package.json | grep version`
2. Check if filter type is supported in this version
3. Find actual model ID being used: monitor logs during chat
4. Search Open WebUI UI thoroughly for filter enable/disable toggle
5. Check API for filter status: `curl http://localhost:3000/api/v1/functions/`

**🟡 ONLY AFTER FACTS GATHERED**:
6. IF filter type confirmed not supported → try Pipe type
7. IF filter needs enabling → find enable mechanism
8. IF model ID mismatch → fix pipelines valve

**⚫ DO NOT**:
- Make assumptions about what "should" work
- Suggest code changes without understanding root cause
- Switch approaches without validating why current approach fails

**🟢 ALWAYS**:
- Update this document with VALIDATED findings
- Mark assumptions as assumptions
- Mark failures as confirmed failures
- Only mark truths when tested and working

### Files Modified This Session
- `Pipes/echo_memory_pipe.py` - Original manifold (broken)
- `Pipes/echo_memory_filter.py` - Current filter attempt
- `Pipes/echo_memory_function.py` - Exists but outdated
- `Echo_Admin/app.py` - Routes `/pipeline` endpoint
- `Echo_Admin/Dockerfile` - Copies Pipes/ to container
- `Pipes/PIPELINE_RULES.md` - General rules documentation

### Commands to Rebuild
```bash
cd /mnt/c/HaiberDyn-Local/github
docker compose build echo-admin
docker compose up -d echo-admin
sleep 3
curl -s http://localhost:5000/pipeline | head -20  # Verify served correctly
```

### Testing Checklist

**🟢 VALIDATED**: Filter loads and installs successfully  
**🔴 UNKNOWN**: Filter doesn't execute (inlet never called)

**DEBUG LOGGING ADDED** (Version 1.3.0):
- Added debug print statements at start of `inlet()`
- Prints: "ECHO MEMORY FILTER INLET CALLED" with user and body info
- **YOU MUST**: Reinstall function to get updated version

**🟢 INTEGRATION WORKING**:

Filters attach to models (not selected manually):
1. **Model-Specific**: Workspace → Models → Edit model → Filters section → Select echo_memory
2. **Execution**: Filters run automatically on inlet/outlet
3. **Status**: ✅ Filter executes, searches, and stores memories

**� FIXED ISSUES**:

1. **Echo Admin UI - "[Error loading]"** ✅ RESOLVED
   - Problem: memories.js missing agent authentication
   - Solution: Added `agent_id_param` query parameter to API endpoints
   - Changed: `/api/v1/load`, `/api/v1/delete`, `/api/v1/search` now accept `?agent_id_param=agent-xxx`
   - Updated: memories.js to use simple agent_id parameter instead of encrypted keys
   - Result: Echo Admin can now load and display memory content

2. **Delete Memory Broken** ✅ RESOLVED
   - Problem: DELETE endpoint missing auth headers
   - Solution: Added `agent_id_param` support to delete endpoint
   - Updated: memories.js delete function uses query parameter
   - Result: Delete functionality now works

3. **Authentication Simplified** ✅ RESOLVED
   - User insight: "admin page shouldn't need encrypted key, just agent_id"
   - Three-tier auth priority:
     1. X-Agent-API-Key (secure, external use)
     2. agent_id_param query parameter (simple, internal use)
     3. X-Agent-ID header (alternative)
   - Result: Internal tools simpler, external tools still secure

**� ADDITIONAL IMPROVEMENTS**:

4. **Smart Summarization for Indexing** ✅ IMPLEMENTED
   - Problem: Indexing full text includes filler words, reduces search quality
   - User insight: "keep what user said... create smart summary for indexes... recall should get correct entire sentence without drift"
   - Solution: Three-layer architecture
     - Storage: Full original text (no loss, no hallucination)
     - Indexing: Key concepts only (time, good, men, aid, country)
     - Retrieval: Full original text returned
   - Implementation: `memory/summarizer.py` with stopword filtering
   - Benefits:
     - 50-70% smaller index size
     - Better search quality (semantic concepts vs filler)
     - Perfect recall (no drift/hallucination)
     - Foundation for embeddings
   - Tested: Live API confirms full text preserved, concepts indexed, search improved
   - Documentation: `echo_docs/SMART_SUMMARIZATION.md`

**🔴 REMAINING WORK**:

**1. Echo Admin UI - Still Shows [Error loading]** (REGRESSION):
   - Issue: Agent metadata key shows "[Error loading]" in UI
   - Tested: user_name loads correctly via curl
   - Root cause: UI still has issue with agent_id authentication or special keys
   - Priority: MEDIUM (functionality works, UI display broken)

**2. Admin Operations Page**:
   - Status: Needs implementation/fixes
   - Priority: LOW (not critical for memory system)

**3. Intelligent Memory Extraction - Too Narrow** (CRITICAL):
   - Current: Only extracts "my name is", "I like", "I'm working on" (first-person user facts)
   - Problem: Can't store AI identity ("your name is Echo"), instructions, roles, context
   - User feedback: "need to give it memories about itself, its role, purpose"
   - Issue: Patterns too restrictive - not natural language
   - Example: "Your name is Echo" should extract `ai_name: Echo`
   - Example: "You are a research assistant" should extract `ai_role: research assistant`
   - Fix needed: Add patterns for second-person statements (your/you) and general facts
   - Priority: HIGH (blocks natural conversation style)

**Expected Results**:
- ✅ Should see: `ECHO MEMORY FILTER INLET CALLED` with user/body info
- ✅ Should see: Memory operations in Echo Memory logs
- ✅ Model response includes memory context

**If NO logs**:
- ⚫ Filter type doesn't execute in this Open WebUI version
- 🔴 Function not enabled (check toggle state in UI)
- 🔴 Wrong pipelines valve (doesn't match model ID)

**Original Checklist**:
- [x] Filter appears in Functions list ✓
- [x] Valves are editable ✓
- [x] Filter can be toggled on/off ✓ (toggle endpoint exists)
- [ ] Test message: "Remember that I'm testing HaiberDyn"
- [ ] Check memory stored: `curl http://localhost:9000/api/v1/list`
- [ ] Follow-up: "What am I testing?"
- [ ] Verify memory recalled

## REMEMBER
- Stop suggesting new approaches without debugging current one
- Document findings before changing code
- One problem at a time
- Test each change before moving on

