# DocIndianaBones Ollama API Endpoint Issue - Debugging Request

## Problem Summary
The DocIndianaBones pipeline's Archeologist stage is failing with HTTP 404 errors when calling Ollama API endpoints. The pipeline calls the wrong endpoint despite code fixes targeting the correct endpoint.

## Environment Details

### Ollama Configuration
- **Version**: 0.13.5 (verified via `curl http://localhost:11434/api/version`)
- **Host in container**: `http://ollama-orchestrator:11434`
- **Host on localhost**: `http://localhost:11434`
- **Model**: `qwen2.5:7b-instruct-q4_K_M`
- **Network**: `github_substrate-network` (Docker)

### Docker Container Configuration
```bash
docker run -d --name docindianabones \
  --network github_substrate-network \
  -e WORK_PATH=/work \
  -e OLLAMA_HOST=http://ollama-orchestrator:11434 \
  -v /home/ddavids/docindianabones-output:/work \
  -p 5050:5050 \
  docindianabones:latest
```

### File Structure
```
/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones/
├── src/
│   ├── ollama_client.py      (LLM client - 467 lines)
│   ├── archeologist.py        (Classification stage)
│   ├── config.py              (Config management)
│   └── ...
├── Dockerfile
└── requirements.txt
```

## Problem Behavior

### Symptom
Pipeline logs show persistent HTTP 404 errors when Archeologist stage tries to classify blocks:
```
ERROR - Ollama error classifying block: HTTP error from Ollama: 404 Client Error: Not Found for url: http://ollama-orchestrator:11434/api/chat
```

This error repeats hundreds of times during pipeline execution.

### Expected Behavior
The code in `src/ollama_client.py` should make POST requests to:
```
/api/generate with format: "json" parameter
```

Not to `/api/chat` (which returns 404 in Ollama 0.13.5).

### Verified Working Endpoint (Direct Test)
```bash
curl -X POST http://localhost:11434/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen2.5:7b-instruct-q4_K_M",
    "prompt": "Extract sentiment. Return JSON with sentiment field.",
    "stream": false,
    "format": "json"
  }'
```
**Result**: Success - Returns `{"response": "{\n  \"sentiment\": \"neutral\"\n}", "done": true, ...}`

## Code Status - What Was Changed

### src/ollama_client.py - Lines 295-310 (generate_json method)

**Current Code (SHOULD be correct):**
```python
# Use /api/generate with format: json for structured output
payload = {
    "model": self.config.llm_model,
    "prompt": prompt,
    "stream": False,
    "format": "json",
    "temperature": self.config.temperature,
    "num_predict": 1024
}

result = self._make_request("/api/generate", payload)
raw_text = result.get("response", "")
```

**Other Methods (verified correct):**
- Line 265 in `generate()` method: Uses `"/api/generate"` ✓
- Line 436 in `classify()` method: Uses `"/api/generate"` ✓

### _make_request Method (Line 120-150)
```python
def _make_request(self, endpoint: str, payload: dict, host: str = None, timeout: int = None):
    """Make a POST request to Ollama API."""
    self._throttle()
    
    base_url = host or self.config.llm_host
    url = f"{base_url}{endpoint}"
    timeout = timeout or self.config.timeout
    
    try:
        response = requests.post(url, json=payload, timeout=timeout)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        raise OllamaError(f"HTTP error from Ollama: {e}")
```

### Config (src/config.py)
```python
class OllamaConfig:
    llm_host: str = "http://localhost:11434"  # Actual host (fallback)
    llm_model: str = "qwen2.5:7b-instruct-q4_K_M"
    
    def __post_init__(self):
        env_ollama_host = os.getenv("OLLAMA_HOST")
        if env_ollama_host:
            self.llm_host = env_ollama_host
```

## Troubleshooting Steps Already Attempted

1. **Endpoint Migration History**
   - ✗ Initial: Changed from `/api/generate` to `/api/chat` (wrong)
   - ✗ Second: Migrated to `/v1/chat/completions` (wrong for structured output)
   - ✓ Latest: Reverted to `/api/generate` with `format: "json"` (correct)

2. **Code Verification**
   - ✓ Verified source code has correct endpoint
   - ✓ Git commit created with correct changes (commit 3655cc7)
   - ✓ Tested endpoint directly with curl - works

3. **Container Rebuilds**
   - ✓ Docker image rebuilt with `--no-cache` flag
   - ✓ Old container stopped and removed
   - ✓ New container started with correct environment variables
   - ✗ Pipeline still shows `/api/chat` 404 errors

4. **File Checksum Verification**
   - Container file: `6e13d2a30acec5a56f9b57ce0d8ac596`
   - Local file: `6e13d2a30acec5a56f9b57ce0d8ac596`
   - **Same checksum** - files are identical

5. **Bytecode Cache Issue (Found)**
   - `__pycache__/ollama_client.cpython-312.pyc` still contained old code
   - Cleared pycache with: `find /app -type d -name __pycache__ -exec rm -rf {} +`

## Current Status
- Container stopped and removed (pycache cleared)
- Source code is correct
- Ready for restart with fresh Python bytecode

## The Disconnect
The pipeline error log shows it's calling `/api/chat` but:
- That string doesn't appear in any Python source files
- The source code in the container matches local source (same checksum)
- Direct endpoint testing shows `/api/generate` with `format: "json"` works perfectly
- The `_make_request()` method just forwards whatever endpoint string it receives

**Hypothesis**: Stale Python bytecode in container was being executed instead of fresh source code.

## What We Need From You
1. Help verify the solution will work after container restart with cleared cache
2. If issue persists, check if:
   - There's another Ollama client library being used elsewhere
   - The error message is being generated from somewhere unexpected
   - There's a wrapper or proxy around the Ollama calls
3. Check logs right after container startup to see if imports load fresh bytecode

## Git Information
**Latest commits**:
- `3655cc7`: Fix: generate_json() method now uses /api/generate with format:json for Ollama 0.13.5
- `1c90e17`: Reverted to /api/generate with format:json (incomplete fix at that point)

## Investigation Findings (January 2, 2026)

### Traefik Status
- **Confirmed**: Traefik is running (haiberdyn-gateway container on ports 7777/7778/7779)
- **Finding**: Traefik logs do NOT show `/api/generate` or `/api/chat` errors
- **Conclusion**: Traefik is NOT the cause - Ollama services run directly on port 11434, bypassing Traefik
- **Ollama Containers**: 
  - `ollama-orchestrator` on port 11434 (direct)
  - `ollama-embeddings` on port 11437 (direct)

### Direct Connection Test
**Status**: Container restarted with fresh code
- Code files verified: Match between container and local (same MD5)
- Bytecode cache cleared before restart
- Container is running and ready

### The Mystery
**Observation**: Error logs show `/api/chat` being called, but:
1. No `/api/chat` string exists in any Python source files
2. Latest commits changed all methods to use `/api/generate`
3. Direct testing of `/api/generate` works perfectly
4. The old error logs are from BEFORE the container restart

**Theory**: 
- Old pipeline logs are from previous execution (~03:04 UTC)
- Need to run fresh pipeline test to see if new container actually works
- The "404 on /api/chat" may be from stale logs, not current execution

## Next Steps
1. Clear old log file
2. Restart pipeline with fresh container
3. Monitor NEW logs (not old ones)
4. If issue persists, add debug logging to ollama_client.py to trace which method is being called
