#!/usr/bin/env python3
"""The keyboard confesses in its own voice: it types the passive-
aggressive classic all day, and it is the only one in the office who
actually reads the emails it sends. Relatable to every developer and
trader who has ever weaponised that phrase.

Entry for the make.fun bounty "Your Keyboard Has a Confession"
($2.50, https://make.fun/bounty/u-bryanphan-your-keyboard-has-a-confession-79b3cc5a),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run.
"""

import os
from pathlib import Path

LINE = 'I type ‘as per my last email’ a hundred times a day — I’m the only one here who actually reads them.'

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
