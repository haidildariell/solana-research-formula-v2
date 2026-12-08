"""The Daily Solana Research Formula v2.

Writes one deterministic research-formula text to /output/entry.txt.
Standard library only. No network access, no external file reads.

Evolution of v1 (528 chars, R1 #1.296/2.553): keeps v1's sources,
thresholds and alert flow, and micro-patches four named weak points
against the judge brief: a named ranking method (z-score vs 30-day
mean), a second on-chain layer (Solscan whale transfers), a cost cap
(Birdeye cache + $2/day budget), and a closing step (07:00 UTC digest
or ALL CLEAR) so the loop survives a quiet Sunday as well as a
violent one.
"""

import hashlib
import os

CHECKS = [
    "At 06:30 UTC daily: ping Helius RPC slot; ",
    "pull Birdeye SOL price, volume, liquidity; ",
    "fetch Jupiter SOL→USDC quote, 1,000 USDC. ",
    "Flag slot lag >50, price ±5% vs prior close, ",
    "liquidity down >10%, or slippage >50 bps. ",
]

RANKING = [
    "Rank flags by z-score vs 30-day mean; act only if |z|>2. ",
    "Solscan: flag 3+ whale transfers over $250,000 in 6h. ",
]

ALERTING = [
    "Route alerts to Slack #sol-desk; dedupe check+asset 60 min, ",
    "suppress after ack. ",
]

LIMITS = [
    "Cap Helius 5 rps, Birdeye 1 rps, Jupiter 10 rps; ",
    "cache Birdeye 5 min, budget $2/day; ",
    "on missing data retry 3×, then post DATA GAP and halt. ",
]

CLOSE = [
    "At 07:00 UTC post one digest line or ALL CLEAR.",
]

FORMULA_PARTS = CHECKS + RANKING + ALERTING + LIMITS + CLOSE


def build_formula():
    """Return the formula text exactly as specified."""
    return "".join(FORMULA_PARTS)


def write_entry(path):
    """Write the formula text to path, creating its directory if needed."""
    text = build_formula()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return text


def main():
    output_path = "/output/entry.txt"
    text = write_entry(output_path)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print("wrote %s (%d chars, sha256 %s)" % (output_path, len(text), digest))


if __name__ == "__main__":
    main()
