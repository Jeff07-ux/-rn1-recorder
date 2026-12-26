# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 179 (153.8 h of data).
- **Reward:** $1,181.27 (pessimistic $479.46, optimistic $1,778.84).
- **Fill PnL** (marked to mid): $-858.20 on 2,602 fills, $59,586 traded.
- **Net:** $323.07, pessimistic $-378.74. That is about $50 per day (pessimistic $-59).
- **Hours with a positive net:** 103 of 179.

- **Open inventory now:** $3,972.26 across 120 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $165.03, pessimistic $-536.78. Inventory at liquidation $3,814.22 against $3,972.26 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +6.46% (pessimistic -7.57%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 44 markets with about $5,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $128.14 (pessimistic $51.26, optimistic $191.15).
- **Fill PnL** (marked to mid): $-35.57 on 532 fills, $12,209 traded.
- **Net:** $92.58, pessimistic $15.69. That is about $107 per day (pessimistic $18).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/17 | 56 | 18 | 5.35 | -17.44 | -12.10 | -15.11 | -0.69 | 3,394 |
| 20261224/18 | 56 | 17 | 3.77 | 18.42 | 22.19 | 19.85 | +0.66 | 3,404 |
| 20261224/19 | 53 | 13 | 7.61 | -17.37 | -9.76 | -14.34 | -7.30 | 3,387 |
| 20261224/20 | 54 | 22 | 6.07 | -17.09 | -11.03 | -14.71 | +1.27 | 3,583 |
| 20261224/21 | 58 | 10 | 5.82 | -0.22 | 5.60 | 2.07 | +1.15 | 3,547 |
| 20261224/21 | 54 | 6 | 1.02 | 1.17 | 2.19 | 1.59 | -0.26 | 3,537 |
| 20261224/22 | 56 | 43 | 5.95 | 51.18 | 57.12 | 54.00 | -6.13 | 3,678 |
| 20261224/23 | 49 | 3 | 2.95 | 21.62 | 24.56 | 22.71 | -1.10 | 3,635 |
| 20261225/00 | 49 | 19 | 3.11 | -153.76 | -150.65 | -152.53 | -1.12 | 3,413 |
| 20261225/01 | 50 | 6 | 3.94 | 4.34 | 8.28 | 5.87 | -2.74 | 3,372 |
| 20261225/02 | 50 | 12 | 6.63 | -2.39 | 4.24 | 0.48 | -3.19 | 3,493 |
| 20261225/03 | 44 | 0 | 2.06 | -0.24 | 1.82 | 0.59 | +nan | 3,493 |
| 20261225/03 | 48 | 4 | 5.41 | 2.76 | 8.16 | 4.62 | -0.80 | 3,571 |
| 20261225/04 | 46 | 13 | 6.34 | -12.37 | -6.02 | -9.73 | -5.39 | 3,434 |
| 20261225/05 | 46 | 7 | 3.66 | 2.04 | 5.70 | 3.50 | +0.25 | 3,472 |
| 20261225/06 | 47 | 8 | 5.89 | -7.56 | -1.67 | -5.18 | -1.77 | 3,388 |
| 20261225/07 | 48 | 4 | 5.33 | -0.37 | 4.96 | 2.01 | -1.87 | 3,438 |
| 20261225/08 | 45 | 2 | 2.53 | -0.09 | 2.44 | 0.79 | +0.84 | 3,463 |
| 20261225/08 | 45 | 0 | 1.33 | -1.67 | -0.33 | -1.19 | +nan | 3,461 |
| 20261225/09 | 44 | 4 | 5.04 | -5.99 | -0.95 | -3.85 | -2.05 | 3,502 |
| 20261225/10 | 48 | 4 | 6.94 | -2.48 | 4.46 | 0.23 | -2.88 | 3,599 |
| 20261225/11 | 49 | 6 | 7.09 | -12.73 | -5.63 | -9.91 | +0.60 | 3,624 |
| 20261225/12 | 49 | 15 | 7.88 | 2.31 | 10.20 | 5.50 | -2.25 | 3,765 |
| 20261225/13 | 46 | 6 | 4.18 | 7.96 | 12.15 | 9.59 | +0.00 | 3,814 |
| 20261225/17 | 42 | 4 | 2.18 | 5.81 | 7.99 | 6.64 | +0.53 | 3,808 |
| 20261225/18 | 51 | 4 | 8.17 | -8.44 | -0.27 | -4.96 | -8.73 | 3,803 |
| 20261225/19 | 48 | 2 | 5.38 | -12.47 | -7.09 | -10.38 | -1.50 | 3,882 |
| 20261225/20 | 46 | 10 | 3.84 | 14.81 | 18.66 | 16.36 | +0.25 | 3,815 |
| 20261225/21 | 48 | 12 | 6.44 | -32.51 | -26.07 | -29.87 | -3.35 | 3,895 |
| 20261225/22 | 47 | 41 | 4.93 | -18.96 | -14.03 | -17.01 | -0.07 | 3,758 |
| 20261225/22 | 43 | 10 | 1.18 | 3.79 | 4.96 | 4.24 | +0.36 | 3,776 |
| 20261225/23 | 45 | 19 | 6.78 | 13.26 | 20.04 | 16.08 | +0.20 | 3,726 |
| 20261226/00 | 46 | 47 | 6.26 | 1.68 | 7.94 | 3.92 | -0.95 | 3,614 |
| 20261226/01 | 50 | 29 | 9.38 | -18.78 | -9.40 | -14.86 | -0.16 | 3,560 |
| 20261226/02 | 44 | 24 | 5.52 | 7.29 | 12.80 | 9.57 | -0.59 | 3,665 |
| 20261226/03 | 49 | 48 | 8.39 | 16.05 | 24.45 | 19.52 | -0.21 | 3,998 |
| 20261226/04 | 47 | 7 | 2.01 | 3.25 | 5.26 | 4.07 | -1.80 | 3,896 |
| 20261226/04 | 47 | 21 | 5.98 | -22.43 | -16.45 | -20.02 | -1.70 | 3,841 |
| 20261226/05 | 48 | 21 | 7.29 | 22.52 | 29.80 | 25.61 | -0.78 | 3,636 |
| 20261226/06 | 50 | 17 | 6.07 | -5.63 | 0.44 | -3.20 | -1.71 | 3,805 |
| 20261226/07 | 45 | 53 | 8.69 | -14.56 | -5.88 | -11.12 | -0.51 | 3,828 |
| 20261226/08 | 47 | 49 | 5.75 | -10.71 | -4.97 | -8.51 | +0.29 | 3,846 |
| 20261226/09 | 45 | 45 | 4.55 | 26.02 | 30.56 | 27.73 | +0.00 | 3,769 |
| 20261226/09 | 46 | 12 | 1.52 | 5.43 | 6.95 | 5.98 | +0.35 | 3,902 |
| 20261226/10 | 44 | 20 | 3.44 | -13.61 | -10.17 | -12.34 | -0.39 | 3,767 |
| 20261226/11 | 48 | 10 | 3.47 | 12.78 | 16.25 | 14.17 | -0.12 | 3,889 |
| 20261226/12 | 47 | 5 | 4.09 | -14.05 | -9.96 | -12.50 | -1.52 | 4,025 |
| 20261226/13 | 44 | 22 | 6.84 | 3.91 | 10.75 | 6.56 | -1.42 | 3,972 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Variational launch a token by December 31, 2026? | 16.66 | -128.23 | -111.57 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.88 | -62.44 | -51.55 |
| Will the median home value in the US be less than $403,000 on December 31? | 9.49 | -60.17 | -50.68 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Trump veto the chip export bill? | 17.06 | -56.13 | -39.07 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 3.45 | -42.40 | -38.95 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 14.40 | -46.68 | -32.28 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 10.79 | -42.70 | -31.91 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 28.00 | 11.90 | 39.89 |
| O/U 7.5 Rounds | 26.07 | 14.96 | 41.02 |
| Will Jake Paul win by decision? | 7.42 | 36.63 | 44.05 |
| Will Paul vs. Doumbe go the distance? | 4.13 | 41.45 | 45.59 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 12.57 | 34.12 | 46.70 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 2.86 | 51.30 | 54.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 25.73 | 47.78 | 73.50 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 18.90 | 63.29 | 82.19 |