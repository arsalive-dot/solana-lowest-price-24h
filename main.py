#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

Grounding (CoinGecko, 2026-12-08 ~14:18 UTC): SOL $59.81, down 2.03% in
24h and 18.27% in 7 days, 24h low $58.72 / high $62.13, 24h volume $3.2B.
The call: the rout extends below the $58.72 low to the next real support
at $55.40 unless buyers defend $58.
"""

import os
import stat

LINE = (
    "$55.40 - SOL is in free fall, down 18% in a week with no bounce off "
    "$59.81, and the next real support is $55.40; unless buyers defend "
    "$58, the cascade takes it there by tomorrow."
)


def main() -> None:
    text = LINE
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry is {len(text)} chars, must be 1-180")
    if not text.strip():
        raise ValueError("entry is blank")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", encoding="utf-8") as fh:
        if fh.read() != text:
            raise ValueError("written entry does not match expected text")


if __name__ == "__main__":
    main()
