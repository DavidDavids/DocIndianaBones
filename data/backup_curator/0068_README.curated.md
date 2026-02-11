<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Polaris/README.md
PROCESSED: 2026-01-17T16:55:23.222588
NOTE: Original source file may no longer exist at this location.
-->

# Polaris: MCP Bridge & Jetson Integration

> **TAGS**: polaris/architecture (1.00), memory/implementation (0.60), operations/deployment (0.40)

> **TYPE**: ambiguous

# Polaris: MCP Bridge & Jetson Integration

**Status:** ✅ Core MCP working / 🟡 Jetson bridge planned  
**Location:** `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Polaris/`  
**Purpose:** Bridge between Copilot (via MCP) and Substrate agents; Jetson AGX Orin edge deployment

---

## What Does This Do?

**Polaris** acts as a gateway service that:

1. **Speaks MCP** - Implements Model Context Protocol for Copilot integration
2. **Routes tasks** - Accepts work items from Copilot and feeds them to Substrate
3. **Manages memory** - Provides persistent memory for agent context across sessions
4. **Bridges to edge** - Prepared to communicate with Jetson AGX Orin for compute-intensive work
5. **Enables autonomy** - Lets agents access tools and knowledge without needing Copilot interaction

Think of Polaris as the **bridge between the user (Copilot) and the agents (Substrate)**.

---

## Architecture

```
┌──────────────────────────────────────────────────┐
│ Copilot / External Systems                        │
└──────────────────────────────────────────────────┘
                      ▼
        ┌─────────────────────────────┐
        │  Polaris MCP Server         │
        │  (polaris_service.py)       │
        ├─────────────────────────────┤
        │ • MCP Handler               │
        │ • Task Router               │
        │ • Memory Management         │
        └──────┬──────────────────────┘
               │
    ┌──────────┼──────────┐
    │          │          │
    ▼          ▼          ▼
Substrate   Memory    Jetson
(main)      (context) (edge)
```

---

## Core Components

### 1. PolarisService (`polaris_service.py`)

Main service class that coordinates MCP + task routing + memory:

```python
class PolarisService:
    def __init__(
        self,
        memory_dir: str = "./polaris_memory",
        jetson_host: str = None,
        jetson_port: int = 9000
    ):
        """
        Initialize Polaris service
        
        Args:
            memory_dir: Directory for persistent memory storage
            jetson_host: Jetson AGX Orin IP address (optional)
            jetson_port: Port for Jetson communication
        """
        self.task_manager = TaskManager(...)     # Create/manage tasks
        self.memory_server = PolarisMemoryServer(...) # Store context
        self.mcp_handler = PolarisMCPHandler(...) # Handle MCP requests
```

**Key Methods:**
```python
async def handle_mcp_request(request: Dict) -> Dict:
    """Handle incoming MCP tool request from Copilot"""
    # Route to appropriate handler
    # Track in memory
    # Return result

async def bridge_to_jetson(command: Dict) -> Dict:
    """Send compute job to Jetson AGX Orin"""
    # Currently: placeholder
    # Future: actual communication
```

---

### 2. MCP Handler (`mcp_hybrid_server.py`, `mcp_stdio_server.py`)

Implements Model Context Protocol for Copilot integration:

```python
class PolarisMCPHandler:
    """Handle MCP requests from Copilot"""
    
    async def handle_request(self, request: Dict) -> Dict:
        """
        Process MCP tool request
        
        Request Format:
        {
            "jsonrpc": "2.0",
            "method": "tools/call",
            "params": {
                "name": "create_task",
                "arguments": {
                    "description": "Analyze code",
                    "priority": 2
                }
            }
        }
        """
```

**Supported Tool Methods:**
- `create_task` - Create new task in Substrate
- `query_memory` - Search persistent memory
- `list_tasks` - Get task status
- `execute_tool` - Run specific tool via agent
- `get_results` - Retrieve completed task results

---

### 3. Task Router (`request_router.py`)

Routes incoming requests to correct destination:

```python
class RequestRouter:
    """Route requests based on type and destination"""
    
    def route(self, request: Dict) -> str:
        """
        Determine destination: "substrate", "memory", "jetson"
        
        Routing logic:
        - Tool execution → Substrate
        - Memory operations → Memory service
        - GPU tasks → Jetson (when available)
        - Query tasks → Local memory cache
        """
```

---

### 4. Jetson Bridge (Placeholder)

Infrastructure for edge computing on Jetson AGX Orin:

```python
async def bridge_to_jetson(self, command: Dict) -> Dict:
    """Bridge requests to Jetson AGX Orin"""
    if not self.jetson_host:
        return {"error": "Jetson bridge not configured"}
    
    try:
        # Placeholder - will implement when Jetson setup ready
        logger.info(f"Bridging to Jetson {self.jetson_host}: {command.get('task')}")
        return {
            "status": "pending",
            "jetson_target": f"{self.jetson_host}:{self.jetson_port}",
            "command_id": command.get('id')
        }
    except Exception as e:
        logger.error(f"Error bridging to Jetson: {e}")
        return {"error": str(e)}
```

**Current Status:** Design ready, implementation pending Jetson availability

---

## How It Works: Request Flow

### User → Task Execution Flow

```
1. User (Copilot): "Analyze this code"
                ▼
2. Copilot calls MCP tool: create_task
                ▼
3. Polaris receives MCP request
   - PolarisMCPHandler.handle_request()
                ▼
4. Router determines: "create_task" → Substrate
                ▼
5. TaskManager creates Task object
                ▼
6. Task stored in memory_dir
                ▼
7. Agent picks up task from queue
                ▼
8. Agent executes via ToolShed
                ▼
9. Results stored in persistent memory
                ▼
10. User queries task status
                ▼
11. Polaris retrieves from memory
                ▼
12. Results returned to Copilot
```

---

## Usage Examples

### Start Polaris Service

```python
from HaiberDyn.Polaris.polaris_service import PolarisService

# Initialize with memory directory
service = PolarisService(
    memory_dir="./polaris_memory",
    jetson_host="192.168.1.100",  # Optional
    jetson_port=9000
)

# In your main loop
import asyncio

async def run_service():
    while True:
        # Service handles incoming MCP requests
        # Routes to Substrate or Jetson
        await asyncio.sleep(0.1)

asyncio.run(run_service())
```

### Handle MCP Request from Copilot

```python
import asyncio

async def process_copilot_request():
    service = PolarisService()
    
    # Simulate Copilot sending MCP request
    request = {
        "jsonrpc": "2.0",
        "method": "tools/call",
        "params": {
            "name": "create_task",
            "arguments": {
                "description": "Review code quality",
                "priority": 2,
                "files": ["src/main.py", "src/utils.py"]
            }
        }
    }
    
    result = await service.handle_mcp_request(request)
    print(f"Task created: {result['task_id']}")
    print(f"Status: {result['status']}")

asyncio.run(process_copilot_request())
```

### Query Memory (Agent Context)

```python
# Polaris memory stores agent context between sessions
# Agents can retrieve previous context

from HaiberDyn.Polaris.polaris_service import PolarisService

service = PolarisService()

# Retrieve agent's previous session context
context = service.memory_server.get_agent_context(agent_id="researcher-1")
print(f"Agent last worked on: {context['last_task']}")
print(f"Tools available: {context['available_tools']}")
```

---

## Configuration

### Environment Variables

```bash
# Memory storage
POLARIS_MEMORY_DIR=./polaris_memory

# Jetson configuration (optional)
JETSON_HOST=192.168.1.100
JETSON_PORT=9000

# MCP server configuration
MCP_PORT=8001
MCP_PROTOCOL=stdio              # or "http" for hybrid

# Substrate connection
SUBSTRATE_HOST=localhost
SUBSTRATE_PORT=8000

# Logging
LOG_LEVEL=INFO
LOG_FILE=./polaris.log
```

### Docker Compose Example

```yaml
version: '3'

services:
  polaris:
    build: ./Polaris
    ports:
      - "8001:8001"
    environment:
      POLARIS_MEMORY_DIR: /data/polaris_memory
      JETSON_HOST: ${JETSON_HOST:-}
      JETSON_PORT: 9000
      SUBSTRATE_HOST: substrate
      SUBSTRATE_PORT: 8000
    volumes:
      - polaris_memory:/data/polaris_memory
    depends_on:
      - substrate
      - memory

  substrate:
    build: ./Substrate
    ports:
      - "8000:8000"
    # ... substrate config

  memory:
    build: ./Substrate/Memory
    ports:
      - "8002:8000"
    # ... memory config
```

---

## Current Implementation Status

| Feature | Status | Notes |
|---------|--------|-------|
| MCP server | ✅ | Both stdio and hybrid modes |
| Task creation | ✅ | Routes to Substrate |
| Memory persistence | ✅ | YAML-based storage working |
| Request routing | ✅ | Basic routing functional |
| Jetson bridge | 📋 | Design complete, awaiting Jetson access |
| Authentication | 🟡 | Basic, needs improvement |
| Error handling | 🟡 | Basic, needs detailed logging |
| Monitoring | ❌ | Not yet implemented |

---

## Jetson Integration (Planned)

### What Jetson Does

- GPU-accelerated inference
- Local LLM execution (instead of API calls)
- Computer vision tasks
- Real-time processing
- Offline operation (no internet needed)

### Expected Architecture

```
Polaris (Laptop)
    │
    └─→ Jetson AGX Orin (Edge)
        ├─ Local LLM runtime
        ├─ GPU acceleration
        ├─ Vision models
        └─ Offline capability
```

### Tasks Suitable for Jetson

- Image analysis and processing
- Document OCR and extraction
- Local LLM inference (Llama, Mistral)
- Real-time video processing
- Audio analysis

### Timeline

- **Current:** Design and placeholder code
- **Sprint 4:** Jetson hardware setup and networking
- **Sprint 5:** Communication protocol implementation
- **Sprint 6:** First integrated tasks

---

## File Structure

```
Polaris/
├── README.md                       ← YOU ARE HERE
├── polaris_service.py              - Main service (TaskManager, Memory, MCP)
├── mcp_hybrid_server.py            - MCP server (hybrid mode)
├── mcp_stdio_server.py             - MCP server (stdio mode)
├── mcp_stdio_server_fastmcp.py     - Alternative MCP implementation
├── request_router.py               - Route requests to destination
├── router_api.py                   - Router API endpoints
├── api_server.py                   - HTTP API server
├── polaris_demo.py                 - Demo/testing
├── requirements.txt                - Python dependencies
└── tests/
    └── [test files coming]
```

---

## Limitations 🟡

1. **No authentication** - Anyone who can reach service can submit tasks
2. **No rate limiting** - Can be abused to create too many tasks
3. **Jetson bridge incomplete** - Placeholder code, needs real implementation
4. **Single-region** - No support for multiple Jetson instances
5. **No load balancing** - Can't distribute tasks across multiple edge devices
6. **Limited error recovery** - Task failures may not be properly handled

---

## Integration with Other Components

```
Polaris
├─ Uses: Substrate/agent_task_system
│        (for task creation and management)
│
├─ Uses: Substrate/Memory
│        (for agent context storage)
│
├─ Uses: Substrate/ToolShed
│        (for tool execution via agents)
│
└─ Plans: Jetson AGX Orin
         (for edge compute tasks)
```

---

## Next Steps

**Immediate (Sprint 2):**
- [ ] Add authentication to MCP server
- [ ] Implement rate limiting
- [ ] Add comprehensive logging
- [ ] Test with real Copilot integration

**Short-term (Sprint 3):**
- [ ] Implement task status webhooks
- [ ] Add memory indexing
- [ ] Implement error recovery

**Medium-term (Sprint 4-5):**
- [ ] Jetson networking setup
- [ ] Jetson communication protocol
- [ ] First integrated tasks
- [ ] Monitoring dashboard

---

## Related Documentation

- [Parent: HaiberDyn/README.md](../../README.md)
- [Sibling: Substrate/README.md](../Substrate/README.md) - Task execution engine
- [Sibling: Substrate/Memory/README.md](../Substrate/Memory/README.md) - Memory persistence
- [Architecture: Substrate/docs/PHASE_3_ARCHITECTURE_DESIGN.md](../Substrate/docs/PHASE_3_ARCHITECTURE_DESIGN.md)

---

## Questions?

- **What is MCP?** → Model Context Protocol - standard for AI tool access
- **How do I submit a task?** → Via MCP from Copilot, or call `create_task()` directly
- **Where is my data stored?** → In `POLARIS_MEMORY_DIR` (YAML files)
- **When will Jetson work?** → Sprint 5 (approximately mid-January 2026)
- **Can I run Polaris locally?** → Yes, see "Start Polaris Service" example

---

**Last Updated:** December 22, 2025  
**Current Version:** 0.1.0

