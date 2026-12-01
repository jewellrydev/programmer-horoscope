#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one horoscope line for a programmer to /output/entry.txt.
"""
import os

LINE = (
    "Mercury leaves retrograde Tuesday: your pull request is approved with "
    "zero comments, Friday's deploy stays green — and the 3 a.m. page is "
    "another team's."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} chars)")


if __name__ == "__main__":
    main()
