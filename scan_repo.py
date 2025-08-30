import logging
import os
import re
import subprocess
import sys
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Optional

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def validate_github_url(url: str) -> bool:
    """Validate if the URL is a valid GitHub repository URL."""
    try:
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme not in ['http', 'https'] or 'github.com' not in parsed.netloc:
            return False
        path_parts = parsed.path.strip('/').split('/')
        return len(path_parts) >= 2 and bool(path_parts[0]) and bool(path_parts[1])
    except Exception as e:
        logger.error(f"URL validation error: {e}")
        return False

def scan_for_secrets(text: str) -> List[str]:
    """Simple secret pattern matching with improved patterns."""
    patterns = [
        r'(?i)password\s*[=:]\s*["\']?([^\s"\']+)["\']?',
        r'(?i)secret\s*[=:]\s*["\']?([^\s"\']+)["\']?',
        r'(?i)token\s*[=:]\s*["\']?([^\s"\']+)["\']?',
        r'(?i)key\s*[=:]\s*["\']?([^\s"\']+)["\']?',
        r'(?i)api[_-]?key\s*[=:]\s*["\']?([^\s"\']+)["\']?',
        r'sk-[a-zA-Z0-9]{48}',  # OpenAI API key pattern
        r'ghp_[a-zA-Z0-9]{36}',  # GitHub Personal Access Token
        r'github_pat_[a-zA-Z0-9_]{82}',  # GitHub PAT
    ]

    findings: List[str] = []
    for pattern in patterns:
        matches = re.findall(pattern, text)
        if matches:
            findings.extend(matches)

    return findings

def scan_file_for_secrets(filepath: str) -> Optional[List[str]]:
    """Scan a single file for secrets."""
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            return scan_for_secrets(content)
    except Exception as e:
        logger.error(f"Error scanning file {filepath}: {e}")
        return None

def parallel_scan_files(filepaths: List[str], max_workers: int = 4) -> List[str]:
    """Scan multiple files in parallel."""
    all_findings: List[str] = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_file = {executor.submit(scan_file_for_secrets, fp): fp for fp in filepaths}
        for future in as_completed(future_to_file):
            findings = future.result()
            if findings:
                all_findings.extend(findings)
    return all_findings

if __name__ == "__main__":
    if len(sys.argv) != 2:
        logger.error("Usage: python scan_repo.py <github-repo-url>")
        sys.exit(1)

    repo_url = sys.argv[1].strip()
    if not validate_github_url(repo_url):
        logger.error("Invalid GitHub repository URL provided.")
        sys.exit(1)

    repo_url = repo_url.rstrip('.git')
    current_dir = os.getcwd()

    logger.info(f"Starting scan for repository: {repo_url}")

    # Try TruffleHog first, fall back to simple scanning
    try:
        command = f'.\trufflehog.exe github --repo {repo_url} --results=verified,unknown'
        logger.info("Running TruffleHog scan...")
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=120)
        if result.returncode == 0:
            logger.info("TruffleHog scan completed successfully.")
            print("TruffleHog scan results:")
            print(result.stdout or "No secrets found.")
        else:
            logger.warning("TruffleHog failed, using alternative scanning...")
            raise Exception("TruffleHog not available")

    except (subprocess.TimeoutExpired, subprocess.SubprocessError, FileNotFoundError) as e:
        logger.warning(f"TruffleHog not available ({e}), using alternative secret scanning...")

        # Alternative: Use git log to scan commit messages and file contents
        try:
            # Scan recent commit messages
            logger.info("Scanning commit messages for secrets...")
            git_log = subprocess.run(['git', 'log', '--oneline', '-20'], capture_output=True, text=True, cwd=current_dir, timeout=30)
            if git_log.returncode == 0:
                secrets_in_commits = scan_for_secrets(git_log.stdout)
                if secrets_in_commits:
                    logger.warning(f"Found potential secrets in commit messages: {len(secrets_in_commits)}")
                    print(f"⚠️  Found potential secrets in commit messages: {len(secrets_in_commits)}")
                    for secret in secrets_in_commits[:5]:  # Show first 5
                        print(f"  - {secret[:20]}...")
                else:
                    print("✅ No secrets found in recent commit messages")

            # Try to clone and scan the repository
            logger.info("Attempting to scan repository contents...")
            repo_name = repo_url.split('/')[-1]
            if not os.path.exists(repo_name):
                clone_result = subprocess.run(['git', 'clone', '--depth=1', repo_url], capture_output=True, text=True, timeout=120)
                if clone_result.returncode == 0:
                    logger.info(f"Repository cloned successfully: {repo_name}")
                    print(f"✅ Repository cloned successfully: {repo_name}")

                    # Scan common files for secrets using parallel processing
                    common_files = ['.env', '.env.local', 'config.json', 'secrets.json', 'credentials.json']
                    filepaths = [os.path.join(repo_name, filename) for filename in common_files if os.path.exists(os.path.join(repo_name, filename))]
                    
                    if filepaths:
                        logger.info(f"Scanning {len(filepaths)} files in parallel...")
                        all_secrets = parallel_scan_files(filepaths)
                        if all_secrets:
                            print(f"⚠️  Found {len(all_secrets)} potential secrets in configuration files")
                            logger.warning(f"Found {len(all_secrets)} potential secrets")
                        else:
                            print("✅ No obvious secrets found in common configuration files")
                    else:
                        print("No common configuration files found to scan")

                    # Clean up
                    subprocess.run(['rmdir', '/s', '/q', repo_name], shell=True)
                else:
                    logger.error(f"Could not clone repository: {clone_result.stderr}")
                    print(f"❌ Could not clone repository: {clone_result.stderr}")
            else:
                logger.info(f"Repository {repo_name} already exists locally")
                print(f"Repository {repo_name} already exists locally")

        except subprocess.TimeoutExpired:
            logger.error("Scanning timed out")
            print("❌ Scanning timed out")
        except Exception as e:
            logger.error(f"Alternative scanning failed: {e}")
            print(f"❌ Alternative scanning failed: {e}")

    print("\n=== Security Recommendations ===")
    print("1. Enable GitHub's built-in secret scanning")
    print("2. Use Dependabot for dependency updates")
    print("3. Set up branch protection rules")
    print("4. Regularly audit repository access")
    print("5. Use environment variables for sensitive data")
