#!/usr/bin/env python3
"""christmas-day-btc-call: a reasoned BTC price forecast for Christmas Day 2026.

Deterministic, stdlib only, no network. Writes the forecast text to
/output/entry.txt and verifies it byte-for-byte.
"""

import os

FORECAST = (
    "Bitcoin: $52,000 on Christmas Day 2026.\n"
    "\n"
    "Where it stands: BTC near $47,000 on 7 Dec, up 6-7% after sliding to "
    "$40,953 at the weekend - lowest since January 2024, about 37% below a "
    "month ago and 47% down year-on-year. Market cap near $940bn.\n"
    "\n"
    "Why it overshot: the sell-off was driven by fears AI advances threaten "
    "current encryption, plus spot ETF outflows. Against that, the April 2024 "
    "halving leaves issuance near 450 new BTC a day, exchange balances are "
    "falling, and funding has been washed out.\n"
    "\n"
    "The call: $52,000 on 25 Dec 2026, range $44,000-$58,000, confidence 55%. "
    "A relief bounce as panic fades; the Fed decision due this week is the "
    "swing factor.\n"
    "\n"
    "What would prove it wrong: spot ETF outflows past $1bn a week, a "
    "hawkish Fed surprise, or BTC breaking back below $40,000."
)

OUT_PATH = "/output/entry.txt"


def main() -> int:
    text = FORECAST
    if not (1 <= len(text) <= 800):
        print(f"error: forecast is {len(text)} chars, must be 1-800")
        return 1
    if not text.strip():
        print("error: forecast is only whitespace")
        return 1

    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUT_PATH, 0o644)

    with open(OUT_PATH, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("error: written file does not match forecast text")
        return 1

    print(f"wrote {OUT_PATH}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
