# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 57 (48.7 h of data).
- **Reward:** $376.65 (pessimistic $156.97, optimistic $577.33).
- **Fill PnL** (marked to mid): $-254.36 on 481 fills, $12,895 traded.
- **Net:** $122.29, pessimistic $-97.38. That is about $60 per day (pessimistic $-48).
- **Hours with a positive net:** 34 of 57.

- **Open inventory now:** $2,644.95 across 52 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $48.42, pessimistic $-171.25. Inventory at liquidation $2,571.08 against $2,644.95 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.45% (pessimistic -1.95%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 41 markets with about $5,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $131.75 (pessimistic $54.60, optimistic $208.67).
- **Fill PnL** (marked to mid): $-138.36 on 243 fills, $6,352 traded.
- **Net:** $-6.61, pessimistic $-83.76. That is about $-8 per day (pessimistic $-99).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/22 | 36 | 0 | 8.92 | 4.84 | 13.75 | 8.61 | +nan | 914 |
| 20261219/23 | 33 | 1 | 7.78 | -2.97 | 4.81 | 0.55 | +0.50 | 923 |
| 20261220/00 | 37 | 11 | 7.25 | -6.38 | 0.88 | -3.24 | -1.04 | 1,183 |
| 20261220/01 | 37 | 7 | 8.02 | -23.46 | -15.45 | -20.16 | -3.35 | 1,304 |
| 20261220/02 | 32 | 9 | 5.56 | 8.15 | 13.71 | 10.29 | +0.85 | 1,370 |
| 20261220/02 | 31 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 1,370 |
| 20261220/03 | 31 | 10 | 3.85 | -12.98 | -9.13 | -11.52 | -1.88 | 1,444 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Anthropic announces its own chip before 2028? | 5.56 | -31.00 | -25.44 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 1.97 | -19.00 | -17.03 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 6.36 | -23.04 | -16.68 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 5.02 | -20.80 | -15.78 |
| Teyonah Parris as Monica Rambeau? | 2.59 | -16.56 | -13.97 |
| US x Iran effective ceasefire continues through December 25, 2026? | 3.93 | -17.47 | -13.54 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 14.40 | -27.77 | -13.37 |
| Will the average Ornn H100 rental price in January 2027 be above $2.70? | 3.50 | 10.75 | 14.25 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 8.83 | 6.39 | 15.21 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 5.90 | 14.20 | 20.11 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.63 | 16.92 | 24.55 |
| Will OpenAI have the best AI model at the end of December 2026? | 3.60 | 21.34 | 24.95 |
| Will 4 Jensen Huang affairs be reported by December 31? | 5.81 | 20.30 | 26.11 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 14.89 | 12.12 | 27.01 |
| Will Anthropic have the best AI model at the end of December 2026? | 1.51 | 28.48 | 30.00 |