"""
DocIndianaBones Data Models
===========================

Shared data structures used across all pipeline modules.
All models use dataclasses for simplicity and JSON serialization.

Copyright © 2025 HaiberDyn. All rights reserved.
"""

import json
from dataclasses import dataclass, field, asdict
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional, Any
from enum import Enum


class DocumentType(Enum):
    """Classification of document type for vision/detail separation."""
    VISION = "vision"
    DETAIL = "detail"
    RESEARCH = "research"
    AMBIGUOUS = "ambiguous"  # Requires human review


class MergeDecision(Enum):
    """LLM decision when comparing blocks for deduplication."""
    DISTINCT = "distinct"          # Different concepts, keep both
    EXPANSION = "expansion"        # Newer expands older, merge
    REFINEMENT = "refinement"      # Newer refines older, merge
    CONTRADICTION = "contradiction"  # Conflict, requires review
    REVIEW_NEEDED = "review_needed"  # Ambiguous match, requires review


@dataclass
class FileInfo:
    """
    Metadata about a discovered source file.
    
    Created by Compass, used throughout the pipeline.
    """
    
    # Absolute path to the file
    path: str
    
    # File basename
    filename: str
    
    # File size in bytes
    size: int
    
    # Creation timestamp (ISO format)
    created_time: str
    
    # Last modification timestamp (ISO format)  
    modified_time: str
    
    # Keyword frequencies found in file
    keyword_frequencies: Dict[str, int] = field(default_factory=dict)
    
    # Computed confidence score (0.0 - 1.0)
    confidence_score: float = 0.0
    
    # Status: approved, excluded, pending_review
    status: str = "pending_review"
    
    # Hash of file content (for deduplication)
    content_hash: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "FileInfo":
        """Create from dictionary."""
        return cls(**data)


@dataclass
class Manifest:
    """
    Complete manifest of discovered files.
    
    Output of Compass module, input to Excavator.
    """
    
    # Timestamp when manifest was created
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    
    # Root directory that was scanned
    source_root: str = ""
    
    # Keywords used for discovery
    keywords_used: List[str] = field(default_factory=list)
    
    # Total files found
    total_files: int = 0
    
    # Files approved for processing
    approved_files: int = 0
    
    # Files excluded
    excluded_files: int = 0
    
    # Files pending review
    pending_review: int = 0
    
    # Manifest locked status (review complete)
    locked: bool = False
    locked_at: Optional[str] = None
    
    # All discovered files
    files: List[FileInfo] = field(default_factory=list)
    
    def to_json(self, path: Path) -> None:
        """Save manifest to JSON file."""
        data = asdict(self)
        # Convert FileInfo objects to dicts
        data["files"] = [f.to_dict() if hasattr(f, 'to_dict') else f for f in self.files]
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    @classmethod
    def from_json(cls, path: Path) -> "Manifest":
        """Load manifest from JSON file."""
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        # Convert dicts back to FileInfo objects
        data["files"] = [FileInfo.from_dict(f) for f in data.get("files", [])]
        return cls(**data)
    
    def get_approved_files(self) -> List[FileInfo]:
        """Return only approved files for processing."""
        return [f for f in self.files if f.status == "approved"]


@dataclass
class Block:
    """
    A logical block of content extracted from a document.
    
    Created by Excavator, classified by Archeologist.
    """
    
    # Unique identifier for this block
    block_id: str
    
    # Source file path
    source_file: str
    
    # Line number where block starts (1-indexed)
    start_line: int
    
    # Line number where block ends (1-indexed)
    end_line: int
    
    # Original header if present
    header: Optional[str] = None
    
    # Raw content of the block
    content: str = ""
    
    # Block size in bytes
    size: int = 0
    
    # File modification timestamp (for temporal awareness)
    file_modified: Optional[str] = None
    
    # Classification results (set by Archeologist)
    subsystem: Optional[str] = None
    category: Optional[str] = None
    doc_type: Optional[str] = None  # vision/detail/ambiguous
    
    # Tag weights for multi-classification
    tags: List[Dict[str, Any]] = field(default_factory=list)
    
    # Confidence score from classification
    classification_confidence: float = 0.0
    
    # Embedding vector (set during deduplication)
    embedding: Optional[List[float]] = None
    
    @property
    def full_text(self) -> str:
        """Full text for embedding (header + content)."""
        if self.header:
            return f"{self.header}\n{self.content}"
        return self.content
    
    @property
    def primary_tag(self) -> str:
        """Primary tag in subsystem/category format."""
        if self.subsystem and self.category:
            return f"{self.subsystem}/{self.category}"
        return "uncategorized/uncategorized"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary (excludes embedding for size)."""
        d = asdict(self)
        d.pop("embedding", None)  # Don't serialize embeddings
        return d
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Block":
        """Create from dictionary."""
        return cls(**data)


@dataclass
class ClassificationExample:
    """
    A learned example for the feedback loop.
    
    Stores human decisions to improve future classification.
    """
    
    # Snippet of content (first 500 chars)
    content_snippet: str
    
    # Classification results
    subsystem: str
    category: str
    doc_type: str  # vision/detail
    
    # Human decision timestamp
    decided_at: str = field(default_factory=lambda: datetime.now().isoformat())
    
    # Embedding for similarity matching
    embedding: Optional[List[float]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ClassificationExample":
        """Create from dictionary."""
        return cls(**data)


@dataclass
class ReviewItem:
    """
    An item queued for human review.
    
    Used for ambiguous classification and contradictions.
    """
    
    # Unique identifier
    item_id: str
    
    # Type of review needed
    review_type: str  # "vision_or_detail", "contradiction", "classification"
    
    # Block(s) involved
    blocks: List[Dict[str, Any]] = field(default_factory=list)
    
    # Context for the decision
    context: str = ""
    
    # LLM's reasoning/suggestion
    llm_suggestion: Optional[str] = None
    
    # Status: pending, resolved
    status: str = "pending"
    
    # Human decision (when resolved)
    decision: Optional[str] = None
    
    # Resolution timestamp
    resolved_at: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ReviewItem":
        """Create from dictionary."""
        return cls(**data)


@dataclass
class Checkpoint:
    """
    Checkpoint for pipeline resumption.
    
    Each module maintains its own checkpoint.
    """
    
    # Module name
    module: str
    
    # Last successfully processed item
    last_processed: str
    
    # Index/position in processing
    position: int = 0
    
    # Timestamp
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    
    # Additional state (module-specific)
    state: Dict[str, Any] = field(default_factory=dict)
    
    def save(self, path: Path) -> None:
        """Save checkpoint to file."""
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(asdict(self), f, indent=2)
    
    @classmethod
    def load(cls, path: Path) -> Optional["Checkpoint"]:
        """Load checkpoint from file, or None if not exists."""
        if not path.exists():
            return None
        with open(path, 'r', encoding='utf-8') as f:
            return cls(**json.load(f))
