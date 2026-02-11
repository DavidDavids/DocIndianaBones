"""
DocIndianaBones Configuration
=============================

Centralized configuration for all pipeline modules.
All values are parameter-driven with sensible defaults.

Environment Variables:
    OLLAMA_HOST: Ollama LLM API endpoint (default: http://localhost:11434)
    OLLAMA_EMBED_HOST: Ollama embeddings API endpoint (defaults to OLLAMA_HOST)
    OLLAMA_LLM_MODEL: LLM model name (default: qwen2.5:7b)
    OLLAMA_EMBED_MODEL: Embedding model name (default: nomic-embed-text)
    THROTTLE_IO_DELAY: Delay between file operations
    THROTTLE_API_DELAY: Delay between API calls
    DEDUP_SIMILARITY_THRESHOLD: Similarity threshold for deduplication

Copyright © 2025 HaiberDyn. All rights reserved.
"""

import os
import logging
import yaml
from pathlib import Path
from dataclasses import dataclass, field
from typing import List, Optional

logger = logging.getLogger(__name__)


@dataclass
class OllamaConfig:
    """
    Configuration for Ollama LLM/embedding service.
    
    Supports separate hosts for LLM and embeddings to match
    the HaiberDyn infrastructure:
      - ollama-orchestrator:11434 (LLM)
      - ollama-embeddings:11437 (embeddings)
    
    Parameters can be provided as constructor arguments or via environment variables.
    Constructor arguments take precedence over environment variables.
    """
    
    # LLM service (ollama_host is the primary name, llm_host for backwards compatibility)
    ollama_host: Optional[str] = None  # Provided via parameter
    llm_host: str = "http://localhost:11434"  # Actual host (fallback)
    llm_model: str = "qwen2.5:7b"
    
    # Embedding service (can be same or different host)
    embed_host: str = ""  # Empty means use llm_host
    embed_model: str = "nomic-embed-text"
    
    # API settings
    timeout: int = 300
    temperature: float = 0.1
    max_retries: int = 3
    
    def __post_init__(self):
        """Initialize with environment variables and parameter precedence."""
        # If ollama_host was provided, use it for llm_host
        if self.ollama_host is not None:
            self.llm_host = self.ollama_host
        else:
            # Otherwise, check environment variable
            env_ollama_host = os.getenv("OLLAMA_HOST")
            if env_ollama_host:
                self.llm_host = env_ollama_host
        
        # If embed_host is empty, check environment variable
        if not self.embed_host:
            env_embed_host = os.getenv("OLLAMA_EMBED_HOST")
            if env_embed_host:
                self.embed_host = env_embed_host

        # Check for model overrides
        env_llm_model = os.getenv("OLLAMA_LLM_MODEL")
        if env_llm_model:
            self.llm_model = env_llm_model
            
        env_embed_model = os.getenv("OLLAMA_EMBED_MODEL")
        if env_embed_model:
            self.embed_model = env_embed_model
    
    def get_embed_host(self) -> str:
        """Get embedding host (falls back to llm_host)."""
        return self.embed_host or self.llm_host
    
    @classmethod
    def from_env(cls) -> "OllamaConfig":
        """Create config from environment variables."""
        return cls(
            ollama_host=os.getenv("OLLAMA_HOST"),
            llm_model=os.getenv("OLLAMA_LLM_MODEL", "qwen2.5:7b"),
            embed_host=os.getenv("OLLAMA_EMBED_HOST", ""),
            embed_model=os.getenv("OLLAMA_EMBED_MODEL", "nomic-embed-text"),
        )


@dataclass
class ThrottleConfig:
    """Configuration for WSL stability and rate limiting."""
    
    # Delay between file operations (seconds)
    file_read_delay: float = 0.05
    
    # Delay between Ollama API calls (seconds)
    api_call_delay: float = 0.1
    
    # Checkpoint frequency (files/blocks between saves)
    checkpoint_frequency: int = 10
    
    # Batch size for parallel processing
    batch_size: int = 10


@dataclass
class CompassConfig:
    """Configuration for Compass (document discovery) module."""
    
    # Root directory to scan
    root_dir: Path = field(default_factory=lambda: Path("."))
    
    # File extensions to include
    extensions: List[str] = field(default_factory=lambda: [".md", ".txt"])
    
    # Directories to exclude from scanning
    exclude_dirs: List[str] = field(default_factory=lambda: [
        ".git", "__pycache__", "node_modules", ".venv", "venv",
        ".pytest_cache", ".mypy_cache", "dist", "build"
    ])
    
    # Keywords for relevance scoring
    keywords: List[str] = field(default_factory=lambda: [
        "haiberdyn", "echo", "substrate", "memory", "task", "agent",
        "tool", "business", "vision", "ai", "system", "intelligent",
        "persona", "natural", "assist", "auxilium", "eve", "troy",
        "polaris", "architecture", "security", "operations"
    ])
    
    # Bytes to read for keyword scanning (performance)
    scan_bytes: int = 52428800  # 50MB
    
    # Confidence threshold for auto-approval
    auto_approve_threshold: float = 0.50
    
    # Output manifest path
    manifest_path: Path = field(default_factory=lambda: Path("manifest.json"))
    
    # Checkpoint path
    checkpoint_path: Path = field(default_factory=lambda: Path("compass_checkpoint.json"))


@dataclass
class ExcavatorConfig:
    """Configuration for Excavator (block extraction) module."""
    
    # Target block size in bytes
    target_block_size: int = 20480  # 20KB
    
    # Backoff sizes on LLM timeout
    backoff_sizes: List[int] = field(default_factory=lambda: [20480, 10240, 5120])
    
    # Checkpoint path
    checkpoint_path: Path = field(default_factory=lambda: Path("excavator_checkpoint.json"))


@dataclass  
class ArcheologistConfig:
    """Configuration for Archeologist (classification) module."""
    
    # Path to subsystems reference file
    subsystems_file: Path = field(default_factory=lambda: Path("subsystems.txt"))
    
    # Path to categories reference file
    categories_file: Path = field(default_factory=lambda: Path("categories.txt"))
    
    # Vision/detail auto-assignment rules
    vision_categories: List[str] = field(default_factory=lambda: [
        "philosophy", "economics", "governance"
    ])
    
    detail_categories: List[str] = field(default_factory=lambda: [
        "implementation", "integration", "requirements",
        "testing", "deployment", "monitoring"
    ])

    # [NEW] Research categories for auto-assignment
    research_categories: List[str] = field(default_factory=lambda: [
        "research", "background", "context", "studies", 
        "analysis", "competitors", "history", "references"
    ])
    
    # Categories requiring LLM decision for vision/detail/research
    ambiguous_categories: List[str] = field(default_factory=lambda: [
        "architecture", "operations", "security", 
        "temporal", "documentation"
    ])
    
    # Path to learned examples (feedback loop)
    examples_file: Path = field(default_factory=lambda: Path("classification_examples.json"))
    
    # Number of similar examples to include in prompt
    example_count: int = 5
    
    # Similarity threshold for example matching
    example_similarity_threshold: float = 0.75
    
    # Review queue path (standardized for UI)
    review_queue_path: Path = field(default_factory=lambda: Path("queues/classification_queue.jsonl"))
    
    # Checkpoint path
    checkpoint_path: Path = field(default_factory=lambda: Path("archeologist_checkpoint.json"))


@dataclass
class DeduplicationConfig:
    """
    Configuration for semantic deduplication.
    
    Thresholds per OPUS_DEDUPLICATION.md and COPILOT_DEEPTHINK_DEDUPLICATION.md:
    - >= auto_merge_threshold (0.82): Auto-merge (LLM validates)
    - >= similarity_threshold (0.72) and < 0.82: Queue for human review
    - < similarity_threshold (0.72): Distinct (skip)
    """
    
    # Minimum similarity to consider as candidate pair (OPUS: 0.72 -> Raised to 0.85 for precision)
    similarity_threshold: float = 0.85
    
    # High confidence threshold for auto-merge (DEEPTHINK: 0.82 -> Raised to 0.95 for safety)
    auto_merge_threshold: float = 0.95
    
    # Below this threshold, skip LLM entirely (OPUS: 0.72 -> Raised to 0.85)
    skip_threshold: float = 0.85
    
    # Queue pairs in range [similarity_threshold, auto_merge_threshold) for review
    queue_for_review: bool = True
    
    # Contradiction queue path
    contradiction_queue_path: Path = field(default_factory=lambda: Path("queues/contradiction_queue.jsonl"))
    
    # Review queue path (for borderline similarity cases)
    review_queue_path: Path = field(default_factory=lambda: Path("queues/dedup_queue.jsonl"))


@dataclass
class PipelineConfig:
    """Master configuration for the full pipeline."""
    
    ollama: OllamaConfig = field(default_factory=OllamaConfig)
    throttle: ThrottleConfig = field(default_factory=ThrottleConfig)
    compass: CompassConfig = field(default_factory=CompassConfig)
    excavator: ExcavatorConfig = field(default_factory=ExcavatorConfig)
    archeologist: ArcheologistConfig = field(default_factory=ArcheologistConfig)
    deduplication: DeduplicationConfig = field(default_factory=DeduplicationConfig)
    
    # Output directory for all generated files
    output_dir: Path = field(default_factory=lambda: Path("output"))
    
    # Working directory for checkpoints and queues
    work_dir: Path = field(default_factory=lambda: Path(".dib_work"))
    
    @classmethod
    def from_env(cls) -> "PipelineConfig":
        """Create full config from environment variables."""
        config = cls()
        config.ollama = OllamaConfig.from_env()
        
        # Respect WORK_PATH environment variable (set by container UI)
        work_path_env = os.getenv("WORK_PATH")
        if work_path_env:
            config.work_dir = Path(work_path_env)
        
        if os.getenv("DIB_ROOT_DIR"):
            config.compass.root_dir = Path(os.getenv("DIB_ROOT_DIR"))
        if os.getenv("DIB_OUTPUT_DIR"):
            config.output_dir = Path(os.getenv("DIB_OUTPUT_DIR"))
        elif work_path_env:
            # If WORK_PATH is set but DIB_OUTPUT_DIR is not, use WORK_PATH for output
            config.output_dir = Path(work_path_env)
        
        # Load extensions from UI-configured list if provided
        extensions_env = os.getenv("DIB_EXTENSIONS")
        if extensions_env:
            try:
                import json
                # Handle both JSON list and newline-separated string
                if extensions_env.strip().startswith('['):
                    config.compass.extensions = json.loads(extensions_env)
                else:
                    config.compass.extensions = [e.strip() for e in extensions_env.split('\n') if e.strip()]
            except (json.JSONDecodeError, ValueError) as e:
                import logging
                logging.getLogger(__name__).warning(
                    f"Failed to parse DIB_EXTENSIONS: {e}, using defaults"
                )
        
        # Load exclude_dirs from UI-configured list if provided
        exclude_dirs_env = os.getenv("DIB_EXCLUDE_DIRS")
        if exclude_dirs_env:
            try:
                import json
                config.compass.exclude_dirs = json.loads(exclude_dirs_env)
            except (json.JSONDecodeError, ValueError) as e:
                logger.warning(
                    f"Failed to parse DIB_EXCLUDE_DIRS: {e}, using defaults"
                )

        # CRITICAL FIX: Load user config from config.yaml (UI Settings)
        # This overrides defaults/env vars with choices from the Inclusions Manager
        config_yaml_path = config.work_dir / "config.yaml"
        if config_yaml_path.exists():
            try:
                with open(config_yaml_path, 'r') as f:
                    user_config = yaml.safe_load(f)
                
                if user_config and "source" in user_config:
                    src_conf = user_config["source"]
                    
                    # Apply extensions override
                    if "extensions" in src_conf and isinstance(src_conf["extensions"], list):
                        # Filter out disabled extensions (if UI saves them all but marks disabled? 
                        # Assuming UI saves ONLY enabled ones based on ConfigManager default)
                        config.compass.extensions = src_conf["extensions"]
                        logger.info(f"Loaded {len(config.compass.extensions)} extensions from config.yaml")
                        
                    # Apply exclusions override
                    if "exclude_directories" in src_conf and isinstance(src_conf["exclude_directories"], list):
                        config.compass.exclude_dirs = src_conf["exclude_directories"]
                        logger.info(f"Loaded {len(config.compass.exclude_dirs)} exclusions from config.yaml")
                        
            except Exception as e:
                logger.warning(f"Failed to load user config.yaml: {e}")
        
        return config
