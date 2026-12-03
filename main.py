#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes exactly one line -- next week's horoscope for a crypto wallet --
to /output/entry.txt. Deterministic: the same line every run.
Pure standard library only.
"""

import os
import sys

HOROSCOPE = (
    "The stars say your wallet gains 40% next week, then loses 41%, "
    "and you will screenshot only the first part."
)

MAX_CHARS = 140
MAX_WORDS = 20


def validate_horoscope(text: str) -> None:
    """Check the horoscope is exactly one line within the gate limits.

    Exits non-zero with a clear error if a check fails, so a bad
    line never reaches the output file.
    """
    lines = text.splitlines()
    if len(lines) != 1:
        print(
            f"error: horoscope must be exactly one line, got {len(lines)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if not text.strip():
        print("error: horoscope must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if len(text) > MAX_CHARS:
        print(
            f"error: horoscope must be at most {MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if len(text.split()) > MAX_WORDS:
        print(
            f"error: horoscope must be at most {MAX_WORDS} words, "
            f"got {len(text.split())}",
            file=sys.stderr,
        )
        sys.exit(1)
    if text != text.strip():
        print("error: horoscope must not start or end with whitespace",
              file=sys.stderr)
        sys.exit(1)
    if text.count(".") != 1 or not text.endswith("."):
        print("error: horoscope must be exactly one sentence ending in a period",
              file=sys.stderr)
        sys.exit(1)
    if "next week" not in text:
        print("error: horoscope must cover next week", file=sys.stderr)
        sys.exit(1)
    if "wallet" not in text:
        print("error: horoscope must be about a wallet", file=sys.stderr)
        sys.exit(1)
    if "%" not in text:
        # The joke turns on the gain/loss figures: a horoscope with no
        # numbers in it is not the painfully-true wallet week we promised.
        print("error: horoscope must name the gain and loss figures",
              file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_horoscope(HOROSCOPE)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(HOROSCOPE + "\n")


if __name__ == "__main__":
    main()
