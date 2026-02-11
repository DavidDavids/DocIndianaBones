
import os
from pathlib import Path

def prune_dirty_files():
    curated_dir = Path("curated_backup")
    TARGET_LIST = "dirty_curated_files.txt"
    
    if not os.path.exists(TARGET_LIST):
        print(f"Error: {TARGET_LIST} not found.")
        return
        
    with open(TARGET_LIST, "r", encoding="utf-8") as f:
        targets = [line.strip() for line in f if line.strip()]
    
    print(f"--- PRUNING {len(targets)} POLLUTED FILES ---")
    
    deleted_count = 0
    not_found_count = 0
    
    for name in targets:
        p = curated_dir / name
        if p.exists():
            try:
                p.unlink()
                # print(f"✅ DELETED: {name}") 
                deleted_count += 1
            except Exception as e:
                print(f"❌ FAILED: {name} - {e}")
        else:
            # print(f"⚠️ NOT FOUND: {name}")
            not_found_count += 1
            
    print(f"\nSummary:")
    print(f"  Attempted: {len(targets)}")
    print(f"  Deleted:   {deleted_count}")
    print(f"  Not Found: {not_found_count}")

if __name__ == "__main__":
    prune_dirty_files()
