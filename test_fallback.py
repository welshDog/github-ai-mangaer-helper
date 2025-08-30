#!/usr/bin/env python3
"""
Test script to verify fallback mechanisms work correctly
"""

import subprocess
import sys
import os

def test_trufflehog_fallback():
    """Test that our fallback mechanism works when TruffleHog is not available"""
    print("Testing TruffleHog fallback mechanism...")

    # Test 1: Try to run TruffleHog (should fail)
    try:
        result = subprocess.run(['.\trufflehog.exe', '--version'],
                              capture_output=True, text=True, timeout=10)
        print(f"TruffleHog is available: {result.stdout.strip()}")
        return True
    except (FileNotFoundError, subprocess.TimeoutExpired, subprocess.SubprocessError) as e:
        print(f"TruffleHog not available (expected): {e}")
        return False

def test_scan_repo_fallback():
    """Test the scan_repo.py fallback mechanism"""
    print("\nTesting scan_repo.py fallback...")

    # Test with a simple repo URL
    test_repo = "https://github.com/microsoft/vscode"

    try:
        result = subprocess.run([sys.executable, 'scan_repo.py', test_repo],
                              capture_output=True, text=True, timeout=60)
        print("scan_repo.py output:")
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print("scan_repo.py timed out")
        return False
    except Exception as e:
        print(f"Error running scan_repo.py: {e}")
        return False

if __name__ == "__main__":
    print("=== Security Fallback Test ===")

    trufflehog_available = test_trufflehog_fallback()
    scan_repo_works = test_scan_repo_fallback()

    print("\n=== Test Results ===")
    print(f"TruffleHog available: {trufflehog_available}")
    print(f"scan_repo.py fallback works: {scan_repo_works}")

    if not trufflehog_available and scan_repo_works:
        print("✅ Fallback mechanism working correctly!")
    else:
        print("❌ Fallback mechanism needs attention")
