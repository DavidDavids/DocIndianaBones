
import re
from pathlib import Path
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

def repair_separators():
    """
    Repair ambiguous separators in curated files.
    
    Problem: Curator used '\n---\n\n' which matched markdown horizontal rules.
    Fix: Replace valid block separators with '\n\n<!-- BLOCK_SEPARATOR -->\n\n'.
    
    Heuristic: A valid separator is followed by:
    1. A header: `# ...`
    2. Tags: `> **TAGS**:`
    """
    work_dir = Path('/work/4_curator')
    if not work_dir.exists():
        work_dir = Path('output/4_curator') # Fallback for local testing
        
    files = list(work_dir.glob('*.curated.md'))
    logging.info(f"Found {len(files)} files to repair.")
    
    repaired_count = 0
    total_separators = 0
    
    # Regex to find "---\n\n" followed by Header or Metadata
    # Capture the lookahead to put it back
    pattern = re.compile(r'\n---\n\n(?=(#\s|> \*\*TAGS\*\*))')
    
    new_separator = '\n\n<!-- BLOCK_SEPARATOR -->\n\n'
    
    for file_path in files:
        content = file_path.read_text(encoding='utf-8')
        
        # Count existing
        matches = len(pattern.findall(content))
        total_separators += matches
        
        if matches > 0:
            # Replace
            new_content = pattern.sub(new_separator, content)
            file_path.write_text(new_content, encoding='utf-8')
            repaired_count += 1
            
    logging.info(f"Repair complete.")
    logging.info(f"Files repaired: {repaired_count}")
    logging.info(f"Separators replaced: {total_separators}")

if __name__ == '__main__':
    repair_separators()
