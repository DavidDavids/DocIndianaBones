"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.

Reviewer - Human Review Interface for DocIndianaBones

Implements Phase D from DESIGN.md: Interactive CLI review loop for:
- Low-confidence classification (confidence < 0.50)
- Borderline similarity deduplication (0.72-0.82 range)
- Contradiction resolution

User choices per DESIGN.md:
  [K]eep      → Accept item as-is
  [D]iscard   → Exclude item
  [M]erge     → Force merge (dedup queue only)
  [S]kip      → Skip for now, leave in queue
  [R]emaining → Accept all remaining items
  [C]ancel    → Abort review session
"""

import json
import os
import sys
import textwrap
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Optional, List, Dict, Any, Callable, Union


class ReviewAction(Enum):
    """User actions during review."""
    KEEP = "k"
    DISCARD = "d"
    MERGE = "m"      # Dedup queue only
    SKIP = "s"
    REMAINING = "r"  # Accept all remaining
    CANCEL = "c"


@dataclass
class ReviewItem:
    """A single item awaiting human review."""
    item_id: str
    queue_type: str  # "classification" | "dedup" | "contradiction"
    content_preview: str
    metadata: Dict[str, Any]
    
    # For dedup: the candidate match
    match_preview: Optional[str] = None
    similarity_score: Optional[float] = None


class Reviewer:
    """
    Interactive CLI review interface.
    
    Loads queued items, presents them one-by-one with context,
    and records human decisions for downstream reprocessing.
    """
    
    def __init__(self, output_dir: Union[str, Path]):
        self.output_dir = Path(output_dir)
        
        # Queue file paths
        self.classification_queue_path = self.output_dir / "classification_review_queue.json"
        self.dedup_queue_path = self.output_dir / "dedup_review_queue.json"
        self.contradiction_queue_path = self.output_dir / "contradiction_queue.json"
        
        # Decision log (append-only, survives restarts)
        self.decisions_log_path = self.output_dir / "review_decisions.jsonl"
        
        # Terminal width for formatting
        try:
            self.term_width = os.get_terminal_size().columns
        except OSError:
            self.term_width = 80
    
    # -------------------------------------------------------------------------
    # Queue Loading
    # -------------------------------------------------------------------------
    
    def load_queue(self, queue_type: str) -> List[ReviewItem]:
        """
        Load a review queue from disk.
        
        Args:
            queue_type: "classification" | "dedup" | "contradiction"
            
        Returns:
            List of ReviewItem objects
        """
        path_map = {
            "classification": self.classification_queue_path,
            "dedup": self.dedup_queue_path,
            "contradiction": self.contradiction_queue_path,
        }
        
        queue_path = path_map.get(queue_type)
        if not queue_path:
            raise ValueError(f"Unknown queue type: {queue_type}")
        
        if not queue_path.exists():
            return []
        
        with open(queue_path, "r", encoding="utf-8") as f:
            raw_items = json.load(f)
        
        items = []
        for raw in raw_items:
            item = ReviewItem(
                item_id=raw.get("id", raw.get("block_id", str(len(items)))),
                queue_type=queue_type,
                content_preview=raw.get("content", raw.get("block_a_content", ""))[:2000],
                metadata=raw,
                match_preview=raw.get("block_b_content", "")[:2000] if queue_type == "dedup" else None,
                similarity_score=raw.get("similarity") if queue_type == "dedup" else None,
            )
            items.append(item)
        
        return items
    
    def save_queue(self, queue_type: str, items: List[ReviewItem]) -> None:
        """Save remaining items back to queue file."""
        path_map = {
            "classification": self.classification_queue_path,
            "dedup": self.dedup_queue_path,
            "contradiction": self.contradiction_queue_path,
        }
        
        queue_path = path_map.get(queue_type)
        if not queue_path:
            return
        
        # Convert back to raw format
        raw_items = [item.metadata for item in items]
        
        with open(queue_path, "w", encoding="utf-8") as f:
            json.dump(raw_items, f, indent=2)
    
    def log_decision(self, item: ReviewItem, action: ReviewAction) -> None:
        """Append decision to JSONL log for downstream processing."""
        decision = {
            "item_id": item.item_id,
            "queue_type": item.queue_type,
            "action": action.name,
            "metadata": item.metadata,
        }
        
        with open(self.decisions_log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(decision) + "\n")
    
    # -------------------------------------------------------------------------
    # Display Helpers
    # -------------------------------------------------------------------------
    
    def clear_screen(self) -> None:
        """Clear terminal screen."""
        os.system("cls" if os.name == "nt" else "clear")
    
    def print_header(self, title: str, item_num: int, total: int) -> None:
        """Print review header with progress."""
        self.clear_screen()
        print("=" * self.term_width)
        print(f" {title} ".center(self.term_width))
        print(f" Item {item_num} of {total} ".center(self.term_width))
        print("=" * self.term_width)
        print()
    
    def print_content_box(self, title: str, content: str, max_lines: int = 20) -> None:
        """Print content in a bordered box."""
        print(f"┌─ {title} " + "─" * (self.term_width - len(title) - 4) + "┐")
        
        # Wrap and truncate content
        lines = content.split("\n")
        displayed = 0
        for line in lines:
            if displayed >= max_lines:
                print(f"│ ... ({len(lines) - displayed} more lines)")
                break
            
            # Wrap long lines
            wrapped = textwrap.wrap(line, width=self.term_width - 4) or [""]
            for wrapped_line in wrapped:
                if displayed >= max_lines:
                    break
                print(f"│ {wrapped_line}")
                displayed += 1
        
        print("└" + "─" * (self.term_width - 2) + "┘")
        print()
    
    def print_metadata(self, metadata: Dict[str, Any]) -> None:
        """Print relevant metadata."""
        # Filter to interesting fields
        display_fields = [
            "source_file", "confidence", "similarity",
            "primary_tag", "secondary_tags", "type",
            "reason", "conflict_type"
        ]
        
        print("Metadata:")
        for key in display_fields:
            if key in metadata:
                value = metadata[key]
                if isinstance(value, float):
                    value = f"{value:.3f}"
                elif isinstance(value, list):
                    value = ", ".join(str(v) for v in value[:5])
                print(f"  {key}: {value}")
        print()
    
    def print_actions(self, queue_type: str) -> None:
        """Print available actions."""
        print("-" * self.term_width)
        print("Actions:")
        print("  [K]eep     - Accept item as-is")
        print("  [D]iscard  - Exclude item from output")
        if queue_type == "dedup":
            print("  [M]erge    - Force merge these blocks")
        print("  [S]kip     - Leave in queue for later")
        print("  [R]emaining - Accept all remaining items")
        print("  [C]ancel   - Abort review session")
        print("-" * self.term_width)
    
    def get_action(self, queue_type: str) -> ReviewAction:
        """Get user action with validation."""
        valid_keys = {"k", "d", "s", "r", "c"}
        if queue_type == "dedup":
            valid_keys.add("m")
        
        while True:
            try:
                choice = input("\nChoice: ").strip().lower()
                if not choice:
                    continue
                if choice[0] in valid_keys:
                    return ReviewAction(choice[0])
                print(f"Invalid choice. Use: {', '.join(sorted(valid_keys))}")
            except (EOFError, KeyboardInterrupt):
                return ReviewAction.CANCEL
    
    # -------------------------------------------------------------------------
    # Review Loops
    # -------------------------------------------------------------------------
    
    def review_classification_item(self, item: ReviewItem, num: int, total: int) -> ReviewAction:
        """Review a single classification item."""
        self.print_header("Classification Review", num, total)
        
        self.print_content_box("Content Preview", item.content_preview)
        self.print_metadata(item.metadata)
        self.print_actions("classification")
        
        return self.get_action("classification")
    
    def review_dedup_item(self, item: ReviewItem, num: int, total: int) -> ReviewAction:
        """Review a dedup candidate pair."""
        self.print_header("Deduplication Review", num, total)
        
        print(f"Similarity Score: {item.similarity_score:.3f}")
        print(f"(Threshold: 0.72 candidate, 0.82 auto-merge)")
        print()
        
        self.print_content_box("Block A", item.content_preview, max_lines=15)
        if item.match_preview:
            self.print_content_box("Block B (Candidate Match)", item.match_preview, max_lines=15)
        
        self.print_metadata(item.metadata)
        self.print_actions("dedup")
        
        return self.get_action("dedup")
    
    def review_contradiction_item(self, item: ReviewItem, num: int, total: int) -> ReviewAction:
        """Review a contradiction."""
        self.print_header("Contradiction Review", num, total)
        
        self.print_content_box("Conflicting Content", item.content_preview)
        self.print_metadata(item.metadata)
        
        # Show conflict details if available
        if "conflict_with" in item.metadata:
            print(f"Conflicts with: {item.metadata['conflict_with']}")
        if "resolution_suggestion" in item.metadata:
            print(f"Suggested resolution: {item.metadata['resolution_suggestion']}")
        print()
        
        self.print_actions("contradiction")
        
        return self.get_action("contradiction")
    
    def run_review_loop(
        self,
        queue_type: str,
        review_fn: Callable[[ReviewItem, int, int], ReviewAction]
    ) -> Dict[str, int]:
        """
        Run the main review loop for a queue type.
        
        Returns:
            Stats dict with counts per action
        """
        items = self.load_queue(queue_type)
        
        if not items:
            print(f"No items in {queue_type} queue.")
            return {"total": 0}
        
        print(f"Loaded {len(items)} items from {queue_type} queue.")
        input("Press Enter to begin review...")
        
        stats = {action.name: 0 for action in ReviewAction}
        stats["total"] = len(items)
        
        remaining = []
        i = 0
        
        while i < len(items):
            item = items[i]
            action = review_fn(item, i + 1, len(items))
            
            stats[action.name] += 1
            
            if action == ReviewAction.KEEP:
                self.log_decision(item, action)
                i += 1
                
            elif action == ReviewAction.DISCARD:
                self.log_decision(item, action)
                i += 1
                
            elif action == ReviewAction.MERGE:
                self.log_decision(item, action)
                i += 1
                
            elif action == ReviewAction.SKIP:
                remaining.append(item)
                i += 1
                
            elif action == ReviewAction.REMAINING:
                # Accept all remaining
                for j in range(i, len(items)):
                    self.log_decision(items[j], ReviewAction.KEEP)
                    stats[ReviewAction.KEEP.name] += 1
                stats[action.name] -= 1  # Don't count REMAINING itself
                break
                
            elif action == ReviewAction.CANCEL:
                # Save remaining items back to queue
                remaining.extend(items[i:])
                break
        
        # Save any skipped/cancelled items back to queue
        self.save_queue(queue_type, remaining)
        
        return stats
    
    # -------------------------------------------------------------------------
    # Public API
    # -------------------------------------------------------------------------
    
    def review_classifications(self) -> Dict[str, int]:
        """Review low-confidence classifications."""
        return self.run_review_loop("classification", self.review_classification_item)
    
    def review_dedup_candidates(self) -> Dict[str, int]:
        """Review borderline deduplication candidates."""
        return self.run_review_loop("dedup", self.review_dedup_item)
    
    def review_contradictions(self) -> Dict[str, int]:
        """Review detected contradictions."""
        return self.run_review_loop("contradiction", self.review_contradiction_item)
    
    def review_all(self) -> None:
        """Review all queues in sequence."""
        print("\n" + "=" * self.term_width)
        print(" DocIndianaBones Review Interface ".center(self.term_width))
        print("=" * self.term_width)
        
        # Check queue sizes
        queues = [
            ("classification", self.classification_queue_path),
            ("dedup", self.dedup_queue_path),
            ("contradiction", self.contradiction_queue_path),
        ]
        
        for name, path in queues:
            count = 0
            if path.exists():
                with open(path, "r") as f:
                    count = len(json.load(f))
            print(f"  {name}: {count} items")
        
        print()
        
        # Offer choice
        print("Which queue to review?")
        print("  [1] Classification (low confidence)")
        print("  [2] Deduplication (borderline similarity)")
        print("  [3] Contradictions")
        print("  [A] All queues in sequence")
        print("  [Q] Quit")
        
        choice = input("\nChoice: ").strip().lower()
        
        if choice == "1":
            stats = self.review_classifications()
        elif choice == "2":
            stats = self.review_dedup_candidates()
        elif choice == "3":
            stats = self.review_contradictions()
        elif choice == "a":
            print("\n--- Classification Queue ---")
            self.review_classifications()
            print("\n--- Deduplication Queue ---")
            self.review_dedup_candidates()
            print("\n--- Contradiction Queue ---")
            self.review_contradictions()
            stats = {}
        elif choice == "q":
            print("Exiting.")
            return
        else:
            print("Invalid choice.")
            return
        
        # Print summary
        if stats:
            print("\n" + "=" * self.term_width)
            print(" Review Summary ".center(self.term_width))
            print("=" * self.term_width)
            for action, count in stats.items():
                if count > 0:
                    print(f"  {action}: {count}")


def main():
    """CLI entry point for standalone review."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="DocIndianaBones Human Review Interface"
    )
    parser.add_argument(
        "--output-dir", "-o",
        default="./output",
        help="Output directory containing review queues"
    )
    parser.add_argument(
        "--queue", "-q",
        choices=["classification", "dedup", "contradiction", "all"],
        default="all",
        help="Which queue to review"
    )
    
    args = parser.parse_args()
    
    # Create reviewer with output directory
    reviewer = Reviewer(args.output_dir)
    
    if args.queue == "all":
        reviewer.review_all()
    elif args.queue == "classification":
        reviewer.review_classifications()
    elif args.queue == "dedup":
        reviewer.review_dedup_candidates()
    elif args.queue == "contradiction":
        reviewer.review_contradictions()


if __name__ == "__main__":
    main()
