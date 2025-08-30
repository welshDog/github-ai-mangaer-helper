#!/usr/bin/env python3
"""
Basic tests for GitHub AI Manager Helper
"""

import unittest

from scan_repo import scan_for_secrets, validate_github_url
from server import validate_github_url as server_validate


class TestGitHubHelper(unittest.TestCase):
    
    def test_validate_github_url(self):
        """Test GitHub URL validation."""
        self.assertTrue(validate_github_url('https://github.com/user/repo'))
        self.assertTrue(validate_github_url('http://github.com/user/repo'))
        self.assertFalse(validate_github_url('https://gitlab.com/user/repo'))
        self.assertFalse(validate_github_url('invalid-url'))
        self.assertFalse(validate_github_url(''))
    
    def test_scan_for_secrets(self):
        """Test secret scanning patterns."""
        test_text = "password: secret123 token: abc123 api_key: sk-123"
        findings = scan_for_secrets(test_text)
        self.assertIn('secret123', findings)
        self.assertIn('abc123', findings)
    
    def test_server_validate_github_url(self):
        """Test server-side URL validation."""
        self.assertTrue(server_validate('https://github.com/user/repo'))
        self.assertFalse(server_validate('invalid-url'))

if __name__ == '__main__':
    unittest.main()
