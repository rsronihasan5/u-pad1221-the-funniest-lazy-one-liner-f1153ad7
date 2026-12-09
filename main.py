#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes one joke about being lazy to /output/entry.txt.
Python standard library only; no input, no network, deterministic output.
"""

LINE = "I hired a personal trainer to exercise for me. He's in great shape. I'm still on the couch."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
