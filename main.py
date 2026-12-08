#!/usr/bin/env python3
"""Write the Daily Solana Research Formula entry to /output/entry.txt."""

import os

ENTRY = (
    "Daily Solana Research Formula: 07:00 SGT run agent: "
    "1) Pull Solana Foundation blog, Helius RPC, Birdeye, DexScreener, "
    "DefiLlama, Solscan, X lists; "
    "2) Filter: TVL/liquidity move >15%, volume >2x 7d avg, price >10%, "
    "new verified program, governance deadline <72h; "
    "3) Cross-check 2 independent sources, drop rumors, dedupe by "
    "tx/program/hash, 24h cooldown per token unless severity rises; "
    "4) Score impact 1-5, alert >=4 instantly via Telegram, else digest; "
    "5) Quiet day: send 'No material change' + top 3 watchlist metrics. "
    "Always log sources, links, timestamps."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
