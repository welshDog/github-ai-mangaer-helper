#!/usr/bin/env python3
import os
from pathlib import Path

workspace_path = Path('.')
excluded_count = 0
total_count = 0

print("Debug: Checking pattern matching...")
print(f"OS path separator: '{os.sep}'")

# Test with a known file in tools
test_file = workspace_path / "tools" / "trufflehog" / ".gitattributes"
if test_file.exists():
    file_str = str(test_file.relative_to(workspace_path))
    print(f"Test file path: {file_str}")
    path_parts = file_str.split(os.sep)
    print(f"Path parts: {path_parts}")

    excluded_dirs = ["tools", "temp", "cache", ".mypy_cache", "__pycache__", ".git"]
    for excl in excluded_dirs:
        if excl in path_parts:
            print(f"Match found for: {excl}")
            break
    else:
        print("No match found")

print("\nChecking all files...")
for file_path in workspace_path.rglob('*'):
    if file_path.is_file():
        total_count += 1
        file_str = str(file_path.relative_to(workspace_path))
        path_parts = file_str.split(os.sep)

        if any(excl in path_parts for excl in ["tools", "temp", "cache", ".mypy_cache", "__pycache__", ".git"]):
            excluded_count += 1
            if excluded_count <= 3:  # Show first 3 examples
                print(f'Excluded: {file_str}')

        if total_count >= 100:  # Limit to first 100 files for debugging
            break

print(f'\nSample results - Total: {total_count}, Excluded: {excluded_count}')
