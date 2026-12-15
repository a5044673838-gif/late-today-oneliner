#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

Entry: 115 characters (excluding trailing newline), within 1-200.
"""
from pathlib import Path

ENTRY = "Sorry I'm late; my cat sat on my shoes, made eye contact, and promoted itself to management, effective immediately."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
