#!/usr/bin/env python3
"""Calculate a SHA-256 hash for a file."""
import argparse
import hashlib
from pathlib import Path

def calculate_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="File to hash")
    parser.add_argument("--expected", help="Optional expected SHA-256 digest")
    args = parser.parse_args()

    if not args.file.is_file():
        parser.error(f"Not a file: {args.file}")

    actual = calculate_sha256(args.file)
    print(f"File:   {args.file}")
    print(f"SHA256: {actual}")
    if args.expected:
        matches = actual.lower() == args.expected.lower()
        print("Result: " + ("MATCH" if matches else "MISMATCH"))
        raise SystemExit(0 if matches else 1)

if __name__ == "__main__":
    main()
