
import json
import os
from pathlib import Path

# Path to the work directory inside the container is /work (or configured path)
# But I am running this from the repo root to be copied in or run via volume.
# Let's try to find where the python script should look.
# If running inside container: /home/ddavids/.dib_work/output/pipeline_checkpoint.json ?
# Wait, main.py uses self.work_dir / checkpoints.

def force_checkpoint():
    """
    Force the pipeline checkpoint to indicate 'curator' is complete.
    This ensures the next run starts at 'archivist'.
    """
    # Helper to create/update the checkpoint file
    # We'll target the standard location.
    
    checkpoint_data = {
        "last_completed_stage": "curator",
        "timestamp": "2026-01-17T05:00:00"
    }
    
    print(f"Generating checkpoint data: {checkpoint_data}")
    
    # We will write this to where the container expects it.
    # Based on logs: Loaded checkpoint: last completed = compass
    # So it is reading it.
    
    # We'll output the JSON string so the user can see it,
    # and try to write it to 'pipeline_checkpoint.json' in current dir
    # so we can copy it to the right place.
    
    with open("forced_checkpoint.json", "w") as f:
        json.dump(checkpoint_data, f, indent=2)
        
    print("Created 'forced_checkpoint.json'. Copy this to your workdir's output folder.")

if __name__ == "__main__":
    force_checkpoint()
