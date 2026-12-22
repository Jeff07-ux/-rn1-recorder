# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 71 (61.5 h of data).
- **Reward:** $479.15 (pessimistic $197.20, optimistic $736.45).
- **Fill PnL** (marked to mid): $-283.04 on 760 fills, $19,648 traded.
- **Net:** $196.11, pessimistic $-85.84. That is about $77 per day (pessimistic $-34).
- **Hours with a positive net:** 42 of 71.

- **Open inventory now:** $2,882.26 across 64 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $106.55, pessimistic $-175.40. Inventory at liquidation $2,792.70 against $2,882.26 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.92% (pessimistic -1.72%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 41 markets with about $4,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.8 h of data).
- **Reward:** $158.30 (pessimistic $62.05, optimistic $245.53).
- **Fill PnL** (marked to mid): $-55.59 on 393 fills, $10,068 traded.
- **Net:** $102.71, pessimistic $6.46. That is about $113 per day (pessimistic $7).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/10 | 34 | 9 | 14.66 | -8.66 | 5.99 | -1.96 | -1.29 | 2,119 |
| 20261220/11 | 34 | 14 | 9.46 | 8.98 | 18.44 | 12.84 | -1.28 | 2,541 |
| 20261220/12 | 33 | 3 | 9.39 | -2.16 | 7.23 | 2.18 | +0.74 | 2,558 |
| 20261220/13 | 33 | 21 | 6.57 | 4.02 | 10.59 | 6.65 | +0.29 | 2,416 |
| 20261220/17 | 30 | 1 | 0.98 | 10.42 | 11.40 | 10.83 | +0.00 | 2,425 |
| 20261220/18 | 30 | 6 | 6.36 | -18.97 | -12.61 | -15.81 | -5.76 | 2,453 |
| 20261220/19 | 31 | 1 | 6.99 | 25.30 | 32.29 | 27.95 | -2.00 | 2,414 |
| 20261220/20 | 34 | 4 | 8.68 | -33.37 | -24.69 | -29.05 | -0.67 | 2,455 |
| 20261220/21 | 32 | 11 | 6.92 | -8.83 | -1.90 | -6.08 | +0.50 | 2,501 |
| 20261220/22 | 34 | 18 | 11.71 | -21.77 | -10.06 | -16.35 | -3.28 | 2,591 |
| 20261220/23 | 32 | 2 | 3.01 | -8.28 | -5.27 | -6.97 | +1.20 | 2,585 |
| 20261220/23 | 35 | 14 | 9.49 | -11.22 | -1.73 | -6.52 | -1.78 | 2,612 |
| 20261221/00 | 34 | 15 | 8.74 | 9.71 | 18.45 | 13.35 | -0.04 | 2,608 |
| 20261221/01 | 34 | 13 | 9.23 | -4.07 | 5.16 | -0.10 | -1.01 | 2,606 |
| 20261221/02 | 33 | 4 | 5.01 | -1.27 | 3.75 | 0.65 | +1.00 | 2,526 |
| 20261221/03 | 32 | 5 | 4.80 | 0.14 | 4.95 | 2.13 | +0.73 | 2,467 |
| 20261221/04 | 35 | 15 | 4.84 | -16.75 | -11.91 | -14.72 | -5.60 | 2,444 |
| 20261221/04 | 34 | 3 | 1.88 | 2.05 | 3.92 | 2.80 | +0.54 | 2,493 |
| 20261221/05 | 34 | 6 | 7.52 | 10.53 | 18.05 | 13.77 | +0.60 | 2,554 |
| 20261221/06 | 36 | 19 | 5.95 | -68.18 | -62.23 | -65.73 | -2.93 | 2,856 |
| 20261221/07 | 35 | 12 | 5.22 | 5.08 | 10.30 | 7.34 | -1.94 | 2,692 |
| 20261221/08 | 33 | 11 | 5.00 | -19.82 | -14.82 | -17.56 | -2.27 | 2,748 |
| 20261221/09 | 33 | 7 | 4.68 | -9.23 | -4.55 | -7.21 | -1.86 | 2,613 |
| 20261221/10 | 33 | 3 | 0.58 | -0.14 | 0.44 | 0.09 | -0.50 | 2,637 |
| 20261221/10 | 32 | 2 | 3.31 | 4.12 | 7.42 | 5.42 | +0.10 | 2,580 |
| 20261221/11 | 32 | 8 | 3.43 | -33.20 | -29.77 | -31.91 | -2.28 | 2,630 |
| 20261221/12 | 31 | 18 | 5.63 | -5.51 | 0.12 | -3.38 | -0.46 | 2,266 |
| 20261221/13 | 32 | 17 | 5.44 | -10.86 | -5.43 | -8.80 | -2.56 | 2,474 |
| 20261221/14 | 34 | 14 | 7.98 | 3.57 | 11.56 | 6.74 | -2.22 | 2,671 |
| 20261221/15 | 37 | 1 | 4.40 | -13.74 | -9.34 | -12.00 | +1.00 | 2,790 |
| 20261221/15 | 34 | 3 | 3.62 | -5.91 | -2.30 | -4.58 | +0.33 | 2,785 |
| 20261221/16 | 34 | 20 | 8.25 | -1.40 | 6.85 | 2.02 | -2.18 | 2,886 |
| 20261221/17 | 36 | 12 | 7.39 | -19.55 | -12.16 | -16.60 | -4.35 | 2,778 |
| 20261221/18 | 41 | 19 | 6.34 | 55.58 | 61.93 | 58.00 | -0.21 | 2,645 |
| 20261221/19 | 39 | 48 | 6.29 | 9.58 | 15.87 | 12.13 | +0.11 | 2,784 |
| 20261221/20 | 38 | 17 | 8.07 | 9.81 | 17.89 | 12.98 | +1.35 | 2,797 |
| 20261221/23 | 37 | 8 | 6.29 | -7.84 | -1.54 | -5.46 | -0.72 | 2,677 |
| 20261222/00 | 40 | 18 | 6.41 | -29.73 | -23.32 | -27.28 | -1.27 | 2,893 |
| 20261222/01 | 37 | 20 | 7.63 | -15.64 | -8.01 | -12.63 | -0.33 | 2,847 |
| 20261222/02 | 39 | 19 | 6.64 | -23.40 | -16.76 | -20.69 | -1.48 | 2,849 |
| 20261222/03 | 40 | 19 | 7.08 | 9.70 | 16.79 | 12.53 | -0.71 | 2,669 |
| 20261222/04 | 45 | 18 | 6.38 | -14.20 | -7.82 | -11.68 | -1.78 | 2,818 |
| 20261222/04 | 45 | 5 | 2.35 | 22.04 | 24.40 | 22.97 | +0.53 | 2,728 |
| 20261222/05 | 46 | 38 | 9.90 | 2.69 | 12.59 | 6.67 | -2.75 | 2,844 |
| 20261222/06 | 43 | 18 | 10.17 | 3.37 | 13.54 | 7.34 | -0.28 | 2,677 |
| 20261222/07 | 42 | 17 | 10.14 | -4.31 | 5.83 | -0.34 | -1.52 | 2,784 |
| 20261222/08 | 43 | 22 | 9.23 | -16.78 | -7.54 | -13.22 | +0.06 | 2,980 |
| 20261222/09 | 41 | 12 | 5.90 | 26.00 | 31.90 | 28.23 | -0.52 | 2,882 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 7.29 | -38.49 | -31.20 |
| Anthropic announces its own chip before 2028? | 6.20 | -31.00 | -24.80 |
| Will the Fed increase interest rates by 25 bps after the June 2027 meeting? | 2.60 | -21.33 | -18.74 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 14.40 | -31.85 | -17.45 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 1.97 | -19.00 | -17.03 |
| US x Iran effective ceasefire continues through December 25, 2026? | 6.01 | -21.99 | -15.98 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 5.33 | -20.80 | -15.48 |
| Will the average Ornn B200 rental price in January 2027 be above $8.50? | 6.04 | 10.78 | 16.83 |
| Will the average Ornn H100 rental price in January 2027 be above $2.70? | 5.36 | 12.12 | 17.47 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 32.81 | -15.28 | 17.53 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 5.90 | 14.20 | 20.11 |
| Will 4 Jensen Huang affairs be reported by December 31? | 9.35 | 25.78 | 35.13 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 9.27 | 28.65 | 37.91 |
| Will OpenAI have the best AI model at the end of December 2026? | 4.73 | 43.42 | 48.15 |
| Will Anthropic have the best AI model at the end of December 2026? | 2.98 | 56.67 | 59.65 |