#!/usr/bin/env python3
"""
Simple test to verify fallback mechanisms
"""

import subprocess
import sys

def test_trufflehog():
    """Test TruffleHog availability"""
    try:
        result = subprocess.run(['.\trufflehog.exe', '--version'],
                              capture_output=True, text=True, timeout=5)
        return True, result.stdout.strip()
    except Exception as e:
        return False, str(e)

def test_scan_function():
    """Test the scan_for_secrets function"""
    try:
        # Import the function from scan_repo.py
        sys.path.append('.')
        from scan_repo import scan_for_secrets

        # Test with sample text containing secrets
        test_text = """
        password = "secret123"
        api_key = "sk-1234567890abcdef"
        token = "ghp_abcd1234efgh5678"
        """

        secrets = scan_for_secrets(test_text)
        return True, f"Found {len(secrets)} potential secrets"
    except Exception as e:
        return False, str(e)

if __name__ == "__main__":
    print("=== Quick Fallback Test ===")

    # Test TruffleHog
    available, msg = test_trufflehog()
    print(f"TruffleHog available: {available}")
    if not available:
        print(f"  Error: {msg}")

    # Test scan function
    works, msg = test_scan_function()
    print(f"Secret scanning function: {works}")
    if works:
        print(f"  Result: {msg}")
    else:
        print(f"  Error: {msg}")

    if not available and works:
        print("\n✅ Fallback mechanism ready!")
    else:
        print("\n❌ Issues detected")
