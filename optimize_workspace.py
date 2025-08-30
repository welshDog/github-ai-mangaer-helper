#!/usr/bin/env python3
"""
VS Code Large Workspace Cleanup Script
Optimizes workspace performance by organizing large files and directories
"""

import os
import shutil
from pathlib import Path


def create_excluded_dirs():
    """Create directories that should be excluded from VS Code"""
    excluded_dirs = [
        "tools",
        "temp",
        "cache"
    ]

    for dir_name in excluded_dirs:
        Path(dir_name).mkdir(exist_ok=True)
        print(f"Created {dir_name}/ directory")

def move_large_directories():
    """Move large directories to excluded locations"""
    moves = [
        ("trufflehog", "tools/trufflehog"),
        ("temp-security-setup", "temp/security-setup-1"),
        ("temp-security-setup-2", "temp/security-setup-2"),
        ("temp-security-setup-3", "temp/security-setup-3"),
        ("temp-security-setup-4", "temp/security-setup-4"),
        ("temp-security-setup-5", "temp/security-setup-5"),
        ("temp-security-setup-6", "temp/security-setup-6"),
    ]

    for src, dst in moves:
        if os.path.exists(src) and not os.path.exists(dst):
            try:
                shutil.move(src, dst)
                print(f"Moved {src} -> {dst}")
            except Exception as e:
                print(f"Failed to move {src}: {e}")

def clean_cache_files():
    """Remove cache files that can be regenerated"""
    cache_patterns = [
        "__pycache__",
        ".mypy_cache",
        ".pytest_cache",
        "node_modules",
        "*.pyc",
        "*.pyo",
        "*.pyd"
    ]

    for pattern in cache_patterns:
        for path in Path(".").rglob(pattern):
            if path.is_dir():
                try:
                    shutil.rmtree(path)
                    print(f"Removed cache directory: {path}")
                except Exception as e:
                    print(f"Failed to remove {path}: {e}")
            elif path.is_file():
                try:
                    path.unlink()
                    print(f"Removed cache file: {path}")
                except Exception as e:
                    print(f"Failed to remove {path}: {e}")

def create_optimized_structure():
    """Create optimized directory structure"""
    dirs_to_create = [
        "src",
        "docs",
        "scripts",
        "config"
    ]

    for dir_name in dirs_to_create:
        Path(dir_name).mkdir(exist_ok=True)
        print(f"Created {dir_name}/ directory")

def main():
    print("🚀 Starting VS Code Large Workspace Optimization...")

    print("\n1. Creating excluded directories...")
    create_excluded_dirs()

    print("\n2. Moving large directories...")
    move_large_directories()

    print("\n3. Cleaning cache files...")
    clean_cache_files()

    print("\n4. Creating optimized structure...")
    create_optimized_structure()

    print("\n✅ Workspace optimization complete!")
    print("\n📋 Next steps:")
    print("1. Restart VS Code")
    print("2. Open the workspace using: github-ai-manager.code-workspace")
    print("3. The large directories are now excluded from search and file watching")
    print("4. Performance should be significantly improved")

if __name__ == "__main__":
    main()
