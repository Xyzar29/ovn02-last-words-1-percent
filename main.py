#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes the phone's last words at 1% battery — a single line under
200 characters — to entry.txt in the output directory.
"""

import os

LINE = "Battery at 1%. My final act: your 6 AM alarm? Snoozed. Twice. Sleep well, boss."


def main():
    # The gate requires 1 to 200 characters of UTF-8 text; refuse to
    # emit anything that would fail it rather than write a bad entry.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
