#!/usr/bin/env python3
"""One-Line Roast: The Gadget You Use Every Day.

Writes a single original roast line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Pure Python 3.13 standard library. No network, no randomness, no clock,
no third-party packages: every run writes byte-identical output.
"""

import os
from pathlib import Path

LINE = (
    "My robot vacuum mapped my whole flat in a day, then spent the next "
    "year eating the same charging cable like it was a surprise every time."
)


def main() -> None:
    # Self-check against the competition gate: 1-200 chars, not only
    # whitespace. Fail loudly instead of writing an invalid entry.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(
            f"roast line must be 1-200 non-whitespace characters, got {len(LINE)}"
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the one line, nothing else.
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
