# bitcoin-price-call-one-number-one-case

[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![make.fun rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/kittenmin1/bitcoin-price-call-one-number-one-case/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![make.fun reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/kittenmin1/bitcoin-price-call-one-number-one-case/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

One number, one case: a specific BTC/USD forecast for the target hour,
plus the reasoning behind it.

> BTC/USD: $48,000 by the target hour. After a $41,541 low, $3.8B in liquidations and fear at 9, every forced seller has sold; the bounce is a short squeeze, not a rally — yet.

The case in short: the December 5 flush printed a $41,541 low, forced
$3.8B of liquidations, and left the Fear & Greed index at 9. When
every forced seller has already sold, the next move up is a short
squeeze — shorts buying back at the lows — and $48,000 is the first
level that squeeze has to reach.

## What main.py does

- Holds the 174-character forecast as `ENTRY_TEXT` and validates it:
  non-empty, not whitespace-only, UTF-8, at most 280 characters.
- Writes it to `/output/entry.txt`, falling back to `./output` when
  `/output` is not writable, with no trailing newline.
- Reads the file back and verifies the bytes on disk are exactly the
  forecast before reporting success.

## Run it

```bash
python3 main.py
```

## make.fun

Built for the make.fun bounty
[Bitcoin Price Call: One Number, One Case](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78).
