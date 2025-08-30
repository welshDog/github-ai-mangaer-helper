#!/usr/bin/env python3
"""
GitHub AI Manager Helper CLI

A command-line interface for scanning GitHub repositories for secrets.
"""

import argparse
import logging
import os
import subprocess
import sys
from typing import Optional

from scan_repo import scan_for_secrets, validate_github_url

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def run_scan(repo_url: str, output_file: Optional[str] = None) -> None:
    """Run the repository scan."""
    if not validate_github_url(repo_url):
        logger.error("Invalid GitHub repository URL.")
        sys.exit(1)

    logger.info(f"Starting scan for: {repo_url}")

    # Call the existing scan_repo.py logic
    # For simplicity, we'll run it as a subprocess
    cmd = [sys.executable, 'scan_repo.py', repo_url]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        output = result.stdout
        if result.stderr:
            logger.warning(f"Errors: {result.stderr}")
        
        if output_file:
            with open(output_file, 'w') as f:
                f.write(output)
            logger.info(f"Results saved to {output_file}")
        
        print(output)
        
    except subprocess.TimeoutExpired:
        logger.error("Scan timed out")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Scan failed: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="GitHub AI Manager Helper - Scan repositories for secrets",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py https://github.com/user/repo
  python cli.py https://github.com/user/repo --output results.txt
  python cli.py --help
        """
    )
    
    parser.add_argument(
        'repo_url',
        nargs='?',
        help='GitHub repository URL to scan'
    )
    
    parser.add_argument(
        '--output', '-o',
        help='Output file to save results'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose logging'
    )
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    if not args.repo_url:
        parser.print_help()
        sys.exit(1)
    
    run_scan(args.repo_url, args.output)

if __name__ == "__main__":
    main()
