
import os

def analyze_waste_categorization():
    if not os.path.exists("waste_files.txt"):
        print("waste_files.txt not found. Please run find_waste.py first.")
        return

    with open("waste_files.txt", "r", encoding="utf-8") as f:
        files = [line.strip() for line in f if line.strip()]

    artifacts = []
    data_files = []

    # Patterns indicating a file is likely a system output/artifact
    ARTIFACT_PATTERNS = [
        "CONSOLIDATION",
        "CONSOLIDATED",
        "_shard_",
        "PROCESSED",
        "EXTRACTED",
        "ANALYSIS", # risky? User had 11_HAIBERDYN_SUBSTRATE_AGENT_ANALYSIS.md
        "SUMMARY"
    ]
    
    # Refined check: specifically target the recursion vectors
    RECURSION_VECTORS = [
        "CONSOLIDATION_",
        "CONSOLIDATED_"
    ]

    for filename in files:
        is_artifact = False
        
        # Check against strict recursion vectors first
        if any(p in filename for p in RECURSION_VECTORS):
            artifacts.append(filename)
            continue
            
        # What to do with the others?
        # User said "11_HAIBERDYN_SUBSTRATE_AGENT_ANALYSIS.md" might be valid unique knowledge.
        data_files.append(filename)

    print(f"--- REFINED ANALYSIS of {len(files)} 'Waste' Files ---")
    print(f"Recursion Artifacts (SAFE TO DELETE): {len(artifacts)}")
    print(f"Potential Unique Data (KEEP): {len(data_files)}")
    
    print("\n--- ARTIFACTS TO DELETE (Sample) ---")
    for a in artifacts[:10]:
        print(f"DEL {a}")
        
    print("\n--- DATA TO PRESERVE (Sample) ---")
    for d in data_files[:10]:
        print(f"KEEP {d}")
        
    # Generate the safe deletion list
    with open("safe_delete_list.txt", "w") as f:
        for a in artifacts:
            f.write(f"{a}\n")

if __name__ == "__main__":
    analyze_waste_categorization()
