
import sys
import argparse
import subprocess
import logging
import json
from pathlib import Path
from typing import List, Optional

# Configure logging to match UI expectation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("src.main")

def run_command(cmd: List[str], cwd: Path) -> bool:
    """Run a command and steam output."""
    try:
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            cwd=cwd
        )
        
        for line in process.stdout:
            print(line, end='')
            
        process.wait()
        return process.returncode == 0
    except Exception as e:
        logger.error(f"Failed to run command {' '.join(cmd)}: {e}")
        return False

def check_manifest_status(work_path: Path) -> str:
    manifest_path = work_path / "1_compass" / "manifest.json"
    if not manifest_path.exists():
        return "missing"
    
    try:
        with open(manifest_path, 'r') as f:
            data = json.load(f)
            if data.get("pending_review", 0) > 0:
                return "pending"
            return "approved"
    except:
        return "error"

def main():
    parser = argparse.ArgumentParser(description="DocIndianaBones Pipeline Orchestrator (Shim)")
    parser.add_argument("root_dir", type=Path, help="Source root directory")
    parser.add_argument("-o", "--output", type=Path, help="Work directory (e.g. .dib_work)")
    parser.add_argument("--resume", action="store_true", help="Resume from checkpoint")
    parser.add_argument("--start-from-stage", type=str, help="Start from specific stage")
    
    args = parser.parse_args()
    
    work_path = args.output
    root_dir = args.root_dir
    project_root = Path(__file__).parent.parent
    
    # Define stage paths based on work_path (V3.0 Structure)
    compass_out = work_path / "1_compass" / "manifest.json"
    manifest_locked = work_path / "1_compass" / "manifest_locked.json"
    excavator_out = work_path / "2_excavator" / "all_blocks.jsonl"
    archeologist_out = work_path / "3_archeologist" / "classified_blocks.jsonl"
    curator_out = work_path / "4_curator"
    archivist_out = work_path / "5_archivist"

    # --- STAGE 1: COMPASS ---
    if not args.start_from_stage or args.start_from_stage == "compass":
        print("[STAGE:compass] Starting Discovery...")
        
        # Check if we assume manifest is already done/locked? 
        # If manifest_locked exists, we skip compass?
        if manifest_locked.exists() and args.resume:
            logger.info("Manifest locked found. Skipping Compass.")
        else:
            cmd = [
                sys.executable, "src/compass.py",
                str(root_dir),
                "-o", str(compass_out)
            ]
            if not run_command(cmd, project_root):
                sys.exit(1)
            
            # Check for pending reviews
            status = check_manifest_status(work_path)
            if status == "pending":
                print("[PAUSE:REVIEWS_PENDING] Manifest requires review.")
                sys.exit(0) # Exit cleanly to let UI pause

    # --- STAGE 2: MANIFEST CHECK ---
    # Implicit Gate: User must verify manifest via UI, which creates manifest_locked.json
    # or approves everything in manifest.json.
    # We check for manifest_locked.json. If it doesn't exist, we fallback to manifest.json ONLY if 0 pending.
    
    input_manifest = manifest_locked
    if not input_manifest.exists():
        if check_manifest_status(work_path) == "approved":
             # Auto-lock logic could go here, or just use manifest.json
             # For strictness, let's warn.
             # But strictly, the UI "Lock" button creates manifest_locked.json
             # If it's missing, we should probably stop or use manifest.json if valid.
             # Let's use manifest.json if valid.
             logger.info("Manifest locked not found, using approved manifest.json")
             input_manifest = compass_out
        else:
             print("[PAUSE:REVIEWS_PENDING] Waiting for Manifest Lock.")
             sys.exit(0)

    # --- STAGE 3: EXCAVATOR ---
    if not args.start_from_stage or args.start_from_stage in ["compass", "excavator"]:
        print("[STAGE:excavator] Starting Extraction...")
        cmd = [
            sys.executable, "src/excavator.py",
            str(input_manifest),
            "-o", str(excavator_out)
        ]
        if not run_command(cmd, project_root):
            sys.exit(1)

    # --- STAGE 4: ARCHEOLOGIST ---
    if not args.start_from_stage or args.start_from_stage in ["compass", "excavator", "archeologist"]:
        print("[STAGE:archeologist] Starting Classification...")
        cmd = [
            sys.executable, "src/archeologist.py",
            str(excavator_out),
            "-o", str(archeologist_out)
        ]
        # Archeologist returns Exit 10 for "Other Trap"
        try:
            subprocess.run(
                cmd, 
                cwd=project_root, 
                check=True,
                stdout=sys.stdout,
                stderr=sys.stderr
            )
        except subprocess.CalledProcessError as e:
            if e.returncode == 10:
                print("[PAUSE:TAXONOMY_REVIEW] Taxonomy cleanup required (Exit 10).")
                sys.exit(10)
            else:
                logger.error(f"Archeologist failed with code {e.returncode}")
                sys.exit(1)

    # --- STAGE 5: CURATOR ---
    if not args.start_from_stage or args.start_from_stage in ["compass", "excavator", "archeologist", "curator"]:
        print("[STAGE:curator] Starting Curation...")
        cmd = [
            sys.executable, "src/curator.py",
            str(archeologist_out),
            "-o", str(curator_out)
        ]
        if not run_command(cmd, project_root):
            sys.exit(1)

    # --- STAGE 6: ARCHIVIST ---
    if not args.start_from_stage or args.start_from_stage in ["compass", "excavator", "archeologist", "curator", "archivist"]:
        print("[STAGE:archivist] Starting Archival...")
        cmd = [
            sys.executable, "src/archivist.py",
            str(curator_out),
            "-o", str(archivist_out)
        ]
        if not run_command(cmd, project_root):
            sys.exit(1)

    print("Pipeline completed successfully.")

if __name__ == "__main__":
    main()
