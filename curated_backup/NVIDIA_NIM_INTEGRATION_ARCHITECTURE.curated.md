<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/NVIDIA_NIM_INTEGRATION_ARCHITECTURE.md
PROCESSED: 2026-01-17T04:30:17.428756
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/architecture (1.00), operations/implementation (0.80), security/governance (0.20)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# NVIDIA NIM Integration Architecture

**Purpose**: Framework for integrating NVIDIA NIM (NIM - NVIDIA Inference Microservices) when deploying to NVIDIA Jetson AGX

**Status**: PLANNED - For future hardware deployment
**Target Hardware**: NVIDIA Jetson AGX with CUDA support
**Current Status**: CPU only (laptop development)

---

## Overview

Currently, HaiberDyn uses OLLAMA for LLM inference. With NVIDIA Jetson AGX hardware, we can leverage NVIDIA NIM modules for:
- **Optimized inference** on NVIDIA hardware
- **Better performance** with CUDA acceleration
- **Energy efficiency** on edge devices
- **Enterprise features** for production deployments

---

## Current Architecture (CPU/OLLAMA)

```
┌──────────────────────────────┐
│ HaiberDyn Agent              │
├──────────────────────────────┤
│ echo.py (CLI)                │
│ echo_instance (global)       │
│ task_agent.py                │
│ psychologist_agent.py        │
└───────┬──────────────────────┘
        │ HTTP REST
        ↓
┌──────────────────────────────┐
│ OLLAMA (LLM Inference)       │
├──────────────────────────────┤
│ Model: qwen2.5:7b            │
│ Port: 11434                  │
│ CPU-based inference          │
└──────────────────────────────┘
```

---

## Future Architecture (NVIDIA NIM)

```
┌──────────────────────────────┐
│ HaiberDyn Agent              │
├──────────────────────────────┤
│ echo.py (CLI)                │
│ echo_instance (global)       │
│ task_agent.py                │
│ psychologist_agent.py        │
└───────┬──────────────────────┘
        │ HTTP REST (unified interface)
        ↓
┌──────────────────────────────────┐
│ LLM Service Abstraction Layer    │
├──────────────────────────────────┤
│ llm_client.py (abstract)         │
│ - Supports OLLAMA               │
│ - Supports NVIDIA NIM           │
│ - Fallback logic                │
│ - Runtime selection             │
└───────┬────────────────────┬─────┘
        │                    │
        ↓                    ↓
┌──────────────────┐ ┌──────────────────┐
│ OLLAMA Client    │ │ NIM Client       │
├──────────────────┤ ├──────────────────┤
│ Host: 11434      │ │ Host: 7860       │
│ (CPU inference)  │ │ (GPU inference)  │
└──────────────────┘ │ NVIDIA API Key   │
                     │ Jetson AGX ready │
                     └──────────────────┘
```

---

## Implementation Strategy

### Phase 1: Abstraction Layer (Now - Desktop)

Create a unified LLM client interface that can support multiple backends:

```python
# llm_client.py (NEW)
from abc import ABC, abstractmethod

class LLMClient(ABC):
    """Abstract LLM client for different inference backends"""

    @abstractmethod
    def generate(self, prompt: str, model: str, **kwargs) -> str:
        """Generate response from model"""
        pass

    @abstractmethod
    def is_available(self) -> bool:
        """Check if service is available"""
        pass

    @abstractmethod
    def get_supported_models(self) -> List[str]:
        """List supported models"""
        pass

class OLLAMAClient(LLMClient):
    """OLLAMA LLM client (current - CPU-based)"""

    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url

    def generate(self, prompt: str, model: str = "qwen2.5:7b", **kwargs) -> str:
        # Implementation using OLLAMA HTTP API
        pass

    def is_available(self) -> bool:
        # Check if OLLAMA is running
        pass

class NIMMClient(LLMClient):
    """NVIDIA NIM LLM client (future - GPU-based)"""

    def __init__(self, api_key: str, base_url: str = "http://localhost:7860"):
        self.api_key = api_key
        self.base_url = base_url

    def generate(self, prompt: str, model: str = "meta/llama2-70b", **kwargs) -> str:
        # Implementation using NVIDIA NIM API
        pass

    def is_available(self) -> bool:
        # Check if NIM is running and authorized
        pass

class LLMClientFactory:
    """Factory for selecting LLM backend at runtime"""

    @staticmethod
    def create_client(backend: str = "auto") -> LLMClient:
        """
        Create appropriate LLM client

        backend:
            - "auto": Try NIM first, fallback to OLLAMA
            - "ollama": Force OLLAMA
            - "nim": Force NVIDIA NIM
        """
        if backend == "auto":
            # Try NIM first
            nim_client = NIMMClient(api_key=os.getenv("NVIDIA_NIM_API_KEY"))
            if nim_client.is_available():
                return nim_client
            # Fallback to OLLAMA
            return OLLAMAClient()
        elif backend == "nim":
            return NIMMClient(api_key=os.getenv("NVIDIA_NIM_API_KEY"))
        elif backend == "ollama":
            return OLLAMAClient()
        else:
            raise ValueError(f"Unknown LLM backend: {backend}")
```

### Phase 2: Update Agent Code

Replace direct OLLAMA calls with abstraction layer:

```python
# Before (current - direct OLLAMA)
from ollama_client import OllamaClient

class TaskAgent:
    def __init__(self):
        self.llm = OllamaClient()

    def generate_task(self, prompt):
        return self.llm.generate(prompt, model="qwen2.5:7b")

# After (abstracted - supports both)
from llm_client import LLMClientFactory

class TaskAgent:
    def __init__(self):
        # Auto-selects NIM if available, falls back to OLLAMA
        self.llm = LLMClientFactory.create_client(backend="auto")

    def generate_task(self, prompt):
        return self.llm.generate(prompt)
```

### Phase 3: NIM Configuration (Jetson AGX)

When deploying to Jetson AGX:

```dockerfile
# Dockerfile.jetson (future)
FROM nvidia/cuda:12.2.0-runtime-ubuntu22.04

WORKDIR /app

# Install Python and dependencies
RUN apt-get update && apt-get install -y python3.10 python3-pip
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy application
COPY . .

# NIM configuration
ENV NVIDIA_NIM_API_KEY=${NVIDIA_NIM_API_KEY}
ENV LLM_BACKEND=auto
ENV CUDA_VISIBLE_DEVICES=0

# Expose ports
EXPOSE 8000 7860

CMD ["python3", "echo.py", "--mode", "production"]
```

### Phase 4: Docker Compose with NIM (Jetson AGX)

```yaml
version: '3.8'

services:
  # NIM Service (on Jetson AGX)
  nvidia-nim:
    image: nvcr.io/nvidia/nim:latest
    container_name: nvidia-nim-llm
    ports:
      - "7860:7860"
    volumes:
      - nvidia-nim-cache:/root/.cache
    environment:
      - NVIDIA_NIM_API_KEY=${NVIDIA_NIM_API_KEY}
      - NGC_CLI_API_KEY=${NGC_CLI_API_KEY}
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: all
              capabilities: [gpu]

  # HaiberDyn Memory (unchanged)
  haiberdyn-memory-jetson:
    build:
      context: ./HaiberDyn/Substrate/Memory
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      - API_HOST=0.0.0.0
      - API_PORT=8000

  # HaiberDyn Agent (updated for NIM)
  haiberdyn-agent-jetson:
    build:
      context: ./HaiberDyn/Substrate/Agent
      dockerfile: Dockerfile.jetson
    depends_on:
      - nvidia-nim
      - haiberdyn-memory-jetson
    environment:
      - NVIDIA_NIM_API_KEY=${NVIDIA_NIM_API_KEY}
      - LLM_BACKEND=auto  # Auto-selects NIM if available
      - NIM_BASE_URL=http://nvidia-nim:7860
      - ECHO_MEMORY_API=http://haiberdyn-memory-jetson:8000

volumes:
  nvidia-nim-cache:

networks:
  haiberdyn-jetson:
    driver: bridge
```

---

## Environment Variables

### For NVIDIA NIM (Future - Jetson AGX)

```bash
# Required
export NVIDIA_NIM_API_KEY="your-api-key-here"
export NGC_CLI_API_KEY="your-ngc-key-here"

# Optional
export NIM_BASE_URL="http://localhost:7860"
export LLM_BACKEND="auto"  # or "ollama" or "nim"
export CUDA_VISIBLE_DEVICES="0"  # GPU device selection
```

### For OLLAMA (Current - CPU/Laptop)

```bash
export OLLAMA_BASE_URL="http://localhost:11434"
export OLLAMA_MODEL="qwen2.5:7b"
```

---

## NIM Advantages for Jetson AGX

| Aspect | OLLAMA (CPU) | NVIDIA NIM (GPU) |
|--------|--------------|------------------|
| **Inference Speed** | ~2-5s per token | ~0.2-0.5s per token |
| **Energy Efficiency** | High power draw | Optimized for Jetson |
| **Multi-GPU Support** | No | Yes (if available) |
| **Precision** | FP32/FP16 | INT8/TensorRT optimized |
| **Enterprise Features** | Limited | Full NIM suite |
| **Cost** | Free | Subscription model |
| **Jetson Optimization** | Generic | Built for Jetson |

---

## Deployment Timeline

### Now (Desktop/Laptop)
- ✅ Use OLLAMA for development
- ✅ Create abstraction layer
- ✅ Document NIM integration plan

### Q1 2026 (Jetson AGX arrives)
- [ ] Test NIM on Jetson hardware
- [ ] Implement NIMMClient
- [ ] Create docker-compose.jetson.yml
- [ ] Performance benchmark (OLLAMA vs NIM)
- [ ] Update documentation

### Q2 2026 (Production-Ready)
- [ ] NIM integration fully tested
- [ ] Jetson AGX deployment verified
- [ ] Production tagging (2.0-jetson)
- [ ] Deployment guide for Jetson

---

## Code Files to Create/Modify

### New Files

```
HaiberDyn/Substrate/Agent/
├── llm_client.py              (NEW - abstraction layer)
├── ollama_client_wrapper.py   (NEW - OLLAMA via abstraction)
├── nvidia_nim_client.py       (NEW - NIM client)
├── Dockerfile.jetson          (NEW - Jetson-specific build)
└── docker-compose.jetson.yml  (NEW - Jetson deployment)

HaiberDyn/Substrate/Memory/
└── requirements.jetson.txt    (NEW - Jetson-specific deps)
```

### Modified Files

```
HaiberDyn/Substrate/Agent/
├── echo.py                    (use abstraction layer)
├── task_agent.py              (use abstraction layer)
├── psychologist_agent.py      (use abstraction layer)
└── requirements.txt           (add nvidia-nim client lib)
```

### Configuration

```
.env.jetson                    (NEW - Jetson-specific env vars)
.env.laptop                    (NEW - Laptop/dev env vars)
.env.prod                      (NEW - Production env vars)
```

---

## Testing NIM Integration

### Unit Tests (Even on laptop)

```python
# tests/test_llm_client.py
import pytest
from llm_client import LLMClientFactory, OLLAMAClient, NIMMClient

def test_ollama_client_available():
    """Test OLLAMA client availability check"""
    client = OLLAMAClient()
    # Should work if OLLAMA running
    assert isinstance(client.is_available(), bool)

def test_factory_fallback():
    """Test that factory falls back gracefully"""
    client = LLMClientFactory.create_client(backend="auto")
    # Should create some client (OLLAMA if NIM unavailable)
    assert client is not None

def test_client_interface():
    """Test that all clients implement interface"""
    for client_class in [OLLAMAClient, NIMMClient]:
        client = client_class()
        assert hasattr(client, 'generate')
        assert hasattr(client, 'is_available')
        assert hasattr(client, 'get_supported_models')
```

### Integration Tests (Jetson AGX only)

```python
# tests/test_jetson_nim.py
@pytest.mark.jetson
def test_nim_on_jetson():
    """Test NIM functionality on Jetson AGX"""
    client = NIMMClient(api_key="test-key")
    if client.is_available():
        response = client.generate("Hello world")
        assert len(response) > 0
```

---

## Rollback Plan

If NIM integration causes issues on Jetson:

```bash
# Immediate rollback to OLLAMA
export LLM_BACKEND="ollama"
docker-compose -f docker-compose.jetson.yml restart haiberdyn-agent-jetson

# Or revert to earlier version
git checkout v1.9-jetson  # Last working version
docker-compose -f docker-compose.jetson.yml build --no-cache
docker-compose -f docker-compose.jetson.yml restart
```

---

## Future Enhancements

1. **Multi-Model Support**: Switch between models at runtime
2. **Load Balancing**: Distribute inference across multiple GPUs
3. **Caching**: Cache common inference results
4. **Monitoring**: Track inference latency and resource usage
5. **Auto-Scaling**: Scale inference workers based on load
6. **Fine-Tuning**: Fine-tune NIM models on custom data

---

## References

- [NVIDIA NIM Documentation](https://docs.nvidia.com/nim/)
- [Jetson AGX Specifications](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-agx-orin/)
- [NVIDIA CUDA Toolkit](https://developer.nvidia.com/cuda-toolkit)
- [TensorRT Optimization](https://developer.nvidia.com/tensorrt)

---

## Summary

**Current State** (Laptop/Desktop):
- ✅ OLLAMA for LLM inference (CPU)
- ✅ Development environment ready
- ✅ Code works for Phase B.1 & B.2

**Future State** (Jetson AGX):
- 🔜 NVIDIA NIM abstraction layer
- 🔜 Jetson-optimized deployment
- 🔜 GPU-accelerated inference
- 🔜 Production-grade performance

**Architecture**: Abstraction first, implementation second = easy migration to Jetson when hardware arrives.


