<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/MODEL_SELECTION_SYSTEM.md
PROCESSED: 2026-01-17T04:30:17.426577
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/testing (0.00), logic_flows/requirements (0.50)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Echo Model Selection & Constraints System

**Purpose:** Enable Echo to select appropriate models for different tasks while respecting hardware/cost constraints.

**Features:**
- Define model taxonomy (task → model mapping)
- Define constraints (max size, reserved memory, performance targets)
- Echo intelligently selects model based on task + constraints
- Self-reasoning can kick to larger model when available
- Constraints enforced before execution

---

## Configuration Structure

Add to `memory.json` (Echo reads on startup):

```json
{
  "data": {
    "agent:echo:model_config": {
      "default_model": "llama2:7b",
      "reasoning_model": "mistral:7b",
      "budget_mode": true,
      
      "model_taxonomy": {
        "analysis": "llama2:7b",
        "reasoning": "mistral:7b",
        "coding": "neural-chat:7b",
        "creative": "alpaca:7b",
        "verification": "llama2:7b"
      },
      
      "constraints": {
        "max_model_size_gb": 7,
        "reserved_memory_gb": 2,
        "max_concurrent_models": 1,
        "performance_target_ms": 2000,
        "cost_per_token": 0
      },
      
      "hardware_profile": {
        "current": "laptop_16gb",
        "available_models": [
          "llama2:7b",
          "mistral:7b",
          "neural-chat:7b",
          "alpaca:7b"
        ],
        "potential_agx_profile": "agx_64gb",
        "agx_available_models": [
          "llama2:70b",
          "mistral:large",
          "neural-chat:13b",
          "code-llama:34b"
        ]
      },
      
      "escalation_rules": {
        "self_reasoning_task": {
          "first_attempt": "default_model",
          "escalate_to": "reasoning_model",
          "escalate_when": "confidence < 0.7"
        },
        "complex_analysis": {
          "first_attempt": "analysis",
          "escalate_to": "reasoning_model",
          "escalate_when": "complexity_score > 8"
        },
        "code_generation": {
          "first_attempt": "coding",
          "escalate_to": "reasoning_model",
          "escalate_when": "code_complexity > 50_lines"
        }
      }
    }
  }
}
```

---

## Model Selection Service

Create `Echo_Agent/model_selector.py`:

```python
"""
model_selector.py

Intelligent model selection with constraint enforcement.
Ensures Echo picks the right model for the task without exceeding hardware limits.
"""

import json
import logging
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime

logger = logging.getLogger('ModelSelector')


@dataclass
class ModelConstraints:
    """Hardware and performance constraints."""
    max_model_size_gb: int
    reserved_memory_gb: int
    max_concurrent_models: int
    performance_target_ms: int
    cost_per_token: float = 0


@dataclass
class ModelProfile:
    """Information about a model."""
    name: str
    size_gb: float
    estimated_tokens_per_sec: float
    performance_tier: str  # "fast", "balanced", "powerful"
    specialty: str  # "reasoning", "coding", "analysis", "creative"


class ModelSelector:
    """
    Selects models based on task type and constraints.
    
    Respects hardware limits while picking the best model for the job.
    Can escalate to more powerful models if available and needed.
    """
    
    def __init__(self, memory_client, ollama_client):
        """
        Initialize model selector.
        
        Args:
            memory_client: HaiberDyn_Memory client to read model config
            ollama_client: Ollama client to verify available models
        """
        self.memory = memory_client
        self.ollama = ollama_client
        self.config = self._load_model_config()
        self.available_models = self._discover_available_models()
        self.model_profiles = self._build_model_profiles()
        
        logger.info(f"Model selector initialized with {len(self.available_models)} available models")
        logger.info(f"Constraints: max {self.config.max_model_size_gb}GB, "
                   f"reserved {self.config.reserved_memory_gb}GB")
    
    def _load_model_config(self) -> ModelConstraints:
        """Load model configuration from memory."""
        try:
            config_str = self.memory.load("agent:echo:model_config")
            if config_str and not config_str.startswith("Error"):
                config_dict = json.loads(config_str)
                constraints = config_dict.get("constraints", {})
                
                return ModelConstraints(
                    max_model_size_gb=constraints.get("max_model_size_gb", 7),
                    reserved_memory_gb=constraints.get("reserved_memory_gb", 2),
                    max_concurrent_models=constraints.get("max_concurrent_models", 1),
                    performance_target_ms=constraints.get("performance_target_ms", 2000),
                    cost_per_token=constraints.get("cost_per_token", 0)
                )
        except Exception as e:
            logger.warning(f"Could not load model config from memory: {e}")
        
        # Default constraints (laptop 16GB)
        return ModelConstraints(
            max_model_size_gb=7,
            reserved_memory_gb=2,
            max_concurrent_models=1,
            performance_target_ms=2000,
            cost_per_token=0
        )
    
    def _discover_available_models(self) -> List[str]:
        """Discover models available in Ollama."""
        try:
            # Use Ollama's API to list available models
            url = f"{self.ollama.base_url}/api/tags"
            import json as json_module
            from urllib.request import Request, urlopen
            
            request = Request(url)
            with urlopen(request, timeout=5) as response:
                data = json_module.loads(response.read().decode('utf-8'))
                models = [m.get('name') for m in data.get('models', [])]
                return [m for m in models if m]  # Filter out None
        except Exception as e:
            logger.warning(f"Could not discover models: {e}")
            return ["llama2:7b"]  # Safe default
    
    def _build_model_profiles(self) -> Dict[str, ModelProfile]:
        """Build profile information for each model."""
        profiles = {
            "llama2:7b": ModelProfile(
                name="llama2:7b",
                size_gb=3.8,
                estimated_tokens_per_sec=15,
                performance_tier="balanced",
                specialty="analysis"
            ),
            "llama2:13b": ModelProfile(
                name="llama2:13b",
                size_gb=7.3,
                estimated_tokens_per_sec=8,
                performance_tier="powerful",
                specialty="reasoning"
            ),
            "mistral:7b": ModelProfile(
                name="mistral:7b",
                size_gb=4.1,
                estimated_tokens_per_sec=18,
                performance_tier="fast",
                specialty="reasoning"
            ),
            "neural-chat:7b": ModelProfile(
                name="neural-chat:7b",
                size_gb=4.0,
                estimated_tokens_per_sec=16,
                performance_tier="fast",
                specialty="coding"
            ),
            "llama2:70b": ModelProfile(
                name="llama2:70b",
                size_gb=39.0,
                estimated_tokens_per_sec=3,
                performance_tier="most-powerful",
                specialty="reasoning"
            ),
            "mistral:large": ModelProfile(
                name="mistral:large",
                size_gb=26.0,
                estimated_tokens_per_sec=5,
                performance_tier="powerful",
                specialty="reasoning"
            ),
        }
        return profiles
    
    def select_model(self, task_type: str, escalation_level: int = 0) -> Tuple[str, str]:
        """
        Select best model for task, respecting constraints.
        
        Args:
            task_type: Type of task ("analysis", "reasoning", "coding", "creative", "verification")
            escalation_level: 0=default, 1=escalate to reasoning model
        
        Returns:
            Tuple of (model_name, reason_for_selection)
        """
        # Load model taxonomy from memory
        model_taxonomy = self._get_model_taxonomy()
        
        # Start with default for task type
        if escalation_level == 0:
            model_name = model_taxonomy.get(task_type, "llama2:7b")
        else:
            # Escalate to reasoning model
            model_name = model_taxonomy.get("reasoning", "mistral:7b")
        
        # Check constraints
        profile = self.model_profiles.get(model_name)
        if not profile:
            logger.warning(f"Unknown model {model_name}, falling back to llama2:7b")
            return "llama2:7b", "fallback (unknown model)"
        
        if profile.size_gb > self.config.max_model_size_gb:
            reason = f"Model {model_name} too large ({profile.size_gb}GB > {self.config.max_model_size_gb}GB), " \
                    f"falling back to smaller model"
            logger.warning(reason)
            return "llama2:7b", reason
        
        if model_name not in self.available_models:
            reason = f"Model {model_name} not available on system, falling back to available model"
            logger.warning(reason)
            available = self.available_models[0] if self.available_models else "llama2:7b"
            return available, reason
        
        return model_name, f"selected for {task_type} task (escalation_level={escalation_level})"
    
    def select_for_self_reasoning(self) -> Tuple[str, str]:
        """
        Select model for Echo's self-reasoning about its own decisions.
        Will escalate to more powerful model if confidence is low.
        
        Returns:
            Tuple of (model_name, reason)
        """
        # Try to use reasoning model for self-analysis
        return self.select_model("reasoning", escalation_level=1)
    
    def _get_model_taxonomy(self) -> Dict[str, str]:
        """Get task → model mapping from memory."""
        try:
            config_str = self.memory.load("agent:echo:model_config")
            if config_str and not config_str.startswith("Error"):
                config_dict = json.loads(config_str)
                return config_dict.get("model_taxonomy", {})
        except Exception as e:
            logger.warning(f"Could not load model taxonomy: {e}")
        
        # Default taxonomy
        return {
            "analysis": "llama2:7b",
            "reasoning": "mistral:7b",
            "coding": "neural-chat:7b",
            "creative": "alpaca:7b",
            "verification": "llama2:7b"
        }
    
    def check_constraints_satisfied(self, model: str) -> Tuple[bool, str]:
        """
        Check if model selection satisfies all constraints.
        
        Args:
            model: Model name to check
        
        Returns:
            Tuple of (satisfied: bool, reason: str)
        """
        profile = self.model_profiles.get(model)
        if not profile:
            return False, f"Unknown model: {model}"
        
        if profile.size_gb > self.config.max_model_size_gb:
            return False, f"Model size {profile.size_gb}GB exceeds max {self.config.max_model_size_gb}GB"
        
        if model not in self.available_models:
            return False, f"Model {model} not available in Ollama"
        
        return True, "All constraints satisfied"
    
    def list_available_models(self) -> List[str]:
        """Get list of available models on current system."""
        return self.available_models
    
    def get_model_info(self, model: str) -> Optional[Dict]:
        """Get detailed info about a model."""
        profile = self.model_profiles.get(model)
        if not profile:
            return None
        
        return {
            "name": profile.name,
            "size_gb": profile.size_gb,
            "tokens_per_sec": profile.estimated_tokens_per_sec,
            "tier": profile.performance_tier,
            "specialty": profile.specialty,
            "available": model in self.available_models
        }
    
    def log_model_selection_decision(self, task: str, model: str, reason: str):
        """Log model selection for auditing."""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "task": task,
            "selected_model": model,
            "reason": reason,
            "constraints_satisfied": self.check_constraints_satisfied(model)[0]
        }
        
        # Store to memory for later review
        try:
            key = f"audit:model_selection:{datetime.now().timestamp()}"
            self.memory.store(key, json.dumps(log_entry))
        except Exception as e:
            logger.warning(f"Could not log model selection: {e}")
```

---

## Integration into Echo

Add to `Echo_Agent/echo.py` - modify the autonomy loop:

```python
# In EchoAgentOrchestrator.__init__:
from model_selector import ModelSelector

self.model_selector = ModelSelector(self.memory, self.ollama)

# In autonomy_iteration():

def autonomy_iteration(self):
    """Run one iteration of autonomous agent orchestration."""
    
    # Determine task type
    task_type = self._determine_task_type()  # "analysis", "reasoning", "coding", etc.
    
    # Select appropriate model with constraints
    model_name, selection_reason = self.model_selector.select_model(task_type)
    logger.info(f"Task: {task_type} → Model: {model_name} ({selection_reason})")
    
    # Execute task with selected model
    task_result = self._execute_task_with_model(model_name, task_type)
    
    # Self-reasoning: analyze own decision quality
    self._perform_self_reasoning_if_needed(task_result)

def _perform_self_reasoning_if_needed(self, task_result: Dict):
    """Echo reasons about whether it did well."""
    
    # Determine if we should do self-reasoning
    confidence = task_result.get("confidence", 0.5)
    
    if confidence < 0.7:
        # Low confidence: use reasoning model to analyze decision
        model_name, _ = self.model_selector.select_for_self_reasoning()
        
        prompt = f"""
        I just executed this task with low confidence:
        
        Task: {task_result.get('task')}
        Result: {task_result.get('result')}
        Confidence: {confidence}
        
        Questions:
        1. Did I approach this correctly?
        2. What could I have done better?
        3. What should I remember for next time?
        
        Respond in JSON: {{"assessment": "...", "improvement": "...", "learning": "..."}}
        """
        
        reasoning = self.ollama.generate(model_name, prompt)
        
        # Store learning for future improvement
        try:
            learning_entry = {
                "timestamp": datetime.now().isoformat(),
                "task": task_result.get('task'),
                "reasoning_model": model_name,
                "analysis": reasoning
            }
            self.memory.store(
                f"learning:self_reasoning:{datetime.now().timestamp()}",
                json.dumps(learning_entry)
            )
        except Exception as e:
            logger.error(f"Could not store reasoning learning: {e}")


<!-- BLOCK_SEPARATOR -->

# Integration into Echo

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.70), logic_flows/testing (0.30)

> **TYPE**: detail

```

---

## Configuration File

Create `Echo_Agent/model_config.json`:

```json
{
  "model_config": {
    "default_model": "llama2:7b",
    "reasoning_model": "mistral:7b",
    "budget_mode": true,
    
    "model_taxonomy": {
      "analysis": "llama2:7b",
      "reasoning": "mistral:7b",
      "coding": "neural-chat:7b",
      "creative": "alpaca:7b",
      "verification": "llama2:7b"
    },
    
    "constraints": {
      "max_model_size_gb": 7,
      "reserved_memory_gb": 2,
      "max_concurrent_models": 1,
      "performance_target_ms": 2000,
      "cost_per_token": 0
    },
    
    "escalation_rules": {
      "self_reasoning_task": {
        "first_attempt": "default_model",
        "escalate_to": "reasoning_model",
        "escalate_when": "confidence < 0.7"
      },
      "complex_analysis": {
        "first_attempt": "analysis",
        "escalate_to": "reasoning_model",
        "escalate_when": "complexity_score > 8"
      }
    }
  }
}
```

---

## When AGX Arrives

Update config:

```json
{
  "hardware_profile": "agx_64gb",
  
  "constraints": {
    "max_model_size_gb": 64,
    "reserved_memory_gb": 8,
    "max_concurrent_models": 2,
    "performance_target_ms": 500
  },
  
  "model_taxonomy": {
    "analysis": "llama2:13b",
    "reasoning": "llama2:70b",
    "coding": "code-llama:34b",
    "creative": "mistral:large",
    "verification": "llama2:7b"
  }
}
```

Just change config → ModelSelector will automatically use new models.

---

## Benefits of This Approach

✅ **Constraint enforcement:** Never picks model that violates hardware limits  
✅ **Intelligent escalation:** Can kick to reasoning model when task needs it  
✅ **Hardware-agnostic:** Same code works on laptop (7GB limit) or AGX (64GB limit)  
✅ **Auditable:** Every model selection logged with reasoning  
✅ **Configurable:** Change models via memory, no code changes  
✅ **Self-improving:** Echo learns what models work best for what tasks  

---

## Usage

```python
# In Echo's autonomy loop:
selector = ModelSelector(memory_client, ollama_client)

# Select for analysis task
model, reason = selector.select_model("analysis")
# → ("llama2:7b", "selected for analysis task")

# Escalate for self-reasoning
model, reason = selector.select_for_self_reasoning()
# → ("mistral:7b", "selected for reasoning task (escalation_level=1)")

# Verify constraints
satisfied, msg = selector.check_constraints_satisfied("llama2:70b")
# → (False, "Model size 39.0GB exceeds max 7GB")

# Log decision
selector.log_model_selection_decision("analysis", "llama2:7b", "standard task")
```

