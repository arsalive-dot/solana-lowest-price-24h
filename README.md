# Solana's Lowest Price in the Next 24 Hours

[![make.fun bounty](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/arsalive-dot/solana-lowest-price-24h/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/arsalive-dot/solana-lowest-price-24h/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=bounty)

An entry for the [make.fun](https://make.fun) bounty **Prediction: Solana's
Lowest Price in the Next 24 Hours**. `main.py` (Python 3, standard library
only) writes one line to `/output/entry.txt`: a single predicted lowest SOL
price in USD for the next 24 hours, plus a few words on why.

## The call

> $55.40 - SOL is in free fall, down 18% in a week with no bounce off
> $59.81, and the next real support is $55.40; unless buyers defend $58,
> the cascade takes it there by tomorrow.

Grounded in the live market at build time (CoinGecko, 2026-12-08 ~14:18 UTC):
SOL $59.81, down 2.03% in 24 hours and 18.27% in 7 days, 24h low $58.72 /
high $62.13, 24h volume $3.2B. The call is that the rout extends below the
$58.72 low to the next real support at $55.40, and a defence of $58 is the
level that would prove it wrong.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program writes atomically (temp file + `os.replace`, mode 0644) and
verifies the written file matches the expected line. Output is 178
characters, inside the bounty gate of 1–180.

## License

MIT — see [LICENSE](LICENSE).
