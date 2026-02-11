
import json
import os
from pathlib import Path

def map_pollution():
    manifest_path = "manifest_copy.json"
    
    if not os.path.exists(manifest_path):
        print("Error: manifest_copy.json not found.")
        return

    with open(manifest_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    files = data.get("files", [])
    
    # Directories to exclude (The Pollution)
    EXCLUDED_DIRS = {
        "/Old_Sources/",
        "/post_review_waste/",
        "/.git-history/",
        "/test_env/",
        "/templates/",
        "/consolidation_output/"
    }

    pollution_targets = []
    
    print(f"Scanning {len(files)} manifest entries for pollution sources...\n")

    for file_entry in files:
        path = file_entry.get("path", "")
        
        is_waste = False
        for bad_dir in EXCLUDED_DIRS:
            if bad_dir in path:
                # This is a pollution file
                # Calculate the expected curator output name
                stem = Path(path).stem
                curated_name = f"{stem}.curated.md"
                pollution_targets.append((path, curated_name))
                is_waste = True
                break

    print(f"--- POLLUTION MAPPING REPORT ---")
    print(f"Identified {len(pollution_targets)} polluted source files.")
    
    # Check against files actually in curated_backup
    curated_dir = Path("curated_backup")
    found_targets = []
    
    for src, curated_name in pollution_targets:
        # We need to find this file. Since curated files are flat or structured?
        # Curator script says: self.output_dir / output_name 
        # But previous recursive scan showed them flat or in subdirs?
        # Step 664 showed them flat in curated_backup/
        
        target_path = curated_dir / curated_name
        if target_path.exists():
            found_targets.append(curated_name)
    
    print(f"Found {len(found_targets)} corresponding *.curated.md files in backup.")
    
    # FILTER: User says only ~4 files are dirty (the consolidations)
    # The rest of Old_Sources is valid legacy data.
    
    real_targets = []
    for t in found_targets:
        if "CONSOLIDATION" in t or "CONSOLIDATED" in t:
            real_targets.append(t)
            
    print(f"\n--- REFINED HIT LIST ({len(real_targets)} files) ---")
    for t in real_targets:
        print(f"DELETE: {t}")

    # Save the list
    with open("pollution_list.txt", "w", encoding="utf-8") as f:
        for t in real_targets:
            f.write(f"{t}\n")

if __name__ == "__main__":
    map_pollution()
