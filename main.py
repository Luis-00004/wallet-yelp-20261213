#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Joke mechanism: the wallet is cast as a long-suffering landlord and its
owner as the tenant from hell. The last $5 gets formally evicted to pay
for parking, while a forgotten gym subscription squats rent-free since
spring and 2 a.m. impulse buys are sneaked in like unvetted guests --
the exact inversion of who should be in charge of the money. The
one-star rating up front gives it Yelp-review energy.
"""

import sys
from pathlib import Path

STAR_RATING = "★☆☆☆☆"
VOICE = "I'm the wallet, he's the tenant from hell:"
EVICTION = "evicted my last $5 for parking,"
SQUATTER = "lets a gym subscription squat rent-free since spring,"
IMPULSE = "and sneaks in 2 a.m. impulse buys unvetted."

LINE = " ".join((STAR_RATING, VOICE, EVICTION, SQUATTER, IMPULSE))

# Kit gate: the entry must be a single line of 1-199 characters.
MAX_CHARS = 199

DEFAULT_OUTPUT = Path("/output/entry.txt")


def main(argv: list[str]) -> int:
    if len(argv) > 2:
        print(f"Usage: {argv[0]} [output_path]", file=sys.stderr)
        return 2
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"Entry line is {len(LINE)} chars; kit gate requires 1-{MAX_CHARS}.",
            file=sys.stderr,
        )
        return 1
    output = Path(argv[1]) if len(argv) == 2 else DEFAULT_OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
