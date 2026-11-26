"""The Printer Apology — make.fun text entry.

Writes one line: an apology note from an office printer to the people
who keep jamming it, feeding it cheap paper and swearing at it.
Pure Python standard library only. Output is deterministic.
"""

import os
from pathlib import Path

LINE = "Sorry I jammed. You feed me paper so cheap it squeaks, swear at me, then slap me. I've filed a complaint with HR."
# The line is 113 characters, inside the competition gate of 1 to 120.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
