
import os
from pathlib import Path
import json

def check_collisions():
    # Load the manifest to get all paths
    if not os.path.exists("manifest_copy.json"):
        print("Manifest copy not found.")
        return

    with open("manifest_copy.json", 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    files = data.get("files", [])
    
    # Bucket by filename
    by_name = {}
    for entry in files:
        path = entry.get("path", "")
        name = Path(path).name
        if name not in by_name:
            by_name[name] = []
        by_name[name].append(path)
        
    # Analyze collisions
    collisions = []
    unique_waste = []
    
    waste_dirs = ["/Old_Sources/", "/post_review_waste/", "/.git-history/"]
    
    for name, paths in by_name.items():
        waste_paths = [p for p in paths if any(wd in p for wd in waste_dirs)]
        valid_paths = [p for p in paths if not any(wd in p for wd in waste_dirs)]
        
        if waste_paths and valid_paths:
            collisions.append((name, waste_paths[0], valid_paths[0]))
        elif waste_paths and not valid_paths:
            unique_waste.append((name, waste_paths[0]))
            
    print(f"--- COLLISION REPORT ---")
    print(f"Total Unique Filenames: {len(by_name)}")
    print(f"Conficting Files (Exist in Waste AND Valid): {len(collisions)}")
    print(f"Unique Waste Files (Only exist in Waste): {len(unique_waste)}")
    
    print("\n--- SAMPLE COLLISIONS (Duplicates?) ---")
    for name, waste, valid in collisions[:5]:
        print(f"File: {name}")
        print(f"  WASTE: {waste}")
        print(f"  VALID: {valid}")
        print("-" * 20)
        
    print("\n--- SAMPLE UNIQUE WASTE (Data Loss Risk?) ---")
    for name, waste in unique_waste[:5]:
        print(f"File: {name}")
        print(f"  WASTE: {waste}")

if __name__ == "__main__":
    check_collisions()
