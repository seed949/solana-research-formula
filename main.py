#!/usr/bin/env python3
"""Write the daily Solana research formula: an AI workflow for daily Solana
research plus alerting, naming its sources, tools and thresholds."""
import os

FORMULA = "DAILY SOLANA SCAN (07:00 UTC): 1) Birdeye trending + DexScreener new pairs (24h volume > $500k, liquidity > $100k, holders > 1k, LP locked/burned). 2) Solscan: verify mint/freeze authority revoked, top-10 holders < 25%, no single holder > 10%. 3) Helius webhooks: alert on wallet inflows > $50k from known smart-money wallets. 4) Jupiter: check route depth — reject if price impact > 3% on a $5k swap. 5) X/Telegram sentiment: 3 independent mentions in 24h, no paid-shill pattern. SCORE: 1 point each; act only on >=4/5. ALERTS: Telegram bot on score >=4, volume spike > 3x 7-day avg, or holder count +20%/day. EXIT: -15% stop, +50% take half, recheck daily."

# The entry is the formula text itself, written exactly, with no trailing newline.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
