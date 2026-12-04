#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry program.

Deterministic one-line SOL price call for 5 Dec 2026, written to
/output/entry.txt. Stdlib only; no network access, no randomness.

Price research (CoinGecko, 4 Dec 2026 ~09:48 UTC / 16:48 WIB):
  SOL $66.54 (+1.22% 24h); BTC $50,626 (-6.53% 24h).
  SOL 7-day range $63.20-$73.87; the $63.20 flush low held and SOL
  bounced about +5% off it while BTC steadied above $50,000 after the
  quantum-fear liquidation cascade ($2.64bn liquidated on 3 Dec).
  Dip buyers keep the bounce going unless SOL breaks back below $64.
"""

import os

CALL = "SOL closes 5 Dec at $67-$69: "
THESIS = (
    "the $63.20 flush low held and SOL is already +5% off it while BTC "
    "steadies above $50,000 after the quantum-fear liquidation cascade, "
    "so dip buyers keep the bounce going. "
)
INVALID = "Invalid if SOL breaks back below $64."

ENTRY = CALL + THESIS + INVALID


def _write_entry(text: str) -> None:
    assert 1 <= len(text) <= 300, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> None:
    _write_entry(ENTRY)


if __name__ == "__main__":
    main()
