#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes a single tagline for Nightshift -- the agent that measures the real
x402 agent-payments economy on-chain -- to /output/entry.txt.

The tagline is checked against the competition gate before it is written:
UTF-8, 1-100 characters, a single line, under fifteen words.
"""

import os

TAGLINE = "Nightshift measures the real x402 agent-payments economy on-chain and publishes every correction."

OUTPUT_PATH = os.environ.get("NIGHTSHIFT_OUTPUT", "/output/entry.txt")


def main() -> None:
    words = TAGLINE.split()
    assert 1 <= len(TAGLINE) <= 100, "tagline must be 1-100 characters"
    assert len(words) < 15, "tagline must be under fifteen words"
    assert "\n" not in TAGLINE and TAGLINE.strip() == TAGLINE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
