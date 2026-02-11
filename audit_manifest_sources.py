
import json
import os
from pathlib import Path

def audit_sources():
    manifest_path = "manifest_copy.json"
    
    if not os.path.exists(manifest_path):
        print("Error: manifest_copy.json not found.")
        return

    with open(manifest_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    files = data.get("files", [])
    print(f"Auditing {len(files)} source files from manifest...\n")

    dirty_sources = []
    
    for entry in files:
        wsl_path = entry.get("path", "")
        # Convert /mnt/c/ to c:/ for Windows access if needed, or keep wsl path if running in wsl
        # We are running in WSL python, so keep wsl path.
        
        try:
            # We are running this script inside WSL (via wsl python3), so paths should work directly
            # providing they are valid /mnt/c/... paths
            
            if not os.path.exists(wsl_path):
                # print(f"MISSING: {wsl_path}")
                continue
                
            with open(wsl_path, 'r', encoding='utf-8', errors='replace') as f:
                # Read first 8KB is usually enough to detect headers, but for safe measure scanning whole file
                # for "## SOURCE:" or separators is safer if they are appended.
                # But consolidation usually puts them at top or throughout.
                content = f.read()
                
            is_dirty = False
            reason = ""
            
            # POLLUTION MARKERS
            if "## SOURCE:" in content:
                is_dirty = True
                reason = "Contains '## SOURCE:' block header"
            elif "<!-- BLOCK_SEPARATOR -->" in content:
                is_dirty = True
                reason = "Contains BLOCK_SEPARATOR"
            elif "CONSOLIDATION" in wsl_path:
                is_dirty = True
                reason = "Filename implies Consolidation Artifact"
                
            if is_dirty:
                dirty_sources.append({
                    "source": wsl_path,
                    "reason": reason,
                    "curated_name": f"{Path(wsl_path).stem}.curated.md"
                })
                
        except Exception as e:
            # print(f"Error reading {wsl_path}: {e}")
            pass

    print(f"--- SOURCE AUDIT RESULTS ---")
    print(f"Scanned: {len(files)}")
    print(f"Dirty Sources Found: {len(dirty_sources)}")
    
    print("\n--- DIRTY SOURCES (Sample) ---")
    for d in dirty_sources[:20]:
        print(f"DIRTY: {Path(d['source']).name}")
        print(f"  Reason: {d['reason']}")
        print(f"  Target to Delete: {d['curated_name']}")
        print("-" * 20)
        
    # Save the list of curated files to delete
    with open("dirty_curated_files.txt", "w", encoding="utf-8") as f:
        for d in dirty_sources:
            f.write(f"{d['curated_name']}\n")

if __name__ == "__main__":
    audit_sources()
