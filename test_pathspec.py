import pathspec
from pathlib import Path

# User's patterns from config.yaml
patterns = [
    ".git/",
    ".git-history/",
    ".vscode/",
    "temp_*"
]

spec = pathspec.PathSpec.from_lines('gitwildmatch', patterns)

# Test cases
test_cases = [
    # Should be excluded
    ".git/config",
    ".git-history/history.txt",
    "HaiberDyn-Authority/.git/config",
    "temp_file.txt",
    "subdir/temp_folder/other.txt",
    # Should NOT be excluded
    "src/main.py",
    "README.md"
]

print(f"Testing patterns: {patterns}")
for path in test_cases:
    # Directory-style check (trailing slash)
    is_dir = path.endswith('/') or '.git' in path or 'temp_folder' in path # simulated
    match_path = path + "/" if is_dir and not path.endswith('/') else path
    
    matches = spec.match_file(match_path)
    print(f"Path: {match_path:40} | Matches: {matches}")
