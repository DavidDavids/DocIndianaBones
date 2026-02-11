
import os
from pathlib import Path
from collections import defaultdict

def analyze():
    # Load file list
    with open("curated_files_list.txt", "r", encoding="utf-8") as f:
        files = [line.strip() for line in f if line.strip()]

    print(f"Total files found: {len(files)}")

    extensions = defaultdict(int)
    keep_files = []
    junk_files = []

    # Safe extensions (Implicitly everything NOT in JUNK)
    JUNK_EXTS = {'.html', '.htm', '.css', '.js', '.ts', '.py', '.json', '.yaml', '.yml', '.sh', '.xml', '.c', '.cpp', '.h', '.cs', '.map'}

    for path_str in files:
        # Expected format: /home/.../output/2_curator/filename.ext.curated.md
        p = Path(path_str)
        name = p.name # filename.ext.curated.md
        
        # Strip .curated.md to get original filename
        if name.endswith('.curated.md'):
            original_name = name[:-11]
            original_ext = Path(original_name).suffix.lower()
            
            # If no extension, assume it's a documentation file (e.g. README, LICENSE, CAPS_FILE)
            if not original_ext:
                original_ext = "(no extension)"
            
            extensions[original_ext] += 1
            
            # EXPLICIT JUNK LIST (everything else is kept)
            JUNK_EXTS = {'.html', '.htm', '.css', '.js', '.ts', '.py', '.json', '.yaml', '.yml', '.sh', '.xml', '.c', '.cpp', '.h', '.cs', '.map'}
            
            if original_ext in JUNK_EXTS:
                junk_files.append(path_str)
            else:
                keep_files.append(path_str)
        else:
            # Fallback (unexpected naming)
            junk_files.append(path_str)

    # Generat Report
    print("\n--- EXTENSION BREAKDOWN ---")
    for ext, count in sorted(extensions.items(), key=lambda x: x[1], reverse=True):
        status = "JUNK" if ext in JUNK_EXTS else "KEEP"
        print(f"{ext}: {count} ({status})")

    print("\n--- SUMMARY ---")
    print(f"KEEP: {len(keep_files)} files (Knowledge)")
    print(f"JUNK: {len(junk_files)} files (Code/Web/Config)")
    
    # Save Report
    with open("pruning_report.txt", "w", encoding="utf-8") as f:
        f.write("--- PRUNING DRY RUN REPORT ---\n")
        f.write(f"Total Files: {len(files)}\n\n")
        f.write(f"TO KEEP: {len(keep_files)}\n")
        f.write(f"TO MOVE (JUNK): {len(junk_files)}\n\n")
        f.write("--- BREAKDOWN ---\n")
        f.write("--- BREAKDOWN ---\n")
        for ext, count in sorted(extensions.items(), key=lambda x: x[1], reverse=True):
            status = "MOVE" if ext in JUNK_EXTS else "KEEP"
            f.write(f"{ext}: {count} [{status}]\n")

if __name__ == "__main__":
    analyze()
