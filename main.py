#!/usr/bin/env python3
"""Monday Ate My Alarm: Your Funniest One-Line Excuse.

Writes exactly one funny excuse line (<=160 characters) for a Monday
morning disaster to /output/entry.txt.

The line: the alarm clock is the villain. It quit at 6am, handed in its
notice, took the snooze button with it, and left its owner negotiating
the time with a toaster. Specific, lived-in, one breath, surprise turn.
"""

import os

EXCUSE = (
    "My alarm clock quit at 6am \u2014 it handed in its notice, took the "
    "snooze button with it, and left me begging the toaster for the time."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = EXCUSE.strip()
    if not line:
        raise SystemExit("refusing to write an empty entry")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")
    print(line)


if __name__ == "__main__":
    main()
