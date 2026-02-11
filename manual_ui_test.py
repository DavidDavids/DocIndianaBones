#!/usr/bin/env python3
"""
Manual UI Testing - DocIndianaBones MVP
Tests the UI by interacting through Traefik routing
"""

import requests
import json
import time
import sys
from datetime import datetime

# Note: Requires DNS or hosts file entry for dib.haiberdyn.local
BASE_URL = "http://dib.haiberdyn.local"

def log(msg, level="INFO"):
    timestamp = datetime.now().strftime("%H:%M:%S")
    prefix = "✓" if level == "OK" else "✗" if level == "ERROR" else "ℹ"
    print(f"[{timestamp}] {prefix} {msg}")

def test_homepage():
    """Test that the home page loads"""
    log("Testing homepage...")
    try:
        resp = requests.get(f"{BASE_URL}/", timeout=5)
        if resp.status_code == 200:
            log("Homepage loaded successfully (200 OK)", "OK")
            return True
        else:
            log(f"Homepage returned status {resp.status_code}", "ERROR")
            return False
    except Exception as e:
        log(f"Failed to load homepage: {e}", "ERROR")
        return False

def test_setup_wizard():
    """Test the setup wizard"""
    log("Testing setup wizard endpoint...")
    try:
        resp = requests.get(f"{BASE_URL}/setup", timeout=5)
        if resp.status_code == 200:
            log("Setup wizard loaded (200 OK)", "OK")
            return True
        else:
            log(f"Setup wizard returned status {resp.status_code}", "ERROR")
            return False
    except Exception as e:
        log(f"Failed to load setup wizard: {e}", "ERROR")
        return False

def test_api_health():
    """Test API health check"""
    log("Testing API health endpoint...")
    try:
        resp = requests.get(f"{BASE_URL}/api/health", timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            log(f"API health check passed: {data}", "OK")
            return True
        else:
            log(f"Health check returned status {resp.status_code}", "ERROR")
            return False
    except Exception as e:
        log(f"Failed health check: {e}", "ERROR")
        return False

def test_compass_status():
    """Test compass status endpoint"""
    log("Testing compass status endpoint...")
    try:
        resp = requests.get(f"{BASE_URL}/api/compass-status", timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            log(f"Compass status retrieved: {json.dumps(data, indent=2)}", "OK")
            return True
        else:
            log(f"Compass status returned {resp.status_code}", "ERROR")
            return False
    except Exception as e:
        log(f"Failed to get compass status: {e}", "ERROR")
        return False

def test_manifest_endpoints():
    """Test manifest API endpoints"""
    log("Testing manifest endpoints...")
    try:
        # Test manifest status
        resp = requests.get(f"{BASE_URL}/api/manifest", timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            log(f"Manifest retrieved: {len(data)} items", "OK")
            
            # Log some details
            if data:
                first = data[0]
                log(f"  First item: {first.get('filename', 'unknown')} - status: {first.get('review_status', 'unknown')}")
            return True
        else:
            log(f"Manifest endpoint returned {resp.status_code}", "ERROR")
            return False
    except Exception as e:
        log(f"Failed to get manifest: {e}", "ERROR")
        return False

def test_sse_events():
    """Test SSE event stream"""
    log("Testing SSE event stream...")
    try:
        resp = requests.get(f"{BASE_URL}/api/events", stream=True, timeout=10)
        if resp.status_code == 200:
            log("SSE event stream connected (200 OK)", "OK")
            log("Listening for events for 5 seconds...")
            
            event_count = 0
            start = time.time()
            for line in resp.iter_lines():
                if time.time() - start > 5:
                    break
                if line and b'data:' in line:
                    event_count += 1
                    log(f"  Received event: {line.decode().strip()[:80]}...", "INFO")
            
            if event_count > 0:
                log(f"Received {event_count} events", "OK")
                return True
            else:
                log("No events received (expected if pipeline not running)", "OK")
                return True
        else:
            log(f"SSE stream returned {resp.status_code}", "ERROR")
            return False
    except Exception as e:
        log(f"Failed to connect to SSE stream: {e}", "ERROR")
        return False

def test_review_page():
    """Test the review manifest page"""
    log("Testing review manifest page...")
    try:
        resp = requests.get(f"{BASE_URL}/review-manifest", timeout=5)
        if resp.status_code == 200:
            log("Review manifest page loaded (200 OK)", "OK")
            # Check if it contains expected content
            if b'pending_review' in resp.content or b'review' in resp.content.lower():
                log("Page contains review content", "OK")
                return True
            else:
                log("Page content seems incomplete", "ERROR")
                return False
        else:
            log(f"Review page returned {resp.status_code}", "ERROR")
            return False
    except Exception as e:
        log(f"Failed to load review page: {e}", "ERROR")
        return False

def test_dashboard_page():
    """Test the dashboard page"""
    log("Testing dashboard page...")
    try:
        resp = requests.get(f"{BASE_URL}/dashboard", timeout=5)
        if resp.status_code == 200:
            log("Dashboard page loaded (200 OK)", "OK")
            return True
        else:
            log(f"Dashboard returned {resp.status_code}", "ERROR")
            return False
    except Exception as e:
        log(f"Failed to load dashboard: {e}", "ERROR")
        return False

def main():
    print("=" * 60)
    print("DocIndianaBones MVP - Manual UI Test Suite")
    print("=" * 60)
    print()
    
    tests = [
        ("Homepage", test_homepage),
        ("Setup Wizard", test_setup_wizard),
        ("API Health", test_api_health),
        ("Compass Status", test_compass_status),
        ("Manifest Endpoints", test_manifest_endpoints),
        ("Review Page", test_review_page),
        ("Dashboard Page", test_dashboard_page),
        ("SSE Event Stream", test_sse_events),
    ]
    
    results = {}
    for name, test_func in tests:
        try:
            result = test_func()
            results[name] = "PASS" if result else "FAIL"
        except Exception as e:
            log(f"Test '{name}' crashed: {e}", "ERROR")
            results[name] = "ERROR"
        print()
    
    # Summary
    print("=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    passed = sum(1 for v in results.values() if v == "PASS")
    failed = sum(1 for v in results.values() if v == "FAIL")
    errors = sum(1 for v in results.values() if v == "ERROR")
    
    for name, result in results.items():
        symbol = "✓" if result == "PASS" else "✗"
        print(f"{symbol} {name}: {result}")
    
    print()
    print(f"Total: {passed} PASS, {failed} FAIL, {errors} ERROR")
    print("=" * 60)
    
    return 0 if failed == 0 and errors == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
