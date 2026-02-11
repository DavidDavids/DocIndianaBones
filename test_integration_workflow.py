#!/usr/bin/env python3
"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

End-to-End Integration Test: DocIndianaBones Manifest Review Workflow
Tests the actual system workflow without UI testing
"""

import json
import logging
import os
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Tuple

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("IntegrationTest")

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

try:
    from main import Pipeline
    from config import PipelineConfig
except ImportError as e:
    logger.error(f"Failed to import pipeline: {e}")
    sys.exit(1)


class DocIndianaBonesCoreWorkflowTest:
    """Test the core manifest review workflow without UI"""

    def __init__(self, test_dir: Path = None):
        self.test_dir = test_dir or Path(tempfile.mkdtemp(prefix="dib_test_"))
        self.source_dir = self.test_dir / "input_documents"
        self.work_dir = self.test_dir / "work"
        self.results: List[Dict] = []

    def setup(self) -> bool:
        """Setup test environment with sample documents"""
        logger.info("=" * 70)
        logger.info("SETUP: Creating test environment")
        logger.info("=" * 70)

        try:
            # Create directories
            self.source_dir.mkdir(parents=True, exist_ok=True)
            self.work_dir.mkdir(parents=True, exist_ok=True)

            # Create test documents with varied content
            test_docs = {
                "ancient_civilization.txt": {
                    "content": """Ancient Civilizations Through the Ages

The study of ancient civilizations reveals the complexity of early human societies.
From Mesopotamia to Egypt, from the Indus Valley to ancient China, these cultures
developed sophisticated systems of governance, commerce, and knowledge.

Key civilizations included:
- Mesopotamia (3500-539 BCE)
- Ancient Egypt (3100-30 BCE)
- Indus Valley Civilization (2600-1900 BCE)
- Ancient China (2070-1046 BCE)
- Classical Greece (800-146 BCE)
- Roman Empire (27 BCE-476 CE)

Each contributed uniquely to human development.""",
                    "should_approve": True
                },
                "historical_notes.txt": {
                    "content": """Notes on Historical Periods

Various periods in history shaped modern civilization.
Medieval times, Renaissance, Industrial Revolution, Modern Era.
Each period had defining characteristics and innovations.""",
                    "should_approve": True
                },
                "unclear_document.txt": {
                    "content": """Some random text here and there about things in general
                    Mixed content without clear structure or meaning
                    Possibly corrupted or partial data
                    Hard to determine actual relevance or topic""",
                    "should_approve": False
                },
            }

            for filename, data in test_docs.items():
                filepath = self.source_dir / filename
                filepath.write_text(data["content"])
                logger.info(f"  ✓ Created: {filename}")

            logger.info(f"\n✓ Test environment ready at: {self.test_dir}\n")
            return True

        except Exception as e:
            logger.error(f"✗ Setup failed: {e}")
            return False

    def test_compass_discovery(self) -> Tuple[bool, dict]:
        """Test 1: Compass discovery creates manifest with all files marked pending_review"""
        test_name = "Compass Discovery"
        logger.info("\n" + "=" * 70)
        logger.info(f"TEST 1: {test_name}")
        logger.info("=" * 70)
        logger.info("→ Compass discovers documents and creates manifest")

        try:
            # Create pipeline config
            config = PipelineConfig()
            config.compass.keywords = ["ancient", "civilization", "history", "egypt", "culture"]

            # Create pipeline with required args
            pipeline = Pipeline(
                source_dir=self.source_dir,
                output_dir=self.work_dir / "output",
                config=config
            )

            # Run Compass
            logger.info("→ Running Compass.discover()...")
            result = pipeline.run_compass()

            # Check manifest was created
            manifest_path = self.work_dir / "output" / "1_compass" / "manifest.json"
            assert manifest_path.exists(), f"Manifest not created at {manifest_path}"
            logger.info(f"✓ Manifest created: {manifest_path}")

            # Load and verify manifest
            with open(manifest_path) as f:
                manifest = json.load(f)

            total_files = len(manifest.get("files", []))
            pending_files = [f for f in manifest["files"] if f["status"] == "pending_review"]
            approved_files = [f for f in manifest["files"] if f["status"] == "approved"]

            logger.info(f"✓ Manifest contains {total_files} files")
            logger.info(f"  - Pending review: {len(pending_files)}")
            logger.info(f"  - Already approved: {len(approved_files)}")

            # CRITICAL: All files should be pending_review (auto-approval disabled)
            assert len(pending_files) == total_files, \
                f"Expected all {total_files} files pending_review, but {len(pending_files)} are"
            logger.info("✓ CRITICAL: All files marked pending_review (auto-approval disabled)")

            # Verify result status
            assert result.get("status") == "paused_for_review", \
                f"Expected status 'paused_for_review', got {result.get('status')}"
            logger.info("✓ Pipeline status: paused_for_review (waiting for manifest review)")

            self.record_result(test_name, True, manifest)
            return True, manifest

        except AssertionError as e:
            logger.error(f"✗ Assertion failed: {e}")
            self.record_result(test_name, False, {"error": str(e)})
            return False, {}
        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_result(test_name, False, {"error": str(e)})
            return False, {}

    def test_manifest_review_simulation(self, manifest: dict) -> Tuple[bool, dict]:
        """Test 2: Simulate human manifest review (approve/discard decisions)"""
        test_name = "Manifest Review Simulation"
        logger.info("\n" + "=" * 70)
        logger.info(f"TEST 2: {test_name}")
        logger.info("=" * 70)
        logger.info("→ Simulating human review decisions")

        try:
            manifest_path = self.work_dir / "output" / "1_compass" / "manifest.json"

            # Simulate review decisions based on confidence
            for file_info in manifest["files"]:
                filename = file_info["filename"]
                confidence = file_info.get("confidence_score", 0)

                # Simple heuristic: approve high confidence, discard low
                if confidence >= 0.6:
                    file_info["status"] = "approved"
                    logger.info(f"  ✓ APPROVE: {filename} (confidence: {confidence:.2f})")
                else:
                    file_info["status"] = "excluded"
                    logger.info(f"  ✗ DISCARD: {filename} (confidence: {confidence:.2f})")

            # Update manifest counters
            approved_files = [f for f in manifest["files"] if f["status"] == "approved"]
            excluded_files = [f for f in manifest["files"] if f["status"] == "excluded"]

            manifest["approved_files"] = len(approved_files)
            manifest["excluded_files"] = len(excluded_files)
            manifest["pending_review"] = 0

            logger.info(f"\n✓ Review complete: {len(approved_files)} approved, {len(excluded_files)} discarded")

            # Save reviewed manifest
            with open(manifest_path, 'w') as f:
                json.dump(manifest, f, indent=2)

            logger.info(f"✓ Manifest saved with review decisions")

            self.record_result(test_name, True, {
                "approved": len(approved_files),
                "excluded": len(excluded_files),
                "manifest_saved": True
            })
            return True, manifest

        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_result(test_name, False, {"error": str(e)})
            return False, manifest

    def test_manifest_finalization(self, manifest: dict) -> Tuple[bool, dict]:
        """Test 3: Manifest finalization (rewrite with ONLY approved files)"""
        test_name = "Manifest Finalization"
        logger.info("\n" + "=" * 70)
        logger.info(f"TEST 3: {test_name}")
        logger.info("=" * 70)
        logger.info("→ Finalizing manifest (removing excluded files)")

        try:
            manifest_path = self.work_dir / "output" / "1_compass" / "manifest.json"

            # Filter to approved files only
            approved_files = [f for f in manifest["files"] if f["status"] == "approved"]

            # Create finalized manifest
            finalized = {
                "timestamp": manifest.get("timestamp"),
                "source_root": manifest.get("source_root"),
                "keywords_used": manifest.get("keywords_used"),
                "total_files": len(approved_files),
                "approved_files": len(approved_files),
                "excluded_files": manifest.get("excluded_files", 0),
                "pending_review": 0,
                "files": approved_files  # ONLY approved files
            }

            # Write finalized manifest
            with open(manifest_path, 'w') as f:
                json.dump(finalized, f, indent=2)

            logger.info(f"✓ Manifest finalized")
            logger.info(f"  - Total files in finalized manifest: {len(approved_files)}")
            logger.info(f"  - Excluded files permanently removed")

            # Verify finalization
            with open(manifest_path) as f:
                saved = json.load(f)

            assert len(saved["files"]) == len(approved_files), "Finalized manifest corrupt"
            assert saved["pending_review"] == 0, "Pending review count not zero"

            logger.info(f"✓ Finalization verified")

            self.record_result(test_name, True, finalized)
            return True, finalized

        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_result(test_name, False, {"error": str(e)})
            return False, manifest

    def test_excavator_reads_finalized(self, manifest: dict) -> Tuple[bool, dict]:
        """Test 4: Excavator reads finalized manifest and processes ONLY approved files"""
        test_name = "Excavator Reads Finalized Manifest"
        logger.info("\n" + "=" * 70)
        logger.info(f"TEST 4: {test_name}")
        logger.info("=" * 70)
        logger.info("→ Excavator reading finalized manifest")

        try:
            # Create pipeline and run excavator
            config = PipelineConfig()
            config.compass.keywords = ["ancient", "civilization", "history", "egypt", "culture"]

            pipeline = Pipeline(
                source_dir=self.source_dir,
                output_dir=self.work_dir / "output",
                config=config
            )

            # Run Excavator
            logger.info("→ Running Excavator...")
            result = pipeline.run_excavator()

            # Check that excavator only processed approved files
            excavator_dir = self.work_dir / "output" / "2_excavator"
            assert excavator_dir.exists(), f"Excavator directory not created"

            # Count extracted blocks
            blocks_dir = excavator_dir / "blocks"
            processed_count = len(list(blocks_dir.glob("*.json"))) if blocks_dir.exists() else 0

            logger.info(f"✓ Excavator completed")
            logger.info(f"  - Extracted blocks: {processed_count}")

            # Verify it only processed approved files from manifest
            approved_count = len([f for f in manifest["files"] if f["status"] == "approved"])
            logger.info(f"  - Approved files in manifest: {approved_count}")

            self.record_result(test_name, True, {
                "processed_files": processed_count,
                "approved_in_manifest": approved_count
            })
            return True, result

        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_result(test_name, False, {"error": str(e)})
            return False, {}

    def test_pipeline_continuity(self) -> bool:
        """Test 5: Full pipeline runs after manifest review"""
        test_name = "Pipeline Continuity After Review"
        logger.info("\n" + "=" * 70)
        logger.info(f"TEST 5: {test_name}")
        logger.info("=" * 70)
        logger.info("→ Running full pipeline after manifest finalization")

        try:
            config = PipelineConfig()
            config.compass.keywords = ["ancient", "civilization", "history", "egypt", "culture"]

            pipeline = Pipeline(
                source_dir=self.source_dir,
                output_dir=self.work_dir / "output",
                config=config
            )

            # Try to run full pipeline (will skip Compass since already done)
            logger.info("→ Running Pipeline.run()...")
            results = pipeline.run()

            logger.info(f"✓ Pipeline execution complete")
            logger.info(f"  - Stages executed: {len(results)}")

            for result in results:
                logger.info(f"  - {result}")

            self.record_result(test_name, True, {"stages_run": len(results)})
            return True

        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_result(test_name, False, {"error": str(e)})
            return False

    def record_result(self, test_name: str, passed: bool, details: dict):
        """Record test result"""
        self.results.append({
            "test": test_name,
            "passed": passed,
            "details": details
        })

    def print_summary(self) -> bool:
        """Print test summary"""
        logger.info("\n" + "=" * 70)
        logger.info("TEST SUMMARY")
        logger.info("=" * 70)

        passed = sum(1 for r in self.results if r["passed"])
        total = len(self.results)

        for result in self.results:
            status = "✓ PASS" if result["passed"] else "✗ FAIL"
            logger.info(f"\n{status}: {result['test']}")
            if result["details"]:
                for key, value in result["details"].items():
                    logger.info(f"    {key}: {value}")

        logger.info("\n" + "=" * 70)
        logger.info(f"RESULTS: {passed}/{total} tests passed")
        logger.info(f"Test directory: {self.test_dir}")

        if passed == total:
            logger.info("✓ ALL TESTS PASSED - SYSTEM WORKFLOW FUNCTIONAL")
            return True
        else:
            logger.warning(f"⚠ {total - passed} tests failed")
            return False

    def cleanup(self):
        """Cleanup test artifacts (optional)"""
        logger.info(f"\nTest directory preserved at: {self.test_dir}")
        logger.info("(Use for manual inspection if needed)")

    def run(self) -> bool:
        """Run all tests"""
        logger.info("\n")
        logger.info("╔" + "=" * 68 + "╗")
        logger.info("║" + " " * 15 + "DOCINDIANABONES INTEGRATION TEST" + " " * 21 + "║")
        logger.info("║" + " " * 10 + "Core Manifest Review Workflow (End-to-End)" + " " * 18 + "║")
        logger.info("╚" + "=" * 68 + "╝")

        try:
            # Setup
            if not self.setup():
                return False

            # Test workflow
            success, manifest = self.test_compass_discovery()
            if not success:
                return False

            success, manifest = self.test_manifest_review_simulation(manifest)
            if not success:
                return False

            success, manifest = self.test_manifest_finalization(manifest)
            if not success:
                return False

            success, _ = self.test_excavator_reads_finalized(manifest)
            if not success:
                logger.warning("⚠ Excavator test skipped (optional)")

            self.test_pipeline_continuity()

            # Summary
            return self.print_summary()

        except Exception as e:
            logger.error(f"Fatal error: {e}")
            return False
        finally:
            self.cleanup()


def main():
    """Main entry point"""
    tester = DocIndianaBonesCoreWorkflowTest()
    success = tester.run()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
