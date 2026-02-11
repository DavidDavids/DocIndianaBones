
from pathlib import Path
import re

def find_excluded_sources():
    curated_dir = Path("curated_backup")
    files = list(curated_dir.rglob("*.md"))
    
    # Directories that SHOULD have been excluded
    EXCLUDED_DIRS = {
        "/Old_Sources/",
        "/post_review_waste/",
        "/.git-history/",
        "/test_env/",
        "/templates/" 
    }
    
    waste_files = []
    
    print(f"Scanning {len(files)} files for excluded sources...\n")
    
    for p in files:
        try:
            with open(p, 'r', encoding='utf-8', errors='replace') as f:
                head = f.read(1024)
            
            match = re.search(r"SOURCE: (.*)", head)
            if match:
                source_path = match.group(1).strip()
                
                # Check if source contains any excluded directory string
                for bad_dir in EXCLUDED_DIRS:
                    if bad_dir in source_path:
                        waste_files.append((p.name, source_path))
                        break
        except Exception:
            pass

    print(f"--- WASTE FILES FOUND: {len(waste_files)} ---")
    
    with open("waste_files.txt", "w", encoding="utf-8") as f:
        for name, src in waste_files:
            print(f"DEL {name}")
            f.write(f"{name}\n")
            
    # Check for specific ghosts
    ghosts = [
        "CONSOLIDATION_CATEGORIES_4_ARCHITECTURE.curated.md",
        "CONSOLIDATION_CATEGORIES_5_SECURITY.curated.md"
    ]
    print("\n--- GHOST CHECK ---")
    for g in ghosts:
        found = any(name == g for name, _ in waste_files)
        print(f"{g}: {'FOUND IN WASTE (Will be deleted)' if found else 'NOT FOUND (Keep?)'}")

if __name__ == "__main__":
    find_excluded_sources()
