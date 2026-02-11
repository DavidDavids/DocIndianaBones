
import logging
import sys
from pathlib import Path
from src.config import PipelineConfig
from src.archivist import Archivist

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('/work/pipeline_pass2.log')
    ]
)
logger = logging.getLogger(__name__)

def main():
    logger.info("Starting specialized Pass 2 (Reordering) run...")
    
    # Load config
    config_path = Path("config.yaml")
    
    # Use PipelineConfig factory which handles env vars + config.yaml
    config = PipelineConfig.from_env()
    
    # Define paths (align with main.py defaults)
    work_path = Path("/work")
    curator_dir = work_path / "4_curator"
    archive_dir = work_path / "5_archive"
    
    # Initialize Archivist
    archivist = Archivist(
        input_dir=curator_dir,
        output_dir=archive_dir,
        dedup_config=config.deduplication,
        ollama_config=config.ollama,
        throttle=config.throttle
    )
    
    # Run ONLY Pass 2
    # This skips separate/dedup and goes straight to reordering/smoothing
    # using the working files that were already deduped.
    logger.info("Invoking archivist.run(resume_pass='pass2')")
    summary = archivist.run(resume_pass="pass2")
    
    logger.info("Pass 2 complete!")
    logger.info(f"Summary: {summary}")

if __name__ == "__main__":
    main()
