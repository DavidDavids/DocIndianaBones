
import re
from pathlib import Path
from collections import defaultdict

def scan_blocks():
    curated_dir = Path("curated_backup")
    # Find all consolidated files
    files = list(curated_dir.glob("*CONSOLIDATION*.md")) + list(curated_dir.glob("CONSOLIDATED*.md"))
    
    print(f"Scanning {len(files)} consolidated files for junk blocks...\n")
    
    junk_blocks = []
    
    # Extensions to remove
    JUNK_EXTS = {'.html', '.htm', '.css', '.js', '.ts', '.py', '.json', '.yaml', '.yml', '.xml', '.c', '.cpp', '.h', '.cs', '.map'}

    for p in files:
        print(f"Checking {p.name}...")
        try:
            with open(p, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()
                
            # Regex to find block headers: ## SOURCE: filename (File #ID)
            # We capture the full match to locate it, and the filename/source path to check extension
            # Note: This is a loose check. For precise pruning we need line numbers.
            # Let's iterate line by line to get line numbers.
            pass
        except Exception as e:
            print(f"Error reading {p.name}: {e}")
            continue

        lines = content.splitlines()
        current_block_start = -1
        current_source_ext = ""
        block_count = 0
        
        for i, line in enumerate(lines):
            # Check for block start
            match = re.search(r"^## SOURCE: (.*?) \(File #", line)
            if match:
                # Analyze previous block (not needed for detection, just identifying current)
                filename = match.group(1).strip()
                # Parse extension from filename (or look for **Source File** line next)
                
                # Check extension
                ext = Path(filename).suffix.lower()
                if ext in JUNK_EXTS:
                    # Found a junk block start
                    junk_blocks.append({
                        "file": p.name,
                        "line": i + 1,
                        "source": filename,
                        "ext": ext
                    })
                
                block_count += 1

    print(f"\n--- BLOCK ANALYSIS REPORT ---")
    print(f"Found {len(junk_blocks)} unwanted blocks across {len(files)} files.")
    
    if junk_blocks:
        print("\nExamples:")
        for b in junk_blocks[:20]:
            print(f"[{b['file']}:{b['line']}] {b['source']}")

if __name__ == "__main__":
    scan_blocks()
