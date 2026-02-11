
import re
from pathlib import Path

def scan_for_internal_blocks():
    curated_dir = Path("curated_backup")
    files = list(curated_dir.rglob("*.md"))
    
    print(f"Scanning {len(files)} files for internal '## SOURCE:' blocks...\n")
    
    consolidation_containers = []
    
    for p in files:
        try:
            with open(p, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()
                
            # Check for the internal block marker
            # We look for "## SOURCE:" which indicates a nested block
            # effectively proving this file is a container/artifact
            if "## SOURCE:" in content:
                consolidation_containers.append(p.name)
                
        except Exception as e:
            print(f"Error reading {p.name}: {e}")

    print(f"--- HIDDEN CONTAINERS FOUND: {len(consolidation_containers)} ---")
    
    with open("expanded_delete_list.txt", "w") as f:
        for name in consolidation_containers:
            print(f"TARGET: {name}")
            f.write(f"{name}\n")

if __name__ == "__main__":
    scan_for_internal_blocks()
