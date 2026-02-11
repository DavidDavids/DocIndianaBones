
import json
import os
from datetime import datetime

checkpoint_path = "/home/ddavids/.dib_work/pipeline_checkpoint.json"
data = {
    "last_completed_stage": "compass",
    "timestamp": datetime.utcnow().isoformat()
}

try:
    with open(checkpoint_path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Successfully created checkpoint at {checkpoint_path}")
except Exception as e:
    print(f"Error creating checkpoint: {e}")
