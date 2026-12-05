#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun Text Mini entry.

Writes entry.txt: one exact BTC price (USD) for the Binance BTC/USDT
daily close on 7 December 2026 plus one sentence of reasoning.
Python standard library only. Deterministic: same bytes every run.

Revision: the reasoning now names a single supply level ($45,335) instead
of a range, so the entry holds exactly one price call and no range.
"""
import os

PRICE = 44750
REASON = (
    "Bitcoin closes 7 December at $44,750 as the oversold bounce off the "
    "$40,833 sweep low stalls under the $45,335 supply."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    entry = REASON + "\n"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry)
    print(f"wrote {path} ({len(entry.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
