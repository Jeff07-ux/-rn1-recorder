# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 49 (41.6 h of data).
- **Reward:** $327.59 (pessimistic $137.73, optimistic $502.50).
- **Fill PnL** (marked to mid): $-256.53 on 377 fills, $9,813 traded.
- **Net:** $71.06, pessimistic $-118.80. That is about $41 per day (pessimistic $-69).
- **Hours with a positive net:** 30 of 49.

- **Open inventory now:** $2,629.97 across 49 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $0.49, pessimistic $-189.37. Inventory at liquidation $2,559.40 against $2,629.97 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.42% (pessimistic -2.38%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 32 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $140.30 (pessimistic $61.04, optimistic $221.55).
- **Fill PnL** (marked to mid): $-185.89 on 204 fills, $4,718 traded.
- **Net:** $-45.60, pessimistic $-124.85. That is about $-54 per day (pessimistic $-147).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/16 | 38 | 0 | 1.41 | 2.77 | 4.18 | 3.32 | +nan | 291 |
| 20261219/16 | 37 | 7 | 7.85 | 3.10 | 10.95 | 6.35 | -0.58 | 273 |
| 20261219/17 | 40 | 6 | 14.15 | 6.81 | 20.96 | 12.16 | -0.97 | 302 |
| 20261219/18 | 37 | 12 | 9.10 | -10.89 | -1.79 | -7.19 | -0.09 | 657 |
| 20261219/19 | 36 | 10 | 12.08 | -21.34 | -9.27 | -18.26 | -0.31 | 738 |
| 20261219/20 | 36 | 2 | 10.14 | 2.28 | 12.42 | 7.08 | +0.38 | 787 |
| 20261219/21 | 38 | 3 | 7.79 | -1.80 | 5.99 | 1.47 | +1.60 | 861 |
| 20261219/21 | 37 | 3 | 5.01 | -3.05 | 1.96 | -0.90 | -0.11 | 909 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Anthropic announces its own chip before 2028? | 5.29 | -29.00 | -23.71 |
| US x Iran effective ceasefire continues through December 25, 2026? | 3.79 | -26.48 | -22.69 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 1.97 | -19.00 | -17.03 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.71 | -20.80 | -16.09 |
| Etched deal with a major AI lab announced before 2028? | 0.47 | -15.09 | -14.62 |
| Teyonah Parris as Monica Rambeau? | 2.59 | -16.56 | -13.97 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.87 | -17.15 | -12.29 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 12.02 | -0.08 | 11.95 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 9.27 | 2.96 | 12.23 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 7.46 | 5.44 | 12.90 |
| Will the average Ornn H100 rental price in January 2027 be above $2.70? | 2.80 | 10.75 | 13.55 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 10.93 | 4.96 | 15.88 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 5.90 | 14.20 | 20.11 |
| Will 4 Jensen Huang affairs be reported by December 31? | 4.44 | 18.57 | 23.01 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 9.89 | 15.15 | 25.04 |