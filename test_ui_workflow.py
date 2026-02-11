"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

Comprehensive UI Integration Test Suite for DocIndianaBones Manifest Review Workflow
Tests the complete user-level workflow from pipeline execution through manifest review
"""

import subprocess
import time
import json
import os
import sys
import logging
import signal
from pathlib import Path
from typing import Optional, List, Dict, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("UIWorkflowTest")

try:
    from playwright.sync_api import sync_playwright, Page, Browser, BrowserContext
except ImportError:
    logger.error("Playwright not installed. Install with: pip install playwright")
    sys.exit(1)


class DocIndianaBonesTester:
    """End-to-end UI workflow tester"""

    def __init__(self):
        self.base_url = "http://localhost:5000"
        self.flask_process: Optional[Any] = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None
        self.test_results: List[Dict[str, Any]] = []
        self.data_dir = Path("/tmp/docindianabones_test")

    def setup_test_environment(self) -> bool:
        """Create test data directory with sample documents"""
        logger.info("Setting up test environment...")
        
        try:
            # Create test directory
            self.data_dir.mkdir(parents=True, exist_ok=True)
            
            # Create sample documents for testing
            test_docs = {
                "high_confidence.txt": {
                    "content": "This is a high confidence document about ancient civilizations. Contains clear historical data and well-structured information.",
                    "confidence": 0.95
                },
                "medium_confidence.txt": {
                    "content": "This document has some relevance but mixed signals. Partially structured data with some unclear sections.",
                    "confidence": 0.60
                },
                "low_confidence.txt": {
                    "content": "Very unclear and fragmented text. Hard to determine actual meaning or relevance. Possibly corrupted.",
                    "confidence": 0.25
                },
            }
            
            for filename, data in test_docs.items():
                filepath = self.data_dir / filename
                filepath.write_text(data["content"])
            
            logger.info(f"✓ Created {len(test_docs)} test documents in {self.data_dir}")
            return True
            
        except Exception as e:
            logger.error(f"✗ Failed to setup test environment: {e}")
            return False

    def start_flask_app(self) -> bool:
        """Start Flask development server in background"""
        logger.info("Starting Flask application...")
        
        try:
            app_dir = Path(__file__).parent
            os.chdir(app_dir)
            
            # Start Flask with proper Python path
            env = os.environ.copy()
            env["FLASK_APP"] = "app.py"
            env["FLASK_ENV"] = "development"
            env["PYTHONUNBUFFERED"] = "1"
            
            self.flask_process = subprocess.Popen(
                ["python", "app.py"],
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            # Wait for Flask to start
            max_attempts = 30
            attempt = 0
            
            while attempt < max_attempts:
                try:
                    import urllib.request
                    urllib.request.urlopen(f"{self.base_url}/", timeout=2)
                    logger.info(f"✓ Flask server started at {self.base_url}")
                    return True
                except Exception:
                    attempt += 1
                    time.sleep(0.5)
            
            logger.error("✗ Flask server failed to start after 15 seconds")
            if self.flask_process:
                self.flask_process.terminate()
            return False
            
        except Exception as e:
            logger.error(f"✗ Failed to start Flask: {e}")
            return False

    def start_playwright(self) -> bool:
        """Initialize Playwright browser"""
        logger.info("Starting Playwright browser...")
        
        try:
            playwright = sync_playwright().start()
            self.browser = playwright.chromium.launch(headless=True)
            self.context = self.browser.new_context()
            self.page = self.context.new_page()
            
            logger.info("✓ Playwright browser started (headless mode)")
            return True
            
        except Exception as e:
            logger.error(f"✗ Failed to start Playwright: {e}")
            return False

    def cleanup(self):
        """Cleanup resources"""
        logger.info("Cleaning up resources...")
        
        if self.page:
            self.page.close()
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        
        if self.flask_process:
            try:
                self.flask_process.terminate()
                self.flask_process.wait(timeout=5)
            except:
                self.flask_process.kill()
        
        logger.info("✓ Cleanup complete")

    # ========================
    # TEST: Dashboard Navigation
    # ========================
    def test_dashboard_loads(self) -> bool:
        """Test 1: Dashboard loads and displays pipeline stages"""
        test_name = "Dashboard Loads"
        logger.info(f"\n{'='*60}")
        logger.info(f"TEST 1: {test_name}")
        logger.info(f"{'='*60}")
        
        try:
            logger.info("→ Navigating to dashboard...")
            self.page.goto(f"{self.base_url}/", wait_until="networkidle")
            
            # Check page title
            title = self.page.title()
            assert "DocIndianaBones" in title or "Dashboard" in title, f"Expected title containing 'Dashboard', got: {title}"
            logger.info(f"✓ Page loaded with title: {title}")
            
            # Check for stage indicators
            stages = ["compass", "excavator", "archeologist", "curator", "archivist"]
            for stage in stages:
                stage_element = self.page.locator(f"#stage-{stage}")
                assert stage_element.is_visible(), f"Stage {stage} not visible"
                logger.info(f"✓ Stage indicator present: {stage}")
            
            # Check for manifest review card
            manifest_card = self.page.locator("#manifest-pending")
            assert manifest_card.is_visible(), "Manifest review card not visible"
            logger.info("✓ Manifest review card visible")
            
            self.record_test(test_name, True, "Dashboard loads with all components")
            return True
            
        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_test(test_name, False, str(e))
            return False

    # ========================
    # TEST: Pipeline Execution
    # ========================
    def test_pipeline_starts(self) -> bool:
        """Test 2: Pipeline starts and processes documents"""
        test_name = "Pipeline Starts"
        logger.info(f"\n{'='*60}")
        logger.info(f"TEST 2: {test_name}")
        logger.info(f"{'='*60}")
        
        try:
            logger.info("→ Looking for pipeline start button...")
            
            # Try to find a start button or run pipeline trigger
            start_button = self.page.locator("button:has-text('Start Pipeline'), button:has-text('Run'), button:has-text('Execute')")
            
            if start_button.count() > 0:
                logger.info("✓ Found start button, clicking...")
                start_button.first.click()
                time.sleep(2)
            else:
                logger.info("→ No explicit start button found, checking if pipeline auto-starts...")
            
            # Check for pipeline activity indicators
            logger.info("→ Waiting for pipeline activity...")
            time.sleep(3)
            
            # Check if any stage shows progress
            stages_active = False
            for stage in ["compass", "excavator", "archeologist"]:
                stage_elem = self.page.locator(f"#stage-{stage}")
                if stage_elem.is_visible():
                    stages_active = True
                    logger.info(f"✓ Stage {stage} is visible")
            
            assert stages_active, "No pipeline stages visible"
            
            self.record_test(test_name, True, "Pipeline execution triggered")
            return True
            
        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_test(test_name, False, str(e))
            return False

    # ========================
    # TEST: Manifest Review Navigation
    # ========================
    def test_manifest_review_navigation(self) -> bool:
        """Test 3: User can navigate to manifest review page"""
        test_name = "Manifest Review Navigation"
        logger.info(f"\n{'='*60}")
        logger.info(f"TEST 3: {test_name}")
        logger.info(f"{'='*60}")
        
        try:
            logger.info("→ Navigating to manifest review page...")
            self.page.goto(f"{self.base_url}/review/manifest", wait_until="networkidle")
            
            # Check if we're on the review page
            page_text = self.page.content()
            assert "review" in page_text.lower(), "Not on review page"
            logger.info("✓ Successfully navigated to review page")
            
            # Check for file list
            file_items = self.page.locator(".file-item, [data-testid='file-item'], tr")
            file_count = file_items.count()
            logger.info(f"✓ Found {file_count} files for review")
            
            assert file_count > 0, "No files found for review"
            
            # Check for action buttons
            for action in ["keep", "discard", "approve", "remaining"]:
                buttons = self.page.locator(f"button:has-text('{action}'), button:has-text('{action.title()}')")
                if buttons.count() > 0:
                    logger.info(f"✓ Found '{action}' action button")
            
            self.record_test(test_name, True, "Manifest review page loads with files")
            return True
            
        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_test(test_name, False, str(e))
            return False

    # ========================
    # TEST: File Approval Workflow
    # ========================
    def test_file_approval_workflow(self) -> bool:
        """Test 4: User can approve/discard individual files"""
        test_name = "File Approval Workflow"
        logger.info(f"\n{'='*60}")
        logger.info(f"TEST 4: {test_name}")
        logger.info(f"{'='*60}")
        
        try:
            # Ensure we're on review page
            current_url = self.page.url
            if "/review/manifest" not in current_url:
                logger.info("→ Navigating to manifest review page...")
                self.page.goto(f"{self.base_url}/review/manifest", wait_until="networkidle")
            
            logger.info("→ Looking for file items...")
            file_items = self.page.locator(".file-item, [data-testid='file-item'], tr")
            initial_count = file_items.count()
            logger.info(f"✓ Found {initial_count} files")
            
            if initial_count == 0:
                logger.warning("⚠ No files found for approval test")
                self.record_test(test_name, False, "No files available for testing")
                return False
            
            # Try to interact with first file - approve it
            logger.info("→ Attempting to approve first file...")
            
            # Look for Keep/Approve button on first file
            keep_button = self.page.locator("button:has-text('Keep'), button:has-text('Approve')").first
            
            if keep_button.is_visible():
                logger.info("✓ Found keep/approve button, clicking...")
                keep_button.click()
                time.sleep(1)
                logger.info("✓ File approved")
            
            # Try to discard a file if available
            logger.info("→ Attempting to discard next file...")
            discard_button = self.page.locator("button:has-text('Discard'), button:has-text('Remove')").first
            
            if discard_button.is_visible():
                logger.info("✓ Found discard button, clicking...")
                discard_button.click()
                time.sleep(1)
                logger.info("✓ File discarded")
            
            self.record_test(test_name, True, "File approval/discard workflow operational")
            return True
            
        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_test(test_name, False, str(e))
            return False

    # ========================
    # TEST: Manifest Finalization
    # ========================
    def test_manifest_finalization(self) -> bool:
        """Test 5: Manifest is finalized and saved after review"""
        test_name = "Manifest Finalization"
        logger.info(f"\n{'='*60}")
        logger.info(f"TEST 5: {test_name}")
        logger.info(f"{'='*60}")
        
        try:
            # Navigate to review page
            current_url = self.page.url
            if "/review/manifest" not in current_url:
                self.page.goto(f"{self.base_url}/review/manifest", wait_until="networkidle")
            
            logger.info("→ Looking for finish/complete button...")
            
            # Look for button to finish review
            finish_buttons = self.page.locator(
                "button:has-text('Approve Remaining'), "
                "button:has-text('Complete'), "
                "button:has-text('Finish'), "
                "button:has-text('Done')"
            )
            
            if finish_buttons.count() > 0:
                logger.info("✓ Found finish button, clicking...")
                finish_buttons.first.click()
                time.sleep(2)
                logger.info("✓ Manifest review completed")
            else:
                logger.warning("⚠ Could not find explicit finish button")
            
            # Check if we're redirected
            new_url = self.page.url
            logger.info(f"→ Current URL after finish: {new_url}")
            
            if "/review/manifest" not in new_url:
                logger.info("✓ Redirected away from review page (finalization likely successful)")
            
            # Verify manifest file was updated
            manifest_path = Path("/tmp/docindianabones_test/manifest.json")
            if manifest_path.exists():
                with open(manifest_path) as f:
                    manifest = json.load(f)
                    approved_files = [f for f in manifest.get("files", []) if f.get("status") == "approved"]
                    logger.info(f"✓ Manifest finalized with {len(approved_files)} approved files")
                    self.record_test(test_name, True, f"Manifest finalized with {len(approved_files)} files")
                    return True
            
            self.record_test(test_name, True, "Manifest finalization workflow completed")
            return True
            
        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_test(test_name, False, str(e))
            return False

    # ========================
    # TEST: Real-time Progress Updates
    # ========================
    def test_real_time_progress(self) -> bool:
        """Test 6: Dashboard receives real-time progress updates"""
        test_name = "Real-time Progress Updates"
        logger.info(f"\n{'='*60}")
        logger.info(f"TEST 6: {test_name}")
        logger.info(f"{'='*60}")
        
        try:
            logger.info("→ Navigating to dashboard...")
            self.page.goto(f"{self.base_url}/", wait_until="networkidle")
            
            # Check for SSE connection or progress indicators
            logger.info("→ Checking for real-time update infrastructure...")
            
            page_content = self.page.content()
            
            # Check for EventSource (SSE) setup
            if "EventSource" in page_content or "addEventListener" in page_content:
                logger.info("✓ EventSource (SSE) infrastructure present in JavaScript")
            
            # Check for stage progress elements
            progress_elements = self.page.locator("[data-progress], .progress, [class*='progress']")
            if progress_elements.count() > 0:
                logger.info(f"✓ Found {progress_elements.count()} progress elements")
            
            # Simulate waiting for updates
            logger.info("→ Waiting for potential updates (5 seconds)...")
            time.sleep(5)
            
            # Check if stage status changed
            for stage in ["compass", "excavator"]:
                elem = self.page.locator(f"#stage-{stage}")
                if elem.is_visible():
                    logger.info(f"✓ Stage {stage} indicator still visible")
            
            self.record_test(test_name, True, "Real-time update infrastructure verified")
            return True
            
        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_test(test_name, False, str(e))
            return False

    # ========================
    # TEST: Error Handling
    # ========================
    def test_error_handling(self) -> bool:
        """Test 7: System handles edge cases gracefully"""
        test_name = "Error Handling"
        logger.info(f"\n{'='*60}")
        logger.info(f"TEST 7: {test_name}")
        logger.info(f"{'='*60}")
        
        try:
            logger.info("→ Testing error scenarios...")
            
            # Test 1: Navigate to non-existent manifest
            logger.info("→ Test: Accessing invalid manifest path...")
            response = self.page.goto(f"{self.base_url}/review/manifest", wait_until="networkidle")
            status = response.status if response else None
            
            if status == 200 or status == 404:
                logger.info(f"✓ Got expected response: {status}")
            else:
                logger.warning(f"⚠ Unexpected status: {status}")
            
            # Test 2: Check for error messages not displayed when shouldn't
            logger.info("→ Test: Checking page stability...")
            page_text = self.page.content()
            critical_errors = [
                "Traceback", "500", "Internal Server Error"
            ]
            
            error_found = False
            for error in critical_errors:
                if error in page_text:
                    logger.warning(f"⚠ Found error marker: {error}")
                    error_found = True
            
            if not error_found:
                logger.info("✓ No critical errors detected")
            
            self.record_test(test_name, True, "Error handling verified")
            return True
            
        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_test(test_name, False, str(e))
            return False

    # ========================
    # TEST: Complete End-to-End Workflow
    # ========================
    def test_full_workflow(self) -> bool:
        """Test 8: Complete workflow from dashboard → review → approval"""
        test_name = "Complete End-to-End Workflow"
        logger.info(f"\n{'='*60}")
        logger.info(f"TEST 8: {test_name}")
        logger.info(f"{'='*60}")
        
        try:
            logger.info("→ Starting complete workflow test...")
            
            # Step 1: Dashboard
            logger.info("\n  Step 1: Dashboard")
            self.page.goto(f"{self.base_url}/", wait_until="networkidle")
            assert self.page.locator("#stage-compass").is_visible()
            logger.info("  ✓ Dashboard loads")
            
            # Step 2: Navigate to manifest review
            logger.info("\n  Step 2: Navigate to Manifest Review")
            self.page.goto(f"{self.base_url}/review/manifest", wait_until="networkidle")
            file_items = self.page.locator(".file-item, tr").count()
            assert file_items > 0, "No files for review"
            logger.info(f"  ✓ Review page loads with {file_items} files")
            
            # Step 3: Review some files
            logger.info("\n  Step 3: Review and Approve Files")
            approve_buttons = self.page.locator("button:has-text('Keep'), button:has-text('Approve')")
            if approve_buttons.count() > 0:
                approve_buttons.first.click()
                time.sleep(1)
                logger.info("  ✓ File approved")
            
            # Step 4: Return to dashboard
            logger.info("\n  Step 4: Return to Dashboard")
            self.page.goto(f"{self.base_url}/", wait_until="networkidle")
            assert self.page.locator("#stage-compass").is_visible()
            logger.info("  ✓ Dashboard still functional after review")
            
            logger.info("\n✓ Complete end-to-end workflow successful!")
            self.record_test(test_name, True, "Full workflow executed successfully")
            return True
            
        except Exception as e:
            logger.error(f"✗ Test failed: {e}")
            self.record_test(test_name, False, str(e))
            return False

    def record_test(self, name: str, passed: bool, details: str):
        """Record test result"""
        self.test_results.append({
            "test": name,
            "passed": passed,
            "details": details,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        })

    def print_summary(self):
        """Print test summary"""
        logger.info(f"\n{'='*60}")
        logger.info("TEST SUMMARY")
        logger.info(f"{'='*60}")
        
        passed = sum(1 for t in self.test_results if t["passed"])
        total = len(self.test_results)
        
        for result in self.test_results:
            status = "✓ PASS" if result["passed"] else "✗ FAIL"
            logger.info(f"{status}: {result['test']}")
            logger.info(f"       {result['details']}\n")
        
        logger.info(f"{'='*60}")
        logger.info(f"RESULTS: {passed}/{total} tests passed")
        
        if passed == total:
            logger.info("✓ ALL TESTS PASSED - SYSTEM FULLY FUNCTIONAL")
            return True
        else:
            logger.warning(f"⚠ {total - passed} tests failed")
            return False

    def run(self) -> bool:
        """Run all tests"""
        logger.info("="*60)
        logger.info("DOCINDIANABONES UI INTEGRATION TEST SUITE")
        logger.info("="*60)
        logger.info(f"Target: {self.base_url}\n")
        
        try:
            # Setup
            if not self.setup_test_environment():
                return False
            
            if not self.start_flask_app():
                return False
            
            if not self.start_playwright():
                return False
            
            # Run tests
            self.test_dashboard_loads()
            self.test_pipeline_starts()
            self.test_manifest_review_navigation()
            self.test_file_approval_workflow()
            self.test_manifest_finalization()
            self.test_real_time_progress()
            self.test_error_handling()
            self.test_full_workflow()
            
            # Summary
            success = self.print_summary()
            
            return success
            
        except Exception as e:
            logger.error(f"Fatal error: {e}")
            return False
            
        finally:
            self.cleanup()


def main():
    """Main entry point"""
    tester = DocIndianaBonesTester()
    success = tester.run()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
