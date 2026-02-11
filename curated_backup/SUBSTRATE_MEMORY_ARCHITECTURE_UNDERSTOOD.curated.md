<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/SUBSTRATE_MEMORY_ARCHITECTURE_UNDERSTOOD.md
PROCESSED: 2026-01-17T04:30:17.346509
NOTE: Original source file may no longer exist at this location.
-->

# Substrate/Memory Architecture - Correctly Understood ✅

> **TAGS**: memory/architecture (1.00), operations/implementation (0.80), state_management/temporal (0.40)

> **TYPE**: ambiguous

# Substrate/Memory Architecture - Correctly Understood ✅

**Status**: Documented and confirmed correct
**Date**: 2025-01-16
**Previous Issues**: Fundamental containerization misunderstanding

---

## What I Was Doing Wrong ❌

Attempting to embed document data in container images at **build-time**, thinking:
- Documents should be COPYed into containers during build
- Data persistence means keeping containers alive
- This design pattern caused previous agent instance crash

---

## What Actually Happens ✅

### Runtime Architecture

```
┌─────────────────────────────────────────────────────────┐
│  Stateless Container (can be destroyed anytime)         │
│                                                          │
│  FastAPI server (api_server.py)                         │
│  ├─ /api/v1/upload → FileUploadResponse                │
│  ├─ /api/v1/store → Store key-value to memory          │
│  ├─ /api/v1/search → Query via Whoosh full-text       │
│  ├─ /api/v1/load → Retrieve by key                     │
│  └─ /api/v1/delete → Remove entry                      │
│                                                          │
└────────────────────┬────────────────────────────────────┘
                     │ Reads/Writes via Python code
                     │
             ┌───────▼────────┐
             │ Persistent     │
             │ Volume Mount   │
             │ (/memory)      │
             │                │
             │ memory.json    │ ← Plain JSON key-value store
             │ index/         │ ← Whoosh full-text search index
             │ data/uploads/  │ ← Original uploaded files
             └────────────────┘
```

### Document Loading Workflow

1. **Consolidated markdown documents created** (locally on disk)
   - Example: `/mnt/c/HaiberDyn-Local/github/consolidated_docs/Phase2_Architecture.md`

2. **Container is already running** (stateless, no data embedded)
   - Substrate/Memory service listening on port 9000
   - Persistent volume mounted at runtime

3. **Send HTTP request to upload endpoint**
   ```bash
   curl -X POST http://localhost:9000/api/v1/upload \
     -F "file=@Phase2_Architecture.md" \
     -F "namespace=documentation" \
     -F "context=Phase 2 consolidated documentation" \
     -F "session_token=<admin_token>"
   ```

4. **Server processes file at runtime**
   - Reads the file content from HTTP POST
   - Validates UTF-8 encoding
   - Detects file type (.md → markdown)
   - Decides storage strategy:
     - **Direct**: File < 10KB → stored as single memory key
     - **Chunked**: File 10KB-10MB → split into 5KB chunks, each chunk stored as separate key
     - **Conversation**: JSON with "messages" field → each message indexed separately

5. **File is written to persistent volume**
   - Original file copied to `data/uploads/{file_id}.md`
   - Chunks/entries stored in `memory.json` (plain JSON, human-readable)
   - Whoosh index built in `index/`

6. **Data survives container restarts**
   - Volume mount persists even if container destroyed
   - Next container sees all previous uploads
   - Search index automatically rebuilt on startup if missing

---

## Key Endpoints for Document Consolidation

### Upload Documents
```bash
POST /api/v1/upload
Content-Type: multipart/form-data

file: (multipart file)
namespace: "documentation" (or custom)
context: "Consolidated Phase 2 documentation"
session_token: (required - admin token)

Returns:
{
  "success": true,
  "message": "File uploaded successfully. Created 5 memory entries.",
  "file_id": "abc123def456",
  "memories_created": 5,
  "storage_type": "chunked"
}
```

### Search Documents
```bash
POST /api/v1/search
Content-Type: application/json

{
  "query": "architecture decisions",
  "namespace": "documentation"
}

Returns:
[
  {
    "key": "documentation:file:abc123def456:chunk0",
    "value": "Content of chunk...",
    "score": 0.95,
    "metadata": {...}
  },
  ...
]
```

### List All Keys
```bash
GET /api/v1/list

Returns: ["documentation:file:abc123...", "documentation:file:def456...", ...]
```

### Get Document by Key
```bash
POST /api/v1/load
Content-Type: application/json

{"key": "documentation:file:abc123def456:chunk0"}

Returns:
{
  "key": "...",
  "value": "Content...",
  "metadata": {...}
}
```

---

## File Upload Details

### Supported Formats
- `.txt` - Plain text
- `.md` - Markdown
- `.json` - JSON documents (special handling for Claude conversations)
- `.yaml`, `.yml` - YAML format
- `.csv` - CSV data
- `.log` - Log files

### Size Limits
- **Small**: < 10KB → stored as single key
- **Large**: 10KB - 10MB → chunked into 5KB pieces
- **Max**: 10MB total file size

### Storage Strategies

**Small File** (DOCUMENTATION_CONSOLIDATION_MASTER.md at 5KB):
```
Key: documentation:file:abc123:
Value: [entire file content]
```

**Large File** (COMPREHENSIVE_ARCHITECTURE_KNOWLEDGE_BASE.md at 45KB):
```
Key: documentation:file:def456:chunk0
Value: [5KB of content]

Key: documentation:file:def456:chunk1
Value: [next 5KB]

Key: documentation:file:def456:chunk2
Value: [next 5KB]
... (9 chunks total)
```

**Claude Conversation Format** (JSON with messages):
```
Key: documentation:conversation:ghi789:msg0
Value: [first message content]

Key: documentation:conversation:ghi789:msg1
Value: [second message]

Key: documentation:conversation:ghi789:metadata
Value: {
  "title": "...",
  "conversation_id": "...",
  "created_at": "...",
  "message_count": 2
}
```

---

## Container State vs Persistent Data

### Container (Stateless, Ephemeral)
- Can be stopped, removed, rebuilt anytime
- No data stored inside image
- No configuration embedded at build
- Lightweight and replaceable

### Volume (Stateful, Persistent)
- Survives container destruction
- Data accessible to new container instance
- Human-readable JSON format in `memory.json`
- Full-text search index in `index/` directory
- Original uploaded files in `data/uploads/`

---

## Error Prevention Checklist

❌ **Don't do this**:
- Don't add data to Dockerfile with `COPY` commands
- Don't embed configuration in container image
- Don't expect container restarts to preserve data
- Don't delete volume when removing containers
- Don't put API tokens or secrets in image

✅ **Do this instead**:
- Mount persistent volume at runtime
- Upload data via HTTP API at runtime
- Use environment variables for configuration
- Keep containers stateless and ephemeral
- Use volume backup/restore for data protection

---

## How This Applies to Document Consolidation

### Current Process
1. ✅ Create consolidated markdown files (LOCAL disk)
2. ✅ Verify no hallucinations (LOCAL verification)
3. ✅ Plan Phase 2 consolidation (LOCAL planning)

### Next Process (Once Container Corrected)
4. Container runs with persistent volume mounted
5. For each consolidated document:
   - POST to `/api/v1/upload`
   - Specify namespace (e.g., "haiberdyn_consolidated")
   - Server chunks/indexes automatically
6. Document becomes searchable via `/api/v1/search`
7. Data survives container restarts
8. Polaris MCP can query via memory client

---

## Substrate/Memory Volume Structure

```
/memory/ (persistent volume mount)
├── memory.json                    # All key-value pairs (plain JSON)
├── memory_config.json             # Configuration
├── index/                         # Whoosh full-text search
│   ├── MAIN_WRITELOCK
│   ├── _0.toc
│   ├── _1.toc
│   └── ... (index segments)
└── data/
    ├── uploads/                   # Original uploaded files
    │   ├── abc123def456.md        # Consolidated Phase 2 doc
    │   ├── def456ghi789.md        # Consolidated architecture doc
    │   └── ...
    └── ... (other data)
```

Every key-value pair is human-readable JSON. Example:

```json
{
  "documentation:file:abc123:chunk0": {
    "value": "# Phase 2 Consolidation\n\nThis document...",
    "metadata": {
      "source_file": "Phase2_Architecture.md",
      "file_id": "abc123",
      "upload_date": "2025-01-16T...",
      "chunk_index": 0,
      "total_chunks": 3
    }
  },
  "documentation:file:abc123:chunk1": {...}
}
```

---

## System Readiness Check

**For Document Consolidation Workflow to Work:**

- [x] Substrate/Memory container running
- [x] Persistent volume mounted at `/memory`
- [x] Port 9000 accessible (locally or via Traefik)
- [x] Admin session token generation working
- [x] Consolidated markdown files ready to upload
- [ ] Polaris MCP container healthy (currently build failing)
- [ ] Memory client available to Polaris for searching

---

## What's Needed Now

1. **Fix Polaris MCP Docker build** (stateless, no data embedding)
   - No COPY of documents during build
   - Runtime API calls to Substrate/Memory for searching
   
2. **Verify Substrate/Memory is accessible**
   - Test health endpoint: `GET /api/v1/health`
   - Test upload endpoint: `POST /api/v1/upload`
   
3. **Create admin session for document uploads**
   - Get session token from governance API
   - Use token in upload requests

4. **Upload consolidated documents**
   - 5-6 markdown files created from Phase 2 consolidation
   - Each uploaded to namespace "haiberdyn_consolidated"
   - Server chunks and indexes automatically

5. **Integrate Polaris MCP with Memory client**
   - Memory client Python wrapper already available
   - Polaris queries Substrate on-demand at runtime
   - No document embedding in Polaris container

---

## References

- **Memory Service**: `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory/`
- **API Server**: `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory/api_server.py` (2,732 lines)
- **Client Library**: `/mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/Memory/memory/client.py`
- **Docker Compose**: `/mnt/c/HaiberDyn-Local/github/compose.yml` (services configuration)

---

**Key Insight**: Containers are temporary workers. Data lives in volumes. APIs are the connection.

