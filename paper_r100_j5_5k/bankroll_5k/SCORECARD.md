# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 64 (55.4 h of data).
- **Reward:** $425.06 (pessimistic $176.04, optimistic $652.72).
- **Fill PnL** (marked to mid): $-301.86 on 630 fills, $16,026 traded.
- **Net:** $123.21, pessimistic $-125.82. That is about $53 per day (pessimistic $-55).
- **Hours with a positive net:** 37 of 64.

- **Open inventory now:** $2,669.14 across 56 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1.77, pessimistic $-247.26. Inventory at liquidation $2,547.70 against $2,669.14 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.46% (pessimistic -2.52%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 40 markets with about $4,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $135.03 (pessimistic $54.11, optimistic $212.87).
- **Fill PnL** (marked to mid): $-154.11 on 324 fills, $7,822 traded.
- **Net:** $-19.08, pessimistic $-100.00. That is about $-22 per day (pessimistic $-113).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/04 | 34 | 9 | 5.25 | 0.74 | 5.99 | 2.82 | -2.98 | 1,613 |
| 20261220/05 | 33 | 9 | 7.00 | -8.36 | -1.36 | -5.55 | -2.23 | 1,920 |
| 20261220/06 | 34 | 13 | 6.88 | -9.07 | -2.19 | -6.23 | -2.02 | 1,863 |
| 20261220/07 | 36 | 1 | 5.07 | 11.87 | 16.94 | 13.87 | -1.50 | 1,859 |
| 20261220/08 | 37 | 7 | 2.56 | -4.38 | -1.81 | -3.33 | -4.12 | 1,892 |
| 20261220/08 | 39 | 7 | 4.34 | 4.64 | 8.99 | 6.52 | -3.97 | 2,045 |
| 20261220/09 | 35 | 13 | 10.28 | -14.11 | -3.83 | -9.84 | -0.71 | 2,232 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 6.89 | -49.46 | -42.57 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Anthropic announces its own chip before 2028? | 5.83 | -33.00 | -27.17 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 1.97 | -19.00 | -17.03 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 5.21 | -20.80 | -15.59 |
| Teyonah Parris as Monica Rambeau? | 2.59 | -16.56 | -13.97 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.31 | -19.28 | -13.97 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 14.40 | -27.77 | -13.37 |
| Will the average Ornn B200 rental price in January 2027 be above $8.50? | 5.22 | 10.78 | 16.00 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 9.72 | 6.39 | 16.11 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 0.12 | 16.37 | 16.49 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.58 | 10.95 | 19.54 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 5.90 | 14.20 | 20.11 |
| Will 4 Jensen Huang affairs be reported by December 31? | 7.41 | 13.43 | 20.84 |
| Will Anthropic have the best AI model at the end of December 2026? | 2.41 | 37.83 | 40.24 |
| Will OpenAI have the best AI model at the end of December 2026? | 4.33 | 43.35 | 47.68 |