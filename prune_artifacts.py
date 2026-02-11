
import os
from pathlib import Path

def prune_artifacts():
    curated_dir = Path("curated_backup")
    
    # The 4 targets
    targets = [
        "CONSOLIDATION_CATEGORIES_4_ARCHITECTURE.curated.md",
        "CONSOLIDATION_CATEGORIES_5_SECURITY.curated.md",
        "CONSOLIDATED_REENTRY_PROTOCOL.curated.md",
        "DOCUMENTATION_CONSOLIDATION_MASTER.curated.md"
    ]
    
    print(f"--- PRUNING {len(targets)} ARTIFACTS ---")
    
    deleted_count = 0
    for name in targets:
        p = curated_dir / name
        if p.exists():
            try:
                p.unlink()
                print(f"✅ DELETED: {name}")
                deleted_count += 1
            except Exception as e:
                print(f"❌ FAILED: {name} - {e}")
        else:
            print(f"⚠️ NOT FOUND: {name}")
            
    print(f"\nTotal Deleted: {deleted_count}")

if __name__ == "__main__":
    prune_artifacts()
