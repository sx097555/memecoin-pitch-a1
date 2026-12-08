#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes one memecoin pitch to /output/entry.txt (and prints it).
The pitch is 1-160 characters: a fake coin, DIETCOIN ($DIET),
pitched in a completely straight-faced tone — every transaction
burns 1% of your holdings and 100% of your appetite for
checking the price. The name and the pitch are one idea:
token burns are the diet, so the coin sells weight loss
for your wallet.
"""

import os

LINE = (
    "DIETCOIN ($DIET): Every transaction burns 1% of your holdings "
    "and 100% of your appetite for checking the price."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    # The coin name and its ticker must both appear in the pitch,
    # so the name and the sales line read as one matched pair.
    assert "DIETCOIN" in LINE and "$DIET" in LINE, "name/ticker missing"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{LINE} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
