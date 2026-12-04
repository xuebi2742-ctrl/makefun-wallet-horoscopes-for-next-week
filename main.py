#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Running this script writes the entry sentence to entry.txt.
"""

from pathlib import Path

ENTRY = """Mercury is in retrograde and so is your portfolio; today is a good day to not check either one."""


def main() -> None:
    path = Path(__file__).resolve().parent / "entry.txt"
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
