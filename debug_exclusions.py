#!/usr/bin/env python3
from pathlib import Path

workspace_path = Path('.')
excluded_count = 0
total_count = 0

print("Checking pattern matching...")

for file_path in workspace_path.rglob('*'):
    if file_path.is_file():
        total_count += 1
        file_str = str(file_path.relative_to(workspace_path))
        if any(excl in file_str.split('/') for excl in ['tools', 'temp', 'cache', '.mypy_cache', '__pycache__', '.git']):
            excluded_count += 1
            if excluded_count <= 5:  # Show first 5 examples
                print(f'Excluded: {file_str}')

print(f'Total files: {total_count}, Excluded: {excluded_count}')
print(f'Exclusion ratio: {excluded_count/total_count:.2%}' if total_count > 0 else 'No files found')
