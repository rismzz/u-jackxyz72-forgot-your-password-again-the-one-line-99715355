#!/usr/bin/env python3
"""Forgot-your-password excuse — one line, max 140 chars."""
import os

LINE = (
    "It was my cat Biscuit plus 2019, until the site demanded a symbol \u2014 "
    "now it's that plus a mystery punctuation mark I invented at 2 a.m."
)


def main() -> None:
    # Gate: UTF-8 text of 1-140 characters in /output/entry.txt.
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE.strip())


if __name__ == "__main__":
    main()
