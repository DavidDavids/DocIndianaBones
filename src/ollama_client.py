"""
DocIndianaBones Ollama Client
=============================

Unified client for Ollama API interactions.
Handles embeddings, LLM calls, retries, and throttling.

Copyright © 2025 HaiberDyn. All rights reserved.
"""

import json
import time
import logging
import requests
from typing import List, Dict, Any, Optional
from dataclasses import dataclass

try:
    # Try relative imports (when src is part of a package)
    from .config import OllamaConfig, ThrottleConfig
except ImportError:
    # Fall back to absolute imports (when src is added to sys.path)
    from config import OllamaConfig, ThrottleConfig

logger = logging.getLogger(__name__)


class OllamaError(Exception):
    """Base exception for Ollama client errors."""
    pass


class OllamaConnectionError(OllamaError):
    """Raised when unable to connect to Ollama."""
    pass


class OllamaTimeoutError(OllamaError):
    """Raised when Ollama request times out."""
    pass


class OllamaValidationError(OllamaError):
    """Raised when LLM response fails validation."""
    pass


@dataclass
class LLMResponse:
    """Structured response from LLM call."""
    
    raw_text: str
    parsed: Optional[Dict[str, Any]] = None
    success: bool = True
    error: Optional[str] = None


class OllamaClient:
    """
    Client for Ollama API with built-in throttling and retry logic.
    
    Usage:
        client = OllamaClient()
        
        # Get embedding
        embedding = client.embed("some text")
        
        # Call LLM
        response = client.generate("Your prompt here")
        
        # Call LLM with JSON schema
        result = client.generate_json("Classify this", schema={"type": "object"})
    """
    
    def __init__(
        self,
        config: Optional[OllamaConfig] = None,
        throttle: Optional[ThrottleConfig] = None
    ):
        """
        Initialize Ollama client.
        
        Args:
            config: Ollama configuration (uses defaults if not provided)
            throttle: Throttle configuration for rate limiting
        """
        self.config = config or OllamaConfig()
        self.throttle = throttle or ThrottleConfig()
        
        self._last_call_time = 0.0
        
    def _throttle(self) -> None:
        """Apply throttle delay between API calls."""
        elapsed = time.time() - self._last_call_time
        if elapsed < self.throttle.api_call_delay:
            time.sleep(self.throttle.api_call_delay - elapsed)
        self._last_call_time = time.time()
    
    def _make_request(
        self,
        endpoint: str,
        payload: Dict[str, Any],
        timeout: Optional[int] = None,
        host: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Make HTTP request to Ollama API.
        
        Args:
            endpoint: API endpoint (e.g., "/api/embeddings")
            payload: Request body
            timeout: Request timeout in seconds
            host: Override base URL (for separate embed/LLM hosts)
            
        Returns:
            Response JSON
            
        Raises:
            OllamaConnectionError: If unable to connect
            OllamaTimeoutError: If request times out
        """
        self._throttle()
        
        base_url = host or self.config.llm_host
        url = f"{base_url}{endpoint}"
        timeout = timeout or self.config.timeout
        
        try:
            response = requests.post(url, json=payload, timeout=timeout)
            response.raise_for_status()
            return response.json()
            
        except requests.exceptions.ConnectionError as e:
            raise OllamaConnectionError(f"Cannot connect to Ollama at {url}: {e}")
            
        except requests.exceptions.Timeout as e:
            raise OllamaTimeoutError(f"Request to {url} timed out after {timeout}s")
            
        except requests.exceptions.HTTPError as e:
            raise OllamaError(f"HTTP error from Ollama: {e}")
    
    def check_connection(self, check_embeddings: bool = True) -> bool:
        """
        Check if Ollama services are running and accessible.
        
        Args:
            check_embeddings: Also check embeddings host (if separate)
            
        Returns:
            True if connected, False otherwise
        """
        try:
            # Check LLM host
            response = requests.get(
                f"{self.config.llm_host}/api/tags",
                timeout=5
            )
            if response.status_code != 200:
                return False
            
            # Check embeddings host if separate
            if check_embeddings and self.config.embed_host:
                response = requests.get(
                    f"{self.config.get_embed_host()}/api/tags",
                    timeout=5
                )
                return response.status_code == 200
            
            return True
        except:
            return False
    
    def list_models(self, host: Optional[str] = None) -> List[str]:
        """
        List available models in Ollama.
        
        Args:
            host: Specific host to query (defaults to LLM host)
            
        Returns:
            List of model names
        """
        try:
            base_url = host or self.config.llm_host
            response = requests.get(
                f"{base_url}/api/tags",
                timeout=10
            )
            response.raise_for_status()
            models = response.json().get("models", [])
            return [m.get("name", "") for m in models]
        except Exception as e:
            logger.warning(f"Failed to list models: {e}")
            return []
    
    def embed(self, text: str) -> List[float]:
        """
        Generate embedding for text.
        
        Uses the embeddings host if configured separately.
        
        Args:
            text: Text to embed
            
        Returns:
            Embedding vector as list of floats
        """
        payload = {
            "model": self.config.embed_model,
            "prompt": text
        }
        
        result = self._make_request(
            "/api/embeddings", 
            payload,
            host=self.config.get_embed_host()
        )
        return result.get("embedding", [])
    
    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts.
        
        Args:
            texts: List of texts to embed
            
        Returns:
            List of embedding vectors
        """
        embeddings = []
        for text in texts:
            embeddings.append(self.embed(text))
        return embeddings
    
    def generate(
        self,
        prompt: str,
        temperature: Optional[float] = None,
        max_tokens: int = 2048,
        system: Optional[str] = None
    ) -> str:
        """
        Generate text completion using the LLM host.
        
        Args:
            prompt: User prompt
            temperature: Sampling temperature (uses config default if not set)
            max_tokens: Maximum tokens to generate
            system: Optional system prompt
            
        Returns:
            Generated text
        """
        if system:
            prompt = f"{system}\n\n{prompt}"
        
        payload = {
            "model": self.config.llm_model,
            "prompt": prompt,
            "stream": False,
            "temperature": temperature or self.config.temperature,
            "num_predict": max_tokens
        }
        
        result = self._make_request("/api/generate", payload)
        return result.get("response", "")
    
    def generate_json(
        self,
        prompt: str,
        temperature: Optional[float] = None,
        max_tokens: int = 2048,
        retries: Optional[int] = None
    ) -> LLMResponse:
        """
        Generate JSON response using Ollama's native structured output.
        
        Uses Ollama's `format: "json"` parameter for guaranteed valid JSON,
        with fallback parsing and retry on failure.
        
        Args:
            prompt: Prompt that should produce JSON output
            temperature: Sampling temperature
            max_tokens: Maximum tokens to generate
            retries: Number of retries on validation failure
            
        Returns:
            LLMResponse with parsed JSON or error
        """
        retries = retries or self.config.max_retries
        last_error = None
        
        for attempt in range(retries):
            try:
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
                
                # With format: "json", output should be valid JSON
                # But we still parse and validate
                cleaned = raw_text.strip()
                
                # Parse JSON
                parsed = json.loads(cleaned)
                
                return LLMResponse(
                    raw_text=raw_text,
                    parsed=parsed,
                    success=True
                )
                
            except json.JSONDecodeError as e:
                last_error = str(e)
                logger.warning(f"JSON parse failed (attempt {attempt + 1}/{retries}): {e}")
                
                if attempt < retries - 1:
                    # Add hint to prompt for retry
                    prompt = f"{prompt}\n\nIMPORTANT: Respond with valid JSON only, no markdown or explanation."
                    
        return LLMResponse(
            raw_text=raw_text if 'raw_text' in dir() else "",
            success=False,
            error=f"Failed to parse JSON after {retries} attempts: {last_error}"
        )
    
    def classify(
        self,
        content: str,
        subsystems: List[str],
        categories: List[str],
        examples: Optional[List[Dict[str, str]]] = None
    ) -> LLMResponse:
        """
        Classify content into subsystem/category using Ollama's structured output.
        
        Uses JSON schema with enum validation per DESIGN.md spec:
        - Schema: Enum of subsystems + categories from reference files
        - 3 retry max on validation failure
        
        Args:
            content: Block content to classify
            subsystems: Valid subsystem values (used as enum)
            categories: Valid category values (used as enum)
            examples: Optional few-shot examples from learning
            
        Returns:
            LLMResponse with classification result
        """
        # Build JSON schema with enums for structured output
        schema = {
            "type": "object",
            "properties": {
                "subsystem": {
                    "type": "string",
                    "enum": subsystems + ["uncategorized"]
                },
                "category": {
                    "type": "string", 
                    "enum": categories + ["uncategorized"]
                },
                "confidence": {
                    "type": "number",
                    "minimum": 0.0,
                    "maximum": 1.0
                },
                "secondary_tags": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "subsystem": {"type": "string", "enum": subsystems + ["uncategorized"]},
                            "category": {"type": "string", "enum": categories + ["uncategorized"]},
                            "weight": {"type": "number"}
                        },
                        "required": ["subsystem", "category", "weight"]
                    }
                }
            },
            "required": ["subsystem", "category", "confidence", "secondary_tags"]
        }
        
        # Build examples section for few-shot learning
        examples_text = ""
        if examples:
            examples_text = "\n## Examples from prior decisions (Use this JSON format):\n"
            # Add a synthetic example with secondary tags to show structure
            synthetic_example = json.dumps({
                "subsystem": "technical_architecture",
                "category": "architecture",
                "confidence": 0.9,
                "secondary_tags": [
                    {
                        "subsystem": "security",
                        "category": "compliance", 
                        "weight": 0.7
                    }
                ]
            }, indent=2)
            examples_text += f"\nContent: System architecture design with security compliance notes...\nResponse:\n{synthetic_example}\n"

            for ex in examples:
                example_json = json.dumps({
                    "subsystem": ex.get('subsystem'),
                    "category": ex.get('category'),
                    "confidence": 0.95,
                    "secondary_tags": []
                }, indent=2)
                examples_text += f"\nContent: {ex.get('content', '')[:200]}...\nResponse:\n{example_json}\n"
        
        prompt = f"""You are a document classifier for a knowledge management system.

## Valid Subsystems (MUST use one of these):
{', '.join(subsystems)}

## Valid Categories (MUST use one of these):
{', '.join(categories)}

{examples_text}

## Content to Classify:
{content[:3000]}

## Instructions:
1. Analyze the content to determine the correct subsystem and category.
2. Return a JSON object with EXACTLY these keys: "subsystem", "category", "confidence", "secondary_tags".
3. Use ONLY values from the provided Valid Subsystems and Valid Categories lists.
4. 'secondary_tags' MUST be an array of objects, e.g. [{{"subsystem": "x", "category": "y", "weight": 0.5}}]. Do NOT use strings.

Return valid JSON matching the schema."""

        # Use structured output with schema validation
        # 3 retry max per DESIGN.md spec
        retries = 3
        last_error = None
        
        for attempt in range(retries):
            try:
                payload = {
                    "model": self.config.llm_model,
                    "prompt": prompt,
                    "stream": False,
                    "format": schema,  # ENABLED: Simplified Schema (Type enforcement only)
                    "temperature": self.config.temperature,
                    "num_predict": 1024
                }
                
                result = self._make_request("/api/generate", payload)
                raw_text = result.get("response", "")
                
                # Robust Pattern Matching for JSON
                import re
                json_match = re.search(r"\{.*\}", raw_text, re.DOTALL)
                if json_match:
                    cleaned = json_match.group(0)
                else:
                    cleaned = raw_text.strip()
                
                # Parse and validate
                parsed = json.loads(cleaned)
                
                # NORMALIZATION: Handle key variations from "creative" models
                if "subsystem" not in parsed:
                    if "primary_subsystem" in parsed:
                        parsed["subsystem"] = parsed["primary_subsystem"]
                    elif "sub_system" in parsed:
                        parsed["subsystem"] = parsed["sub_system"]
                        
                if "category" not in parsed:
                    if "primary_category" in parsed:
                        parsed["category"] = parsed["primary_category"]
                    elif "content_type" in parsed:
                        parsed["category"] = parsed["content_type"]
                
                # Validate subsystem is in enum
                if parsed.get("subsystem") not in subsystems + ["uncategorized"]:
                    raise ValueError(f"Invalid subsystem: {parsed.get('subsystem')}")
                
                # Validate category is in enum
                if parsed.get("category") not in categories + ["uncategorized"]:
                    raise ValueError(f"Invalid category: {parsed.get('category')}")
                
                return LLMResponse(
                    raw_text=raw_text,
                    parsed=parsed,
                    success=True
                )
                
            except (json.JSONDecodeError, ValueError) as e:
                last_error = str(e)
                logger.warning(
                    f"Classification validation failed (attempt {attempt + 1}/{retries}): {e} | Raw Response: {raw_text[:200]!r}"
                )
        
        # All retries exhausted - return failure
        return LLMResponse(
            raw_text=raw_text if 'raw_text' in dir() else "",
            success=False,
            error=f"Classification failed after {retries} attempts: {last_error}"
        )
