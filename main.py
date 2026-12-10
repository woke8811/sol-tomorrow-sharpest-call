#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call - make.fun entry.

Writes one sentence (<=160 chars) to /output/entry.txt: an exact SOL/USD
price call for December 11, 2026, plus the single catalyst behind it.

Call basis (researched 2026-12-10, all checkable):
- SOL ~$60.80 on Dec 10 (CoinGlass $60.97; Finnhub $60.75), +2% in 24h but
  -11% over 7 days, still below every daily EMA (20-day $67.95).
- Dec 4 crash to $52.00 (lowest since Nov 2023) after the NSA's Dec 2 warning
  on AI-assisted cryptanalysis; the bounce off $52 is fading.
- The Fed hiked 25bp on Dec 9, 2026 to 4-4.25% (unanimous 12-0 vote), its
  second hike of 2026, and signalled at least two more hikes in 2027.
- US spot SOL ETFs: -$12.2M on Dec 8 (largest outflow since Nov 10) and
  -$9.4M on Dec 9 = $21.6M of redemptions in two days; November -$64.8M.
- Support at $58.63 (CoinGabbar, Dec 10).
Target $58.90: a ~3% pullback that tests but holds the $58.63 support, as
ETF redemptions force funds to sell into the fading bounce.
"""
import os

SENTENCE = (
    "SOL closes at $58.90 on December 11 as the Fed's second 2026 hike "
    "plus $21.6M of spot ETF redemptions in two days forces funds to sell "
    "the bounce off $52."
)

# The call is only a call if it names both the price and the date.
PRICE = "$58.90"
DATE = "December 11"


def main():
    assert 1 <= len(SENTENCE) <= 160, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE.endswith(".") and ". " not in SENTENCE  # one sentence
    assert PRICE in SENTENCE, "sentence must name the exact price point"
    assert DATE in SENTENCE, "sentence must name the prediction date"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
