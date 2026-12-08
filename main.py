#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the formula to entry.txt inside the output directory given by
OUTPUT_DIR (default /output). Standard library only, no network, no
secrets. The output directory itself is never removed or recreated --
files are only written inside it.
"""

import os

FORMULA = (
    "06:00 UTC daily. 1) Pull: Birdeye price+volume, Helius webhooks "
    "(top-100 transfers, new pairs), Solscan whale wallets, LunarCrush "
    "sentiment, DexScreener trending. 2) Score: 24h volume >3x 7d median, "
    "holders +5%, whale buys >$50k, dev sell <10% supply, liquidity >$200k. 3) Filter out "
    "tokens <7d old, <500 holders, or with live mint/freeze authority. "
    "4) Alert: Telegram @sol-desk, one msg/token/12h, only score >=7/10 "
    "with 2+ independent signals. 5) Guard: cache Birdeye 60s, retry 3x "
    "backoff, skip+log missing data; Helius down -> page once, run on "
    "yesterday's snapshot."
)


def main():
    assert 1 <= len(FORMULA.strip()) <= 600, "formula must be 1-600 chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
