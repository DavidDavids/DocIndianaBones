
import re
import os
from pathlib import Path
from collections import defaultdict

def analyze_sources():
    curated_dir = Path("curated_backup")
    if not curated_dir.exists():
        print("Error: curated_backup directory not found.")
        return

    files = list(curated_dir.rglob("*.md"))
    print(f"Scanning {len(files)} files in curated_backup (recursive)...\n")

    extensions = defaultdict(int)
    keep_count = 0
    junk_count = 0
    junk_paths = []

    # Safe extensions
    KEEP_EXTS = {'.md', '.txt', '.rst'}
    
    # Known Junk (explicit exclusion list)
    JUNK_EXTS = {'.html', '.htm', '.css', '.js', '.ts', '.py', '.json', '.yaml', '.yml', '.sh', '.xml', '.c', '.cpp', '.h', '.cs', '.map', '.lock', '.toml'}

    for p in files:
        source_ext = None
        try:
            with open(p, 'r', encoding='utf-8', errors='replace') as f:
                # Read just the first 1KB to find the header
                head = f.read(1024)
            
            # Look for the robust "**Source File**:" line, handling bullets/spaces
            match = re.search(r"SOURCE: (.*)", head)
            if match:
                source_path = match.group(1).strip()
                if "tasks.html" in source_path:
                    print(f"FOUND TASKS.HTML in {p.name} -> {source_path}")
                source_ext = Path(source_path).suffix.lower()
                
                # Normalize no-extension files
                if not source_ext:
                    source_ext = "(no extension)"
                
                extensions[source_ext] += 1
                
                if source_ext in JUNK_EXTS:
                    junk_count += 1
                    junk_paths.append(str(p.name))
                else:
                    keep_count += 1
            else:
                # Fallback: Check filename if header missing (shouldn't happen)
                print(f"⚠️ No SOURCE header in {p.name}")
                source_ext = "(unknown)"
                extensions[source_ext] += 1
                keep_count += 1 # Flag as unknown

        except Exception as e:
            print(f"Error reading {p.name}: {e}")

    print("\n--- SOURCE EXTENSION BREAKDOWN ---")
    for ext, count in sorted(extensions.items(), key=lambda x: x[1], reverse=True):
        status = "JUNK" if ext in JUNK_EXTS else "KEEP"
        print(f"{ext}: {count} ({status})")

    print(f"\nTotal Files: {len(files)}")
    print(f"TO KEEP: {keep_count}")
    print(f"TO REMOVE: {junk_count}")
    
    if junk_count > 0:
        print("\nFiles to remove:")
        for name in junk_paths[:10]:
            print(f" - {name}")
        if len(junk_paths) > 10:
            print(f" ... and {len(junk_paths)-10} more")

if __name__ == "__main__":
    analyze_sources()
