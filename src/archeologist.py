"""
DocIndianaBones Archeologist Module
===================================

LLM-based block classification with feedback learning.

The Archeologist module classifies each block by subsystem and category,
determines vision/detail type, and learns from human decisions to
improve future classifications.

Features:
    - LLM classification with schema validation
    - Vision/detail auto-assignment for clear categories
    - Ambiguous cases queued for human review
    - Feedback loop: learns from human decisions
    - Embedding-based example matching
    - Checkpoint/resume capability

Usage:
    from src.archeologist import Archeologist
    from src.models import Block
    
    archeologist = Archeologist()
    
    for block in blocks:
        classified = archeologist.classify(block)
        if classified.doc_type == "ambiguous":
            # Queue for review
            pass

Copyright © 2025 HaiberDyn. All rights reserved.
"""

import json
import logging
import sys
import uuid
import numpy as np
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, field

try:
    # Try relative imports (when src is part of a package)
    from .config import ArcheologistConfig, ThrottleConfig, OllamaConfig
    from .models import Block, ClassificationExample, ReviewItem, Checkpoint, DocumentType
    from .ollama_client import OllamaClient, OllamaError
except ImportError:
    # Fall back to absolute imports (when src is added to sys.path)
    from config import ArcheologistConfig, ThrottleConfig, OllamaConfig
    from models import Block, ClassificationExample, ReviewItem, Checkpoint, DocumentType
    from ollama_client import OllamaClient, OllamaError

logger = logging.getLogger(__name__)


class Archeologist:
    """
    LLM-based block classification with learning.
    
    Classifies blocks into subsystem/category pairs, determines
    vision vs detail type, and learns from human feedback.
    
    Attributes:
        config: ArcheologistConfig with classification parameters
        ollama: OllamaClient for LLM/embedding calls
        subsystems: List of valid subsystem values
        categories: List of valid category values
    """
    
    def __init__(
        self,
        config: Optional[ArcheologistConfig] = None,
        ollama_config: Optional[OllamaConfig] = None,
        throttle: Optional[ThrottleConfig] = None
    ):
        """
        Initialize Archeologist.
        
        Args:
            config: Archeologist configuration
            ollama_config: Ollama client configuration
            throttle: Throttle configuration
        """
        self.config = config or ArcheologistConfig()
        self.throttle = throttle or ThrottleConfig()
        self.ollama = OllamaClient(ollama_config, throttle)
        
        # Load subsystems and categories
        self.subsystems = self._load_reference_file(self.config.subsystems_file)
        self.categories = self._load_reference_file(self.config.categories_file)
        
        # Load learned examples
        self.examples: List[ClassificationExample] = self._load_examples()
        
        # Review queue
        self.review_queue: List[ReviewItem] = self._load_review_queue()
        
        # Stats
        self._blocks_classified = 0
        self._auto_assigned = 0
        self._queued_for_review = 0
        self._other_count = 0
    
    def _load_reference_file(self, path: Path) -> List[str]:
        """
        Load subsystems or categories from reference file.
        
        Expected format: name | description (one per line)
        Lines starting with # are comments.
        """
        values = []
        
        if not path.exists():
            logger.warning(f"Reference file not found: {path}")
            return values
        
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                # Extract name before pipe
                name = line.split('|')[0].strip()
                if name:
                    values.append(name.lower())
        
        logger.info(f"Loaded {len(values)} values from {path.name}")
        return values
    
    def _load_examples(self) -> List[ClassificationExample]:
        """Load learned examples from file."""
        path = self.config.examples_file
        if not path.exists():
            return []
        
        examples = []
        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for item in data:
                    examples.append(ClassificationExample.from_dict(item))
            logger.info(f"Loaded {len(examples)} classification examples")
        except Exception as e:
            logger.warning(f"Failed to load examples: {e}")
        
        return examples
    
    def _save_examples(self) -> None:
        """Save learned examples to file."""
        path = self.config.examples_file
        path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(path, 'w', encoding='utf-8') as f:
            json.dump([ex.to_dict() for ex in self.examples], f, indent=2)
    
    def _load_review_queue(self) -> List[ReviewItem]:
        """Load review queue from file."""
        path = self.config.review_queue_path
        if not path.exists():
            return []
        
        items = []
        try:
            with open(path, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.strip():
                        items.append(ReviewItem.from_dict(json.loads(line)))
        except Exception as e:
            logger.warning(f"Failed to load review queue: {e}")
        
        return items
    
    def _save_review_queue(self) -> None:
        """Save review queue to file (overwrites with current state)."""
        path = self.config.review_queue_path
        path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(path, 'w', encoding='utf-8') as f:
            for item in self.review_queue:
                f.write(json.dumps(item.to_dict()) + "\n")
    
    def _find_similar_examples(
        self,
        block: Block,
        count: int = 5
    ) -> List[ClassificationExample]:
        """
        Find most similar examples to a block using embeddings.
        
        Args:
            block: Block to match
            count: Number of examples to return
            
        Returns:
            List of similar examples
        """
        if not self.examples:
            return []
        
        # Get embedding for block
        try:
            block_embedding = np.array(self.ollama.embed(block.full_text[:2000]))
        except OllamaError as e:
            logger.warning(f"Failed to embed block: {e}")
            return []
        
        # Calculate similarities
        similarities = []
        for ex in self.examples:
            if ex.embedding:
                ex_embedding = np.array(ex.embedding)
                # Cosine similarity
                sim = np.dot(block_embedding, ex_embedding) / (
                    np.linalg.norm(block_embedding) * np.linalg.norm(ex_embedding)
                )
                similarities.append((sim, ex))
        
        # Sort by similarity descending
        similarities.sort(key=lambda x: x[0], reverse=True)
        
        # Filter by threshold and return top N
        threshold = self.config.example_similarity_threshold
        return [ex for sim, ex in similarities[:count] if sim >= threshold]
    
    def _determine_doc_type(
        self,
        category: str,
        block: Block
    ) -> Tuple[str, bool]:
        """
        Determine if block is vision or detail.
        
        Args:
            category: Classified category
            block: The block
            
        Returns:
            Tuple of (doc_type, needs_review)
        """
        # Clear vision categories
        if category in self.config.vision_categories:
            return DocumentType.VISION.value, False
        
        # Clear detail categories
        if category in self.config.detail_categories:
            return DocumentType.DETAIL.value, False

        # Clear research categories
        if category in self.config.research_categories:
            return DocumentType.RESEARCH.value, False
        
        # Ambiguous - needs review or LLM decision
        return DocumentType.AMBIGUOUS.value, True
    
    def _queue_for_review(
        self,
        block: Block,
        review_type: str,
        context: str = "",
        suggestion: str = ""
    ) -> None:
        """Add block to review queue and append to file immediately."""
        item = ReviewItem(
            item_id=f"review_{uuid.uuid4().hex[:8]}",
            review_type=review_type,
            blocks=[block.to_dict()],
            context=context,
            llm_suggestion=suggestion
        )
        self.review_queue.append(item)
        self._queued_for_review += 1
        
        # Append to JSONL file immediately for UI visibility
        path = self.config.review_queue_path
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, 'a', encoding='utf-8') as f:
            f.write(json.dumps(item.to_dict()) + "\n")
    
    def classify(self, block: Block) -> Block:
        """
        Classify a single block.
        
        Assigns subsystem, category, and doc_type (vision/detail).
        Queues ambiguous cases for human review.
        
        Args:
            block: Block to classify
            
        Returns:
            Block with classification fields populated
        """
        # Find similar examples for few-shot learning
        similar_examples = self._find_similar_examples(block)
        examples_for_prompt = [
            {
                "content": ex.content_snippet[:200],
                "subsystem": ex.subsystem,
                "category": ex.category,
                "doc_type": ex.doc_type
            }
            for ex in similar_examples
        ]
        
        # Call LLM for classification
        try:
            response = self.ollama.classify(
                content=block.full_text[:3000],
                subsystems=self.subsystems,
                categories=self.categories,
                examples=examples_for_prompt if examples_for_prompt else None
            )
            
            if not response.success or not response.parsed:
                logger.warning(f"Classification failed for block {block.block_id}")
                block.subsystem = "uncategorized"
                block.category = "uncategorized"
                block.doc_type = DocumentType.AMBIGUOUS.value
                self._queue_for_review(
                    block, 
                    "classification",
                    context="LLM classification failed",
                    suggestion=response.error or "Unknown error"
                )
                return block
            
            result = response.parsed
            
            # Validate and normalize subsystem
            subsystem = result.get("subsystem", "").lower()
            if subsystem not in self.subsystems:
                subsystem = "other"
            
            # Validate and normalize category
            category = result.get("category", "").lower()
            if category not in self.categories:
                category = "other"
            
            # Active Learning Trap: Stop if too many "other" items (junk/ambiguous overflow)
            if subsystem == "other" or category == "other":
                self._other_count += 1
                if self._other_count >= 20:
                    logger.critical(f"Active Learning Trap: Too many 'other' items ({self._other_count}). Halting for taxonomy review.")
                    self._save_review_queue()
                    sys.exit(10)
            
            # Set classification
            block.subsystem = subsystem
            block.category = category
            block.classification_confidence = result.get("confidence", 0.0)
            
            # Handle secondary tags
            secondary = result.get("secondary_tags", [])
            block.tags = [
                {"subsystem": subsystem, "category": category, "weight": 1.0}
            ]
            for tag in secondary:
                block.tags.append({
                    "subsystem": tag.get("subsystem", "").lower(),
                    "category": tag.get("category", "").lower(),
                    "weight": tag.get("weight", 0.0)
                })
            
            # Determine vision/detail
            doc_type, needs_review = self._determine_doc_type(category, block)
            block.doc_type = doc_type
            
            if needs_review:
                self._queue_for_review(
                    block,
                    "vision_or_detail",
                    context=f"Category '{category}' is ambiguous for vision/detail/research",
                    suggestion=self._get_doc_type_suggestion(block)
                )
            else:
                self._auto_assigned += 1
            
            self._blocks_classified += 1
            
        except OllamaError as e:
            logger.error(f"Ollama error classifying block: {e}")
            block.subsystem = "uncategorized"
            block.category = "uncategorized"
            block.doc_type = DocumentType.AMBIGUOUS.value
        
        return block
    
    def _get_doc_type_suggestion(self, block: Block) -> str:
        """
        Ask LLM for vision/detail/research suggestion on ambiguous block.
        
        Returns a brief explanation for the human reviewer.
        """
        prompt = f"""Analyze this text and determine if it's primarily:
- VISION: Strategic, conceptual, "why" and "what" level thinking
- DETAIL: Implementation, technical, "how" level specifics
- RESEARCH: Raw material, background context, studies, analysis. (Select this if content is exploratory/draft, even if it contains technical details)

Text (first 1000 chars):
{block.full_text[:1000]}

Respond with just: VISION, DETAIL, or RESEARCH followed by a one-sentence reason."""
        
        try:
            response = self.ollama.generate(prompt, max_tokens=100)
            return response.strip()
        except:
            return "Unable to generate suggestion"
    
    def learn_from_decision(
        self,
        block: Block,
        subsystem: str,
        category: str,
        doc_type: str
    ) -> None:
        """
        Learn from a human classification decision.
        
        Stores the decision as an example for future few-shot matching.
        
        Args:
            block: The block that was classified
            subsystem: Human-decided subsystem
            category: Human-decided category
            doc_type: Human-decided doc_type (vision/detail)
        """
        # Get embedding for the block
        try:
            embedding = self.ollama.embed(block.full_text[:2000])
        except OllamaError:
            embedding = None
        
        example = ClassificationExample(
            content_snippet=block.full_text[:500],
            subsystem=subsystem.lower(),
            category=category.lower(),
            doc_type=doc_type.lower(),
            embedding=embedding
        )
        
        self.examples.append(example)
        self._save_examples()
        
        logger.info(f"Learned new example: {subsystem}/{category} ({doc_type})")
    
    def resolve_review(
        self,
        item_id: str,
        decision: str,
        learn: bool = True
    ) -> Optional[Block]:
        """
        Resolve a review queue item.
        
        Args:
            item_id: ID of the review item
            decision: Human decision (format depends on review_type)
            learn: Whether to learn from this decision
            
        Returns:
            Updated block, or None if not found
        """
        for item in self.review_queue:
            if item.item_id == item_id:
                item.status = "resolved"
                item.decision = decision
                item.resolved_at = datetime.now().isoformat()
                
                # Reconstruct block
                if item.blocks:
                    block = Block.from_dict(item.blocks[0])
                    
                    # Apply decision based on review type
                    if item.review_type == "vision_or_detail":
                        block.doc_type = decision.lower()
                        if learn:
                            self.learn_from_decision(
                                block,
                                block.subsystem,
                                block.category,
                                decision
                            )
                    elif item.review_type == "classification":
                        # Decision format: "subsystem/category/doc_type"
                        parts = decision.split('/')
                        if len(parts) >= 2:
                            block.subsystem = parts[0].lower()
                            block.category = parts[1].lower()
                            if len(parts) >= 3:
                                block.doc_type = parts[2].lower()
                            if learn:
                                self.learn_from_decision(
                                    block,
                                    block.subsystem,
                                    block.category,
                                    block.doc_type or "ambiguous"
                                )
                    
                    self._save_review_queue()
                    return block
        
        return None
    
    def get_pending_reviews(self) -> List[ReviewItem]:
        """Get all pending review items."""
        return [item for item in self.review_queue if item.status == "pending"]
    
    def classify_all(
        self,
        blocks: List[Block],
        resume: bool = True
    ) -> List[Block]:
        """
        Classify all blocks.
        
        Args:
            blocks: Blocks to classify
            resume: Whether to resume from checkpoint
            
        Returns:
            List of classified blocks
        """
        classified = []
        start_index = 0
        
        # Check for checkpoint
        if resume:
            checkpoint = Checkpoint.load(self.config.checkpoint_path)
            if checkpoint:
                start_index = checkpoint.position
                logger.info(f"Resuming from block {start_index}")
        
        for i, block in enumerate(blocks):
            if i < start_index:
                continue
            
            classified_block = self.classify(block)
            classified.append(classified_block)
            
            # Checkpoint periodically
            if (i + 1) % self.throttle.checkpoint_frequency == 0:
                checkpoint = Checkpoint(
                    module="archeologist",
                    last_processed=block.block_id,
                    position=i + 1
                )
                checkpoint.save(self.config.checkpoint_path)
                self._save_review_queue()
                logger.info(
                    f"Progress: {i + 1}/{len(blocks)} blocks, "
                    f"{self._auto_assigned} auto-assigned, "
                    f"{self._queued_for_review} queued"
                )
        
        # Final save
        self._save_review_queue()
        
        if self.config.checkpoint_path.exists():
            self.config.checkpoint_path.unlink()
        
        logger.info(
            f"Classification complete: {len(classified)} blocks, "
            f"{self._queued_for_review} need review"
        )
        
        return classified
    
    def classify_stream(
        self,
        blocks,  # Generator[Block] or Iterable[Block]
        resume: bool = True
    ):
        """
        Streaming classification - yields blocks as they're classified.
        
        Per DESIGN.md: "Stream each block immediately to Archeologist 
        (no memory accumulation)"
        
        Args:
            blocks: Iterable/generator of blocks (not loaded into memory)
            resume: Whether to resume from checkpoint
            
        Yields:
            Classified Block objects
        """
        start_index = 0
        
        # Check for checkpoint
        if resume:
            checkpoint = Checkpoint.load(self.config.checkpoint_path)
            if checkpoint:
                start_index = checkpoint.position
                logger.info(f"Resuming from block {start_index}")
        
        for i, block in enumerate(blocks):
            if i < start_index:
                continue
            
            classified_block = self.classify(block)
            
            # Checkpoint periodically
            if (i + 1) % self.throttle.checkpoint_frequency == 0:
                checkpoint = Checkpoint(
                    module="archeologist",
                    last_processed=block.block_id,
                    position=i + 1
                )
                checkpoint.save(self.config.checkpoint_path)
                self._save_review_queue()
                logger.info(
                    f"Progress: {i + 1} blocks, "
                    f"{self._auto_assigned} auto-assigned, "
                    f"{self._queued_for_review} queued"
                )
            
            yield classified_block
        
        # Final save
        self._save_review_queue()
        
        if self.config.checkpoint_path.exists():
            self.config.checkpoint_path.unlink()
        
        logger.info(
            f"Classification complete: {self._blocks_classified} blocks, "
            f"{self._queued_for_review} need review"
        )


def main():
    """CLI entry point for Archeologist module."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="DocIndianaBones Archeologist - Block Classification"
    )
    parser.add_argument(
        "blocks_file",
        type=Path,
        nargs="?",
        default=Path("2_excavator/all_blocks.jsonl"),
        help="Path to blocks.jsonl from Excavator (default: 2_excavator/all_blocks.jsonl)"
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=Path("3_archeologist/classified_blocks.jsonl"),
        help="Output classified blocks file (default: 3_archeologist/classified_blocks.jsonl)"
    )
    parser.add_argument(
        "--subsystems",
        type=Path,
        default=Path("subsystems.txt"),
        help="Subsystems reference file"
    )
    parser.add_argument(
        "--categories",
        type=Path,
        default=Path("categories.txt"),
        help="Categories reference file"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    
    # Configure logging
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    # Load blocks
    blocks = []
    with open(args.blocks_file, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                blocks.append(Block.from_dict(json.loads(line)))
    logger.info(f"Loaded {len(blocks)} blocks")
    
    # Configure archeologist
    config = ArcheologistConfig(
        subsystems_file=args.subsystems,
        categories_file=args.categories
    )
    
    archeologist = Archeologist(config)
    
    # Classify blocks
    classified = archeologist.classify_all(blocks)
    
    # Write output
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        for block in classified:
            f.write(json.dumps(block.to_dict()) + '\n')
    
    logger.info(f"Classified blocks saved to: {args.output}")
    
    # Report pending reviews
    pending = archeologist.get_pending_reviews()
    if pending:
        print(f"\n{len(pending)} items need review. See: {config.review_queue_path}")


if __name__ == "__main__":
    main()
