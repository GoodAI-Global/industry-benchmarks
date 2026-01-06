#!/usr/bin/env python3
"""Lint all JSON files in the repository."""

import json
import sys
from pathlib import Path


def main():
    """Validate JSON syntax for all .json files."""
    errors = []
    count = 0

    for f in Path('.').rglob('*.json'):
        count += 1
        try:
            json.loads(f.read_text())
        except json.JSONDecodeError as e:
            errors.append(f'{f}: {e}')
            print(f'FAIL: {f}')

    if errors:
        print(f'\n{len(errors)} JSON syntax error(s) found')
        for e in errors:
            print(f'  {e}')
        sys.exit(1)
    else:
        print(f'All {count} JSON files are valid.')
        sys.exit(0)


if __name__ == '__main__':
    main()
