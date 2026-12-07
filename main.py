"""One-line make.fun entry: "What You'd Do With Your Last $100".

Running this writes the entry line to entry.txt under $MAKEFUN_OUTPUT_DIR
(default /output). The file holds exactly that line, no trailing newline.
"""

import os
from pathlib import Path

# Entry line: 164 characters (164 bytes in UTF-8); the brief allows 1-280.
# Kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "I'd spend my last $100 on a $98 train ticket to my best friend's city and a $2 "
ENTRY_TAIL = "coffee, because the only thing a hundred bucks can still buy is showing up in person."
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 164 bytes, no newline.


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
