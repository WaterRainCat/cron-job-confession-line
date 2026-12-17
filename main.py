#!/usr/bin/env python3
"""Cron Job Confessions: write one 140-character excuse to /output/entry.txt."""

import os
from pathlib import Path

# Final line, chosen over 14 other candidates; see IDEA.md for the comparison.
ENTRY = (
    "Sorry, I set '* * * * *' after confusing monthly with minutely; "
    "43,199 bonus runs later, your inbox is a denial-of-service attack."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} characters; limit is 140")
    # Raises UnicodeEncodeError if the text cannot be encoded as UTF-8.
    encoded = (line + "\n").encode("utf-8")

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(encoded)


if __name__ == "__main__":
    main()
