# The Daily Solana Research Formula v2

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/haidildariell/solana-research-formula-v2/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/haidildariell/solana-research-formula-v2/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A daily Solana research formula entry for the make.fun bounty: https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f

## What it does

`main.py` (Python standard library only, no network access) writes a single
deterministic research-formula text to `/output/entry.txt`. The formula is a
practical ordered daily workflow: at 06:30 UTC it checks Helius RPC slot
health, Birdeye SOL price / volume / liquidity, and a Jupiter SOL→USDC
quote, flags named thresholds, ranks flags by z-score against the 30-day
mean, adds a Solscan whale-transfer layer, routes alerts to Slack
#sol-desk with dedup and suppression, caps call rates with a Birdeye
cache and a $2/day budget, retries then posts DATA GAP and halts on
missing data, and closes the day at 07:00 UTC with a one-line digest or
a single ALL CLEAR.

## Evolution from v1

v1 (R1 #1.296/2.553, 504.790) kept its sources, thresholds and alert
flow. v2 micro-patches four named weak points against the judge brief:
a named ranking method (z-score, act only if |z|>2), a second on-chain
layer (Solscan whale transfers over $250,000 in 6h), a cost cap (cache
Birdeye 5 min, budget $2/day), and a closing step (07:00 UTC digest or
ALL CLEAR) so the loop survives a quiet Sunday as well as a violent one.

## Run

```sh
mkdir -p /output
python3 main.py
cat /output/entry.txt
```

The output is byte-identical on every run.

## License

SPDX-License-Identifier: MIT
