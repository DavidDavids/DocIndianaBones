
import random
import re
from pathlib import Path

def verify_sample():
    # Load file list
    try:
        with open("curated_files_list.txt", "r", encoding="utf-8") as f:
            files = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("Error: curated_files_list.txt not found.")
        return

    if not files:
        print("No files to sample.")
        return

    # Pick 20 random files
    sample_size = min(20, len(files))
    sample = random.sample(files, sample_size)
    
    print(f"--- VERIFYING {sample_size} RANDOM FILES ---\n")
    
    issues_found = 0

    for path_str in sample:
        # Resolve WSL path to Windows path for reading
        # Assumption: Running this script via 'wsl python3' so paths are valid locally
        # If running from Windows python, need to map /home/ddavids -> \\wsl$\...
        # Let's assume we run this FROM WSL.
        p = Path(path_str)
        
        try:
            with open(p, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()
                
            # Count SOURCE headers
            sources = re.findall(r"SOURCE: (.*)", content)
            
            print(f"File: {p.name}")
            if len(sources) == 0:
                print(f"  ❌ NO SOURCE HEADER FOUND")
                issues_found += 1
            elif len(sources) > 1:
                unique_sources = set(sources)
                if len(unique_sources) > 1:
                     print(f"  ❌ MULTIPLE SOURCES DETECTED: {unique_sources}")
                     issues_found += 1
                else:
                     print(f"  ⚠️ Duplicate headers (same source): {sources[0]}")
            else:
                print(f"  ✅ Source: {sources[0]}")
                
        except Exception as e:
            print(f"  ❌ Error reading file: {e}")
            issues_found += 1
            
    if issues_found == 0:
        print("\n✅ VERIFICATION PASSED: All sampled files have exactly one source.")
    else:
        print(f"\n❌ VERIFICATION FAILED: {issues_found} issues detected.")

if __name__ == "__main__":
    verify_sample()
