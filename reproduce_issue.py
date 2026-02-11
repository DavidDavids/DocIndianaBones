
import sys
import logging
from pathlib import Path
from src.compass import Compass
from src.config import CompassConfig

# Setup logging to console
logging.basicConfig(level=logging.INFO)

def test_exclusions():
    root = Path("/mnt/c/HaiberDyn-Local/github")
    
    # Load real config
    from src.config import CompassConfig
    import yaml
    
    with open("config.yaml", "r") as f:
        y = yaml.safe_load(f)
        
    config = CompassConfig(
        root_dir=root,
        exclude_dirs=y['source']['exclude_directories'],
        extensions=y['source']['extensions'],
        manifest_path=Path("test_manifest.json")
    )
    
    print(f"Testing Compass with root: {root}")
    print(f"Loaded {len(config.exclude_dirs)} exclusions from config.yaml")
    
    compass = Compass(config)
    
    # Manually walk and print
    count = 0
    fail_count = 0
    
    from collections import Counter
    dir_counts = Counter()
    
    print("\n--- Scanning and Analyzing Distributions ---")
    files = []
    for p in compass._walk_directory(root):
        rel = str(p.relative_to(root)).replace('\\', '/')
        files.append(rel)
        # Get top level dir
        parts = rel.split('/')
        if len(parts) > 1:
            top_dir = parts[0]
            if len(parts) > 2:
                sub_dir = f"{parts[0]}/{parts[1]}"
            else:
                sub_dir = top_dir
            dir_counts[sub_dir] += 1
        else:
            dir_counts["root"] += 1
            
    print(f"\nTotal files found: {len(files)}")
    print("\nFile distribution by directory:")
    for d, c in dir_counts.most_common(20):
        print(f"  {d}: {c}")
        
    print("\nSample of 'root' files:" if dir_counts["root"] > 0 else "")
    if dir_counts["root"] > 0:
        for f in [x for x in files if '/' not in x][:10]:
            print(f"  {f}")

if __name__ == "__main__":
    test_exclusions()
