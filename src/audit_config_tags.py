
import re
from collections import defaultdict
from pathlib import Path

def load_reference(path):
    values = set()
    path = Path(path).resolve() # Resolve to absolute
    if not path.exists():
        print(f"[ERROR] Missing reference file: {path}")
        return values
    
    print(f"Loading reference from {path}...")
    try:
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                name = line.split('|')[0].strip().lower()
                if name:
                    values.add(name)
                    # print(f"  Loaded: {name}") # Excessive debug
    except Exception as e:
        print(f"[ERROR] Reading file {path}: {e}")
        
    return values

def audit_tags(curator_dir):
    # Use current directory (project root)
    root_dir = Path(".")
    valid_subsystems = load_reference(root_dir / "subsystems.txt")
    valid_categories = load_reference(root_dir / "categories.txt")
    
    print(f"Valid Subsystems: {len(valid_subsystems)}")
    print(f"Valid Categories: {len(valid_categories)}")
    
    files = list(Path(curator_dir).glob("*.curated.md"))
    print(f"Scanning {len(files)} files in {curator_dir}...\n")
    
    tag_pattern = re.compile(r'>\s*\*\*TAGS\*\*:\s*(.+)$', re.MULTILINE)
    tuple_pattern = re.compile(r'(\w+)/(\w+)\s*\((\d+\.?\d*)\)')
    
    invalid_subsystems = defaultdict(list)
    invalid_categories = defaultdict(list)
    valid_counts = defaultdict(int)
    
    for f in files:
        content = f.read_text(encoding='utf-8')
        match = tag_pattern.search(content)
        if not match:
            continue
            
        tags_text = match.group(1)
        found_tags = tuple_pattern.findall(tags_text)
        
        for sub, cat, weight in found_tags:
            sub = sub.lower()
            cat = cat.lower()
            
            # Check Subsystem
            if sub not in valid_subsystems:
                invalid_subsystems[sub].append(f.name)
            else:
                valid_counts[sub] += 1
                
            # Check Category
            if cat not in valid_categories:
                invalid_categories[cat].append(f.name)

    print("\n=== INVALID SUBSYSTEMS ===")
    if not invalid_subsystems:
        print("None! All subsystems match the allowed list.")
    else:
        for sub, fnames in invalid_subsystems.items():
            print(f"'{sub}' (Count: {len(fnames)})")
            for fn in fnames[:5]:
                print(f"  - {fn}")

    print("\n=== INVALID CATEGORIES ===")
    if not invalid_categories:
        print("None! All categories match the allowed list.")
    else:
        for cat, fnames in invalid_categories.items():
            print(f"'{cat}' (Count: {len(fnames)})")
            for fn in fnames[:5]:
                print(f"  - {fn}")

    print("\n=== VALID SUBSYSTEM COUNTS (Legacy Check) ===")
    # Print specific ones the user was worried about
    legacy_keys = ['ai_compatibility', 'ai_deception', 'natural_assistant']
    for k in legacy_keys:
        if k in valid_subsystems:
            print(f"{k}: {valid_counts[k]} files (VALID per subsystems.txt)")

if __name__ == "__main__":
    audit_tags("/home/ddavids/.dib_work/4_curator")
