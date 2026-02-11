
import json
import logging
from pathlib import Path
from src.curator import Curator
from src.models import Block

# Configuration
BLOCKS_FILE = Path("/home/ddavids/.dib_work/3_archeologist/classified_blocks.json")
OUTPUT_DIR = Path("curated_clean")
LOG_FILE = "regeneration.log"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def is_pollution(source_path: str) -> bool:
    """
    Determine if a source file is 'pollution' (ghost/artifact).
    
    Criteria:
    - ANY file with '_shard_' in the name (processing artifacts)
    - ANY file with 'CONSOLIDATION_CATEGORIES' in the name (consolidation artifacts)
    - ANY file with 'DOCUMENTATION_CONSOLIDATION_MASTER' in the name
    - Files from Old_Sources with CONSOLIDATION in name
    """
    p = Path(source_path)
    name = p.stem.upper()
    
    # Filter ALL shard files (these are processing artifacts, not source)
    if "_SHARD_" in name:
        return True
        
    # Filter specific consolidation artifacts
    if "CONSOLIDATION_CATEGORIES" in name:
        return True
        
    if "DOCUMENTATION_CONSOLIDATION_MASTER" in name:
        return True
        
    # Filter consolidation files from Old_Sources
    if ("Old_Sources" in source_path or "post_review_waste" in source_path):
        if "CONSOLIDATION" in name:
            return True
        
    return False

def main():
    logger.info("Starting Content Regeneration...")
    
    # 1. Load Blocks (JSON List)
    logger.info(f"Loading blocks from {BLOCKS_FILE}")
    try:
        with open(BLOCKS_FILE, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
            
        # Parse into Block objects
        all_blocks = [Block.from_dict(b) for b in raw_data]
        logger.info(f"Loaded {len(all_blocks)} total blocks.")
        
    except Exception as e:
        logger.error(f"Failed to load blocks: {e}")
        return

    # 2. Filter Blocks
    clean_blocks = []
    pollution_count = 0
    
    for block in all_blocks:
        if is_pollution(block.source_file):
            pollution_count += 1
            # logger.debug(f"Skipping pollution: {block.source_file}")
            continue
        clean_blocks.append(block)
        
    logger.info(f"Filtering Complete.")
    logger.info(f"  Polluted Blocks Removed: {pollution_count}")
    logger.info(f"  Clean Blocks Remaining: {len(clean_blocks)}")
    
    # 3. Run Curator
    # The Curator class calculates file IDs internally based on order.
    # We just pass the clean list.
    
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    curator = Curator(output_dir=OUTPUT_DIR)
    
    logger.info(f"Running Curator (Collision Fix Active)...")
    logger.info(f"Output Directory: {OUTPUT_DIR.absolute()}")
    
    curator.write_all(clean_blocks)
    summary = curator.finalize()
    
    logger.info("Regeneration Complete.")
    logger.info(f"  Blocks Written: {summary['blocks_written']}")
    logger.info(f"  Files Created: {summary['files_created']}")
    logger.info(f"  Duplicate/Collisions Avoided: GUARANTEED (by FileID prefix)")

if __name__ == "__main__":
    main()
