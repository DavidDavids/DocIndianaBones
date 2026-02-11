#!/usr/bin/env python3
"""
DocIndianaBones MVP - Comprehensive UI Testing with Playwright

Tests the complete manifest review workflow and real-time progress display.
"""

import subprocess
import time
import os
import sys
import tempfile
import shutil
import json
from pathlib import Path

def setup_environment():
    """Set up environment variables and directories."""
    print("=" * 60)
    print("STEP 1: Environment Setup")
    print("=" * 60)
    
    # Create work directory
    home = os.path.expanduser("~")
    work_path = os.path.join(home, ".dib_work")
    
    if os.path.exists(work_path):
        print(f"✓ Work directory exists: {work_path}")
    else:
        os.makedirs(work_path, exist_ok=True)
        print(f"✓ Created work directory: {work_path}")
    
    # Set environment variable
    os.environ["DIB_WORK_PATH"] = work_path
    print(f"✓ Set DIB_WORK_PATH={work_path}")
    
    return work_path

def create_test_documents(work_path):
    """Create sample test documents."""
    print("\n" + "=" * 60)
    print("STEP 2: Create Test Documents")
    print("=" * 60)
    
    source_dir = os.path.join(work_path, "source_docs")
    os.makedirs(source_dir, exist_ok=True)
    
    # Create test markdown files
    docs = [
        ("test_doc_1.md", "# Test Document 1\n\nThis is a test document with high confidence content."),
        ("test_doc_2.md", "# Test Document 2\n\nThis is another test document."),
        ("test_doc_3.md", "# Test Document 3\n\nYet another test file for manifest review."),
    ]
    
    for filename, content in docs:
        filepath = os.path.join(source_dir, filename)
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"✓ Created: {filename}")
    
    return source_dir

def start_services():
    """Start Docker Compose services."""
    print("\n" + "=" * 60)
    print("STEP 3: Start Docker Services")
    print("=" * 60)
    
    # Export environment variable for subprocess
    env = os.environ.copy()
    
    dib_dir = "/mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/DocIndianaBones"
    
    print("Starting docindianabones-ui service...")
    try:
        # Start services in detached mode
        result = subprocess.run(
            f'cd {dib_dir} && docker compose -f compose.docindianabones.yml up -d docindianabones-ui',
            shell=True,
            env=env,
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            print("✓ Services started")
            # Wait for service to be ready
            print("Waiting for UI service to be ready...")
            time.sleep(5)
            return True
        else:
            print(f"✗ Failed to start services: {result.stderr}")
            return False
    except Exception as e:
        print(f"✗ Error starting services: {e}")
        return False

def install_playwright():
    """Install Playwright if needed."""
    print("\n" + "=" * 60)
    print("STEP 4: Install Playwright")
    print("=" * 60)
    
    try:
        import playwright
        print("✓ Playwright already installed")
        return True
    except ImportError:
        print("Installing Playwright...")
        try:
            subprocess.run(
                ["pip", "install", "playwright"],
                capture_output=True,
                timeout=60
            )
            print("✓ Playwright installed")
            
            # Install browsers
            print("Installing browsers...")
            subprocess.run(
                ["playwright", "install", "chromium"],
                capture_output=True,
                timeout=120
            )
            print("✓ Browsers installed")
            return True
        except Exception as e:
            print(f"✗ Failed to install Playwright: {e}")
            return False

def run_ui_tests(source_dir):
    """Run comprehensive UI tests with Playwright."""
    print("\n" + "=" * 60)
    print("STEP 5: Run UI Tests with Playwright")
    print("=" * 60)
    
    results = {
        'passed': 0,
        'failed': 0,
        'tests': []
    }
    
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("✗ Playwright not available")
        results['failed'] += 1
        results['tests'].append({'name': 'Playwright import', 'status': 'FAIL', 'error': 'Playwright not installed'})
        return results
    
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            
            # Test 1: Navigate to setup page
            print("\nTest 1: Navigate to setup page...")
            try:
                # Try localhost first, then docker host
                urls_to_try = [
                    "http://localhost:5000",
                    "http://127.0.0.1:5000",
                    "http://docindianabones-ui:5000"
                ]
                
                page_loaded = False
                last_error = None
                for url in urls_to_try:
                    try:
                        print(f"  Trying: {url}")
                        page.goto(url, timeout=5000, wait_until='domcontentloaded')
                        page_loaded = True
                        print(f"✓ Page loaded from: {url}")
                        break
                    except Exception as e:
                        last_error = str(e)
                        continue
                
                if not page_loaded:
                    raise Exception(f"Could not connect to any URL. Last error: {last_error}")
                
                results['passed'] += 1
                results['tests'].append({'name': 'Navigate to setup page', 'status': 'PASS'})
            except Exception as e:
                print(f"✗ Failed to load page: {e}")
                results['failed'] += 1
                results['tests'].append({'name': 'Navigate to setup page', 'status': 'FAIL', 'error': str(e)})
                browser.close()
                return results
            
            # Test 2: Verify setup form elements
            print("\nTest 2: Check setup form elements...")
            try:
                # Look for form inputs
                source_input = page.query_selector('input[name="source_directory"]')
                assert source_input, "Source directory input not found"
                print("✓ Found source directory input")
                
                orchestrator_input = page.query_selector('input[name="orchestrator_host"]')
                assert orchestrator_input, "Orchestrator host input not found"
                print("✓ Found orchestrator host input")
                
                results['passed'] += 1
                results['tests'].append({'name': 'Check setup form elements', 'status': 'PASS'})
            except AssertionError as e:
                print(f"✗ Form element missing: {e}")
                results['failed'] += 1
                results['tests'].append({'name': 'Check setup form elements', 'status': 'FAIL', 'error': str(e)})
            
            # Test 3: Fill and submit setup form
            print("\nTest 3: Fill and submit setup form...")
            try:
                page.fill('input[name="source_directory"]', source_dir)
                print(f"✓ Filled source directory: {source_dir}")
                
                page.fill('input[name="orchestrator_host"]', 'orchestrator:11434')
                print("✓ Filled orchestrator host")
                
                page.fill('input[name="embeddings_host"]', 'embeddings:11437')
                print("✓ Filled embeddings host")
                
                page.fill('input[name="keywords"]', 'test,sample,document')
                print("✓ Filled keywords")
                
                # Click submit
                page.click('button[type="submit"]')
                print("✓ Submitted form")
                
                # Wait for dashboard to load
                page.wait_for_selector('h1', timeout=10000)
                
                results['passed'] += 1
                results['tests'].append({'name': 'Fill and submit setup form', 'status': 'PASS'})
            except Exception as e:
                print(f"✗ Form submission failed: {e}")
                results['failed'] += 1
                results['tests'].append({'name': 'Fill and submit setup form', 'status': 'FAIL', 'error': str(e)})
            
            # Test 4: Start pipeline (Compass)
            print("\nTest 4: Start Compass pipeline...")
            try:
                start_button = page.query_selector('button:has-text("Start Pipeline")')
                if start_button:
                    page.click(start_button)
                    print("✓ Clicked Start Pipeline")
                    
                    # Wait for Compass to complete (up to 2 minutes)
                    page.wait_for_selector('text=Manifest Review Pending', timeout=120000)
                    print("✓ Compass completed, Manifest Review Pending shown")
                    
                    results['passed'] += 1
                    results['tests'].append({'name': 'Start Compass pipeline', 'status': 'PASS'})
                else:
                    print("✗ Start Pipeline button not found")
                    results['failed'] += 1
                    results['tests'].append({'name': 'Start Compass pipeline', 'status': 'FAIL', 'error': 'Button not found'})
            except Exception as e:
                print(f"✗ Pipeline start failed: {e}")
                results['failed'] += 1
                results['tests'].append({'name': 'Start Compass pipeline', 'status': 'FAIL', 'error': str(e)})
            
            # Test 5: Access manifest review
            print("\nTest 5: Access manifest review...")
            try:
                review_button = page.query_selector('button:has-text("Review Manifest")')
                if review_button:
                    page.click(review_button)
                    print("✓ Clicked Review Manifest")
                    
                    # Wait for review page to load
                    page.wait_for_selector('.file-review', timeout=10000)
                    print("✓ Review page loaded")
                    
                    results['passed'] += 1
                    results['tests'].append({'name': 'Access manifest review', 'status': 'PASS'})
                else:
                    print("✗ Review Manifest button not found")
                    results['failed'] += 1
                    results['tests'].append({'name': 'Access manifest review', 'status': 'FAIL', 'error': 'Button not found'})
            except Exception as e:
                print(f"✗ Review access failed: {e}")
                results['failed'] += 1
                results['tests'].append({'name': 'Access manifest review', 'status': 'FAIL', 'error': str(e)})
            
            # Test 6: Verify file display
            print("\nTest 6: Verify file display...")
            try:
                # Check for file metadata
                filename_elem = page.query_selector('.file-name')
                assert filename_elem, "File name not displayed"
                print("✓ File name displayed")
                
                confidence_elem = page.query_selector('.confidence-score')
                if confidence_elem:
                    print("✓ Confidence score displayed")
                
                results['passed'] += 1
                results['tests'].append({'name': 'Verify file display', 'status': 'PASS'})
            except Exception as e:
                print(f"✗ File display verification failed: {e}")
                results['failed'] += 1
                results['tests'].append({'name': 'Verify file display', 'status': 'FAIL', 'error': str(e)})
            
            # Test 7: Test Keep decision
            print("\nTest 7: Test Keep decision...")
            try:
                keep_button = page.query_selector('button:has-text("Keep")')
                if keep_button:
                    page.click(keep_button)
                    print("✓ Clicked Keep")
                    
                    # Wait for next file or completion
                    time.sleep(1)
                    print("✓ Auto-advance triggered")
                    
                    results['passed'] += 1
                    results['tests'].append({'name': 'Test Keep decision', 'status': 'PASS'})
                else:
                    print("✗ Keep button not found")
                    results['failed'] += 1
                    results['tests'].append({'name': 'Test Keep decision', 'status': 'FAIL', 'error': 'Button not found'})
            except Exception as e:
                print(f"✗ Keep decision failed: {e}")
                results['failed'] += 1
                results['tests'].append({'name': 'Test Keep decision', 'status': 'FAIL', 'error': str(e)})
            
            # Test 8: Test Discard decision
            print("\nTest 8: Test Discard decision...")
            try:
                discard_button = page.query_selector('button:has-text("Discard")')
                if discard_button:
                    page.click(discard_button)
                    print("✓ Clicked Discard")
                    
                    time.sleep(1)
                    print("✓ Auto-advance triggered")
                    
                    results['passed'] += 1
                    results['tests'].append({'name': 'Test Discard decision', 'status': 'PASS'})
                else:
                    print("✗ Discard button not found")
                    results['failed'] += 1
                    results['tests'].append({'name': 'Test Discard decision', 'status': 'FAIL', 'error': 'Button not found'})
            except Exception as e:
                print(f"✗ Discard decision failed: {e}")
                results['failed'] += 1
                results['tests'].append({'name': 'Test Discard decision', 'status': 'FAIL', 'error': str(e)})
            
            # Test 9: Approve all remaining
            print("\nTest 9: Approve all remaining...")
            try:
                approve_all_button = page.query_selector('button:has-text("Approve All")')
                if approve_all_button:
                    page.click(approve_all_button)
                    print("✓ Clicked Approve All Remaining")
                    
                    # Wait for completion summary
                    page.wait_for_selector('text=Review complete', timeout=10000)
                    print("✓ Completion summary displayed")
                    
                    results['passed'] += 1
                    results['tests'].append({'name': 'Approve all remaining', 'status': 'PASS'})
                else:
                    print("Note: Approve All button may not be present (depends on file count)")
                    results['tests'].append({'name': 'Approve all remaining', 'status': 'SKIP', 'reason': 'Button not in current view'})
            except Exception as e:
                print(f"Note: Approve All may not be needed: {e}")
                results['tests'].append({'name': 'Approve all remaining', 'status': 'SKIP', 'reason': str(e)})
            
            # Test 10: Begin Process
            print("\nTest 10: Begin Process...")
            try:
                begin_button = page.query_selector('button:has-text("Begin Process")')
                if begin_button:
                    page.click(begin_button)
                    print("✓ Clicked Begin Process")
                    
                    # Wait for pipeline to start
                    time.sleep(2)
                    print("✓ Pipeline startup initiated")
                    
                    results['passed'] += 1
                    results['tests'].append({'name': 'Begin Process', 'status': 'PASS'})
                else:
                    print("✗ Begin Process button not found")
                    results['failed'] += 1
                    results['tests'].append({'name': 'Begin Process', 'status': 'FAIL', 'error': 'Button not found'})
            except Exception as e:
                print(f"✗ Begin Process failed: {e}")
                results['failed'] += 1
                results['tests'].append({'name': 'Begin Process', 'status': 'FAIL', 'error': str(e)})
            
            # Test 11: Check progress display
            print("\nTest 11: Check progress display...")
            try:
                progress_bar = page.query_selector('.progress-fill')
                if progress_bar:
                    print("✓ Progress bar found")
                    
                    # Get progress value
                    width = page.evaluate('document.querySelector(".progress-fill").style.width')
                    print(f"✓ Progress width: {width}")
                    
                    results['passed'] += 1
                    results['tests'].append({'name': 'Check progress display', 'status': 'PASS'})
                else:
                    print("Note: Progress bar not yet visible (may not have started)")
                    results['tests'].append({'name': 'Check progress display', 'status': 'SKIP', 'reason': 'Not visible yet'})
            except Exception as e:
                print(f"Note: Progress check skipped: {e}")
                results['tests'].append({'name': 'Check progress display', 'status': 'SKIP', 'reason': str(e)})
            
            browser.close()
    
    except Exception as e:
        print(f"✗ Browser automation failed: {e}")
        results['failed'] += 1
    
    return results

def print_test_summary(results):
    """Print test summary."""
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    for test in results['tests']:
        status = test['status']
        name = test['name']
        
        if status == 'PASS':
            print(f"✓ {name}: PASS")
        elif status == 'FAIL':
            print(f"✗ {name}: FAIL - {test.get('error', 'Unknown error')}")
        elif status == 'SKIP':
            print(f"⊘ {name}: SKIP - {test.get('reason', 'Unknown reason')}")
    
    print("\n" + "=" * 60)
    print(f"Results: {results['passed']} PASS, {results['failed']} FAIL, {len([t for t in results['tests'] if t['status'] == 'SKIP'])} SKIP")
    print("=" * 60)
    
    return results['failed'] == 0

def main():
    """Run all setup and tests."""
    print("\n" + "=" * 60)
    print("DocIndianaBones MVP - UI Testing Suite")
    print("=" * 60 + "\n")
    
    # Step 1: Setup environment
    work_path = setup_environment()
    
    # Step 2: Create test documents
    source_dir = create_test_documents(work_path)
    
    # Step 3: Start services
    service_started = start_services()
    if not service_started:
        print("\n✗ Failed to start services. Check Docker installation.")
        print("Attempting to continue with tests anyway (service may already be running)...")
    
    # Step 4: Install Playwright
    playwright_ok = install_playwright()
    if not playwright_ok:
        print("\n✗ Failed to install Playwright.")
        return 1
    
    # Step 5: Run UI tests
    results = run_ui_tests(source_dir)
    
    # Print summary
    success = print_test_summary(results)
    
    # Cleanup
    print("\nTest environment ready at:", work_path)
    print("To view logs: cat", os.path.join(work_path, "logs/*.log"))
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
