#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Revision 2: validation is factored into validate() so the gate rules
(1-160 characters, exactly one non-blank line, UTF-8 encodable) are
checked in one place before anything is written.
"""
import os
from pathlib import Path

LINE = "Thank you for your email. I am out of office: prompt 10,000 asked me to summarise a summary of itself, so I summarised myself: unavailable."
TEXT = LINE + "\n"
MAX_CHARS = 160


def validate(line: str) -> None:
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry must be exactly one non-blank line")
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
