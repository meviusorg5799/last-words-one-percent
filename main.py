#!/usr/bin/env python3
"""Write the single-line entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)."""
import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).parent
    source = here / "entry.txt"
    if not source.is_file():
        print(f"error: entry source not found: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8 ({exc})", file=sys.stderr)
        return 1
    if text.endswith("\n\n") or text.endswith("\r\n\r\n"):
        print("error: entry.txt has trailing blank lines; keep exactly one line", file=sys.stderr)
        return 1
    line = text.rstrip("\n").rstrip("\r")
    if "\n" in line or "\r" in line:
        print("error: entry must be exactly one line (internal newline found)", file=sys.stderr)
        return 1
    if not line.strip():
        print("error: entry is blank (gate requires 1-200 non-whitespace characters)", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(
            f"error: entry is {len(line)} characters; gate requires 1-200",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
