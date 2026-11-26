#!/usr/bin/env python3
"""Fortune Cookie for the Liquidated Trader.

Writes one fortune cookie line for a crypto trader who was just
liquidated to /output/entry.txt. Deterministic, no network access.
"""

import os

FORTUNE = "A wealthy stranger will cross your path soon: it is you, before leverage."

OUTPUT_PATH = "/output/entry.txt"


def validate_fortune(fortune: str) -> None:
    """Enforce the competition's fortune rules; raise on violation."""
    if not isinstance(fortune, str):
        raise ValueError("fortune must be a string")
    if not fortune.strip():
        raise ValueError("fortune must not be only whitespace")
    if "\n" in fortune or "\r" in fortune:
        raise ValueError("fortune must be a single line")
    if not 1 <= len(fortune) <= 160:
        raise ValueError("fortune must be 1-160 characters")
    if len(fortune.split()) > 20:
        raise ValueError("fortune must be at most 20 words")
    fortune.encode("utf-8")


def main() -> None:
    validate_fortune(FORTUNE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORTUNE + "\n")


if __name__ == "__main__":
    main()
