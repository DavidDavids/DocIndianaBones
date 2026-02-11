
import json
import os
from pathlib import Path

def analyze_manifest():
    manifest_path = "manifest_copy.json"
    
    if not os.path.exists(manifest_path):
        print("Error: manifest_copy.json not found.")
        return

    with open(manifest_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    files = data.get("files", [])
    print(f"Total Files in Manifest: {len(files)}\n")

    # Directories that SHOULD have been excluded
    EXCLUDED_DIRS = {
        "/Old_Sources/",
        "/post_review_waste/",
        "/.git-history/",
        "/test_env/",
        "/templates/",
        "/consolidation_output/"
    }

    waste_count = 0
    waste_examples = []

    for file_entry in files:
        path = file_entry.get("path", "")
        
        is_waste = False
        for bad_dir in EXCLUDED_DIRS:
            if bad_dir in path:
                waste_count += 1
                waste_examples.append(path)
                is_waste = True
                break
    
    print(f"--- MANIFEST AUDIT ---")
    print(f"Valid Files: {len(files) - waste_count}")
    print(f"Waste Files: {waste_count}")
    
    if waste_count > 0:
        print("\nExamples of Waste Files in Manifest:")
        for p in waste_examples[:10]:
            print(f" - {p}")

if __name__ == "__main__":
    analyze_manifest()
