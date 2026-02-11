import yaml
from pathlib import Path

config_path = Path("/home/ddavids/.dib_work/config.yaml")
if not config_path.exists():
    print(f"Error: {config_path} not found")
    exit(1)

with open(config_path, "r") as f:
    config = yaml.safe_load(f)

# Add aggressive exclusions to prevent noise
exclusions = config.get("source", {}).get("exclude_directories", [])
extra = [
    "WordSoup", "doesn't_work", "doesnt_work", 
    "HaiberDyn", "HaiberDyn-Authority",
    ".git", ".git-history", "venv", ".venv", "polaris_venv",
    "__pycache__", ".pytest_cache", "node_modules", "dist", "build"
]
for d in extra:
    if d not in exclusions:
        exclusions.append(d)
        print(f"Added exclusion: {d}")
config["source"]["exclude_directories"] = exclusions

# Trim keywords to original 71
if "keywords" in config:
    original_count = len(config["keywords"])
    if original_count > 71:
        config["keywords"] = config["keywords"][:71]
        print(f"Trimmed keywords from {original_count} to 71")

# Save back
with open(config_path, "w") as f:
    yaml.dump(config, f, default_flow_style=False, sort_keys=False)

print("Configuration updated successfully")
