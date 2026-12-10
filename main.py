"""The printer excuse, with the deadline on the line.

The printer dies at 16:47 holding page 31 of 40, then by 16:52
prints one flawless page, its own error report addressed to the
writer by name: the machine's already-delivered verdict is the
excuse, and it needs no embellishment.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "The office printer died at 16:47 with page 31 of 40 inside it; "
    "by 16:52 it had printed one flawless page, the error report, "
    "addressed to me by name."
)
MAX_CHARS = 160  # gate: entry.txt holds 1 to 160 characters


def validate(text: str) -> None:
    """Reject anything the sealed gate would mark invalid."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Revision note: page 31 of 40 keeps the deadline visible.
