#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes one joke about being lazy to /output/entry.txt.
Python standard library only; no input, no network, deterministic output.
"""

import os

LINE = "I hired a personal trainer to exercise for me. He's in great shape. I'm still on the couch."


def main():
    # Self-check: the kit gates on one line of 1-200 characters.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
