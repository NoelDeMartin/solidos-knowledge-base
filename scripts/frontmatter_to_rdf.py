#!/usr/bin/env python3
"""Lift page frontmatter into RDF metadata.

This is a scaffold for a future metadata conversion pipeline.
"""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert frontmatter metadata into RDF TTL")
    parser.add_argument("paths", nargs="*", help="Files to process")
    args = parser.parse_args()

    if not args.paths:
        print("No input files provided.")
        return

    for file_path in args.paths:
        path = Path(file_path)
        if path.exists():
            print(f"Processing {path}")
        else:
            print(f"Missing file: {path}")


if __name__ == "__main__":
    main()
