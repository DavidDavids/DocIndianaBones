
import json
import os
from pathlib import Path

def trace_missing_files():
    # 1. Load the list of 155 Dirty Sources (The Audit Result)
    # We'll regenerate it from manifest to be sure
    manifest_path = "manifest_copy.json"
    
    with open(manifest_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    manifest_files = {entry.get("path", "") for entry in data.get("files", [])}
    
    # Identify the subset that are "Dirty" (Old_Sources, etc)
    dirty_manifest_paths = []
    EXCLUDED_DIRS = {"Old_Sources", "post_review_waste", ".git-history"}
    
    for p in manifest_files:
        if any(d in p for d in EXCLUDED_DIRS):
            dirty_manifest_paths.append(p)
            
    print(f"Dirty Manifest Entries: {len(dirty_manifest_paths)}")
            
    # 2. Map these to expected Curator filenames
    # Curator logic: output_filename = file_info.path.stem + ".curated.md"
    # But wait, does it handle duplicates? 
    # Let's check potential Curated Names
    expected_curated_names = {}
    for p in dirty_manifest_paths:
        stem = Path(p).stem
        curated_name = f"{stem}.curated.md"
        expected_curated_names[curated_name] = p
        
    # 3. Check what is PHYSICALLY in curated_backup now
    curated_dir = Path("curated_backup")
    actual_files = set(f.name for f in curated_dir.glob("*.md"))
    
    found = []
    missing = []
    
    for curated_name, original_path in expected_curated_names.items():
        if curated_name in actual_files:
            found.append(curated_name)
        else:
            missing.append(curated_name)
            
    print(f"Found in Backup: {len(found)}")
    print(f"Missing from Backup: {len(missing)}")
    
    # 4. Deep Dive into Missing: Did we delete them?
    # We know we deleted ~29 files. 
    # Let's check if the 'missing' names match what we deleted.
    # (We can't check deleted files, but we can check if they AREN'T in the survivor list)
    
    # 5. Check for COLLISIONS
    # Does a survivor file have the same name as a missing dirty file?
    # (i.e. Valid file 'README.curated.md' vs Dirty 'README.curated.md')
    # If so, the Dirty one might have overwritten the Valid one (or vice versa)
    
    print("\n--- COLLISION CHECK ---")
    # Get All Manifest Entries (Dirty + Clean)
    all_manifest_stems = {}
    for p in manifest_files:
        stem = Path(p).stem
        if stem not in all_manifest_stems:
            all_manifest_stems[stem] = []
        all_manifest_stems[stem].append(p)
        
    collision_count = 0
    for stem, paths in all_manifest_stems.items():
        if len(paths) > 1:
            # Check if this collision involves a Dirty file
            has_dirty = any(any(d in p for d in EXCLUDED_DIRS) for p in paths)
            has_clean = any(not any(d in p for d in EXCLUDED_DIRS) for p in paths)
            
            if has_dirty and has_clean:
                # This is a critical collision!
                print(f"COLLISION: {stem}.curated.md")
                print(f"  Sources: {paths}")
                collision_count += 1
                
    print(f"Total Collisions (Dirty vs Clean): {collision_count}")
    
    # If collision_count is high, that explains where the dirty files "went"
    # They merged into the Clean filenames (or vice versa).
    # If Curator overwrites, the LAST one processed wins.
    # If Curator skips duplicates, the FIRST one wins.
    
    # 6. Check if "Missing" files were simply never created? (Input file missing?)
    # We can check if the source file exists on disk.
    
if __name__ == "__main__":
    trace_missing_files()
