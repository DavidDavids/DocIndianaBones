
import sys
from pathlib import Path

def verify_file(path_str):
    path = Path(path_str)
    if not path.exists():
        print(f"MISSING: {path}")
        return False
        
    print(f"Verifying {path.name}...")
    with open(path, 'r', encoding='utf-8') as f:
        lines = [l.strip() for l in f if l.strip() and not l.startswith('#')]
        
    errors = 0
    for line in lines:
        if '|' in line:
            print(f"  [FAIL] Pipe found: {line}")
            errors += 1
        if ' ' in line and not line.startswith('#'):
             # Allow spaces? Originally subsystems were snake_case.
             # User said "Clean enums". Enums usually snake_case or PascalCase.
             # Let's warn on spaces.
             print(f"  [WARN] Space found (should be slug?): {line}")
             
    if errors > 0:
        print(f"FAILED: {errors} errors in {path.name}")
        return False
    
    print(f"OK: {path.name} ({len(lines)} items)")
    return True

def main():
    root = Path(__file__).parent.parent
    ok_sub = verify_file(root / "subsystems.txt")
    ok_cat = verify_file(root / "categories.txt")
    
    if ok_sub and ok_cat:
        print("\nTAXONOMY VERIFICATION PASSED")
        sys.exit(0)
    else:
        print("\nTAXONOMY VERIFICATION FAILED")
        sys.exit(1)

if __name__ == "__main__":
    main()
