#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single one-line roast of a messy codebase to entry.txt.
Python 3.13, standard library only. Honors $MAKEFUN_OUTPUT_DIR and --output.
"""

import argparse
import os
import sys

LINE = (
    "Your 400-line function has a TODO from 2019, three copy-pasted auth blocks, "
    "and a comment that just says 'do not touch' — even the code is scared of itself."
)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the one-line roast to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (defaults to $MAKEFUN_OUTPUT_DIR or ./output).",
    )
    args = parser.parse_args(argv)
    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
