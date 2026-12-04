#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry program.

Writes a single deterministic SOL price call for 5 Dec 2026 to
/output/entry.txt. Stdlib only, no network, no randomness.

Research (CoinGecko, 4 Dec 2026 ~09:48 UTC / 16:48 WIB):
  SOL $66.54 (+1.22% 24h), BTC $50,626 (-6.53% 24h).
  7d range $63.20-$73.87; 24h low $63.20 (flush low, held), 24h high $69.76.
  BTC crashed to ~$50.9k on 3 Dec on US quantum-encryption fears,
  $2.64bn liquidations; SOL recovered +5% off its flush low while BTC
  steadies above $50k — relative strength, dip buyers in control.
"""

import os

ENTRY = (
    "SOL closes 5 Dec at $67-$69: the $63.20 flush low held and SOL is "
    "already +5% off it while BTC steadies above $50,000 after the "
    "quantum-fear liquidation cascade, so dip buyers keep the bounce "
    "going. Invalid if SOL breaks back below $64."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 300, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
