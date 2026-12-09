#!/usr/bin/env python3
"""Write a dog's one-line Yelp review."""

import os
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ Vet visit: was promised a car ride and treats; got a cold "
    "thermometer up my butt, a nail trim, and zero apology cheese."
)


def validate(line: str) -> None:
    """Ensure the review is a single line within the 1-200 character gate."""
    if line != line.strip():
        raise ValueError("review must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"review must be 1-200 characters, got {len(line)}")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("review must not contain links")
    # A Yelp review needs its star rating up front: exactly five star
    # glyphs (filled or empty), then a space before the review text.
    rating, sep, _ = line.partition(" ")
    if not sep or len(rating) != 5 or any(c not in "★☆" for c in rating):
        raise ValueError("review must start with a five-star rating")
    if not line.endswith("."):
        raise ValueError("review must end with a period")


def main() -> None:
    validate(ENTRY)
    # Fall back to the current directory when MAKEFUN_OUTPUT_DIR is unset
    # or only whitespace, so a blank env var cannot redirect the entry.
    raw_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    output_dir = Path(raw_dir) if raw_dir else Path.cwd()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected = (ENTRY + "\n").encode("utf-8")
    entry_path.write_bytes(expected)
    # Read back and compare byte-for-byte so a truncated or altered
    # write fails loudly instead of silently shipping a bad entry.
    if entry_path.read_bytes() != expected:
        raise RuntimeError("entry.txt read-back did not match the review line")
    print(ENTRY)


if __name__ == "__main__":
    main()
