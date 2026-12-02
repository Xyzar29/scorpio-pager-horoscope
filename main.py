#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes the chosen one-line horoscope to /output/entry.txt.
The line is the whole work: a star-sign forecast that sounds like a
real horoscope until its last few words.
"""

import os

HOROSCOPE = (
    "Scorpio, your on-call pager stays silent all week — "
    "because the alerting broke Tuesday and nobody noticed "
    "until the customers did."
)


def main() -> None:
    # Gate check, mirroring the competition scorer: 1-159 chars, not blank.
    if not (1 <= len(HOROSCOPE) <= 159 and HOROSCOPE.strip()):
        raise SystemExit(f"Invalid horoscope length: {len(HOROSCOPE)} characters")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)
    os.chmod(path, 0o644)
    print(f"Wrote {len(HOROSCOPE)} characters to {path}")


if __name__ == "__main__":
    main()
