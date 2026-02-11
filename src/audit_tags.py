
import os
import re
from collections import defaultdict
from pathlib import Path

def audit_tags(curator_dir):
    print(f"Scanning {curator_dir}...")
    
    subsystem_counts = defaultdict(int)
    category_counts = defaultdict(int) 
    file_map = defaultdict(list) # subsystem -> list of filenames
    
    files = list(Path(curator_dir).glob("*.curated.md"))
    print(f"Found {len(files)} files.")
    
    tag_pattern = re.compile(r'>\s*\*\*TAGS\*\*:\s*(.+)$', re.MULTILINE)
    tuple_pattern = re.compile(r'(\w+)/(\w+)\s*\((\d+\.?\d*)\)')
    
    no_tags_count = 0
    
    for f in files:
        content = f.read_text(encoding='utf-8')
        match = tag_pattern.search(content)
        if not match:
            no_tags_count += 1
            print(f"[WARN] No tags found in: {f.name}")
            continue
            
        tags_text = match.group(1)
        found_tags = tuple_pattern.findall(tags_text)
        
        if not found_tags:
            no_tags_count += 1
            print(f"[WARN] Tags line found but no valid tuples in: {f.name}")
            continue
            
        # Extract subsystems
        # Logic matches Archivist: max weight wins as "Primary"
        # But here we just audit ALL usage? Or just Primary?
        # User asked "how many blocks classified with tags that don't match". 
        # Usually implies the Primary tag (subsystem).
        
        # Let's verify the Primary logic
        parsed_tags = []
        for sub, cat, weight in found_tags:
            parsed_tags.append({'sub': sub.lower(), 'cat': cat.lower(), 'w': float(weight)})
            
        if parsed_tags:
            primary = max(parsed_tags, key=lambda x: x['w'])
            prim_sub = primary['sub']
            subsystem_counts[prim_sub] += 1
            file_map[prim_sub].append(f.name)

    print("\n=== SUBSYSTEM AUDIT ===")
    print(f"Total Files Scanned: {len(files)}")
    print(f"Files with NO tags: {no_tags_count}")
    print("\nCreate Subsystem | Count | Status (Inferred)")
    print("-" * 50)
    
    # Sort by count desc
    for sub, count in sorted(subsystem_counts.items(), key=lambda x: x[1], reverse=True):
        status = "OK" if count > 5 else "SUSPECT?"
        print(f"{sub:<20} | {count:<5} | {status}")
        
    print("\n=== DETAILED LIST OF SUSPECT SUBSYSTEMS (<5 files) ===")
    for sub, count in subsystem_counts.items():
        if count < 5:
            print(f"\nSubsystem: {sub}")
            for fname in file_map[sub]:
                print(f"  - {fname}")

if __name__ == "__main__":
    # Path inside WSL
    audit_tags("/home/ddavids/.dib_work/4_curator")
