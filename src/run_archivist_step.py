
import argparse
import sys
import logging
from pathlib import Path
from src.config import PipelineConfig
from src.archivist import Archivist

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('/work/archivist_step.log')
    ]
)
logger = logging.getLogger(__name__)

def main():
    parser = argparse.ArgumentParser(description="Run specific Archivist stage")
    parser.add_argument("--step", required=True, choices=["separate", "dedup", "reorder"],
                      help="Step to execute: separate (Curator->Work), dedup (Work->Dedup), reorder (Dedup->Final)")
    args = parser.parse_args()

    # Load config
    config = PipelineConfig.from_env()
    
    # Paths
    work_path = Path("/work")
    curator_dir = work_path / "4_curator"
    archive_dir = work_path / "5_archive"
    
    # Initialize Archivist
    logger.info(f"Initializing Archivist for step: {args.step}")
    archivist = Archivist(
        input_dir=curator_dir,
        output_dir=archive_dir,
        dedup_config=config.deduplication,
        ollama_config=config.ollama,
        throttle=config.throttle
    )
    
    if args.step == "separate":
        logger.info("=== STEP 1: SEPARATION ===")
        archivist.pass1_separate()
        logger.info("Separation complete. Check 5_archive/working/ for .jsonl files.")
        
    elif args.step == "dedup":
        logger.info("=== STEP 2: DEDUPLICATION ===")
        # Run dedup on existing working files
        result = archivist.pass1b_deduplicate({})
        
        # Check queue status
        queue_count = archivist._queued_for_review
        if queue_count > 0:
            logger.warning(f"Deduplication paused: {queue_count} items queued for review.")
            logger.warning("Please resolve items in UI before proceeding to reorder.")
            sys.exit(1) # Signal that we are not 'clean' yet
        else:
            logger.info("Deduplication complete! All files clean.")
            
    elif args.step == "reorder":
        logger.info("=== STEP 3: REORDERING ===")
        # Run reordering on existing working files
        archivist.pass2_reorder({})
        logger.info("Reordering complete. Check 5_archive/output/ for final artifacts.")

if __name__ == "__main__":
    main()
