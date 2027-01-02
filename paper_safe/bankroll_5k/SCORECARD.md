# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 365 (314.1 h of data).
- **Reward:** $1,937.19 (pessimistic $816.60, optimistic $2,838.59).
- **Fill PnL** (marked to mid): $-950.22 on 3,265 fills, $61,639 traded.
- **Net:** $986.97, pessimistic $-133.62. That is about $75 per day (pessimistic $-10).
- **Hours with a positive net:** 212 of 365.

- **Open inventory now:** $4,624.90 across 181 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $730.44, pessimistic $-390.15. Inventory at liquidation $4,368.37 against $4,624.90 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +19.74% (pessimistic -2.67%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 34 markets with about $3,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $80.99 (pessimistic $31.90, optimistic $119.94).
- **Fill PnL** (marked to mid): $-142.07 on 252 fills, $6,583 traded.
- **Net:** $-61.08, pessimistic $-110.16. That is about $-72 per day (pessimistic $-130).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/11 | 39 | 2 | 2.55 | -42.30 | -39.75 | -41.35 | -2.32 | 4,594 |
| 20261231/12 | 39 | 9 | 2.67 | -5.24 | -2.57 | -4.18 | -0.73 | 4,685 |
| 20261231/13 | 40 | 7 | 3.08 | -8.01 | -4.94 | -6.91 | -1.53 | 4,642 |
| 20261231/14 | 34 | 1 | 1.48 | -1.09 | 0.39 | -0.67 | +0.50 | 4,592 |
| 20261231/15 | 36 | 1 | 1.42 | -9.41 | -7.99 | -9.01 | +1.00 | 4,671 |
| 20261231/16 | 32 | 0 | 0.65 | -9.35 | -8.70 | -9.18 | +nan | 4,662 |
| 20261231/16 | 34 | 2 | 0.87 | -4.28 | -3.41 | -4.01 | -0.56 | 4,710 |
| 20261231/17 | 35 | 2 | 2.04 | 14.41 | 16.45 | 15.14 | +1.00 | 4,703 |
| 20261231/18 | 35 | 2 | 2.44 | 8.93 | 11.36 | 9.93 | -1.50 | 4,701 |
| 20261231/19 | 34 | 3 | 0.38 | -5.97 | -5.59 | -5.82 | -2.30 | 4,704 |
| 20261231/20 | 37 | 6 | 4.03 | 61.56 | 65.59 | 62.99 | -0.51 | 4,761 |
| 20261231/21 | 32 | 2 | 3.53 | -35.01 | -31.48 | -33.48 | +1.19 | 4,721 |
| 20261231/21 | 28 | 0 | 0.13 | -1.90 | -1.77 | -1.85 | +nan | 4,719 |
| 20261231/22 | 33 | 4 | 5.10 | 2.66 | 7.76 | 4.46 | +0.26 | 4,802 |
| 20261231/23 | 31 | 17 | 5.67 | -25.10 | -19.43 | -23.16 | +0.65 | 4,716 |
| 20270101/00 | 31 | 16 | 4.85 | -7.86 | -3.01 | -6.14 | -1.20 | 4,556 |
| 20270101/01 | 34 | 6 | 2.57 | 12.20 | 14.77 | 12.96 | +0.39 | 4,589 |
| 20270101/02 | 34 | 1 | 2.43 | -22.74 | -20.32 | -21.88 | -0.50 | 4,559 |
| 20270101/03 | 32 | 3 | 0.71 | 0.15 | 0.85 | 0.44 | -2.50 | 4,559 |
| 20270101/09 | 29 | 3 | 0.60 | -19.15 | -18.55 | -18.96 | -0.81 | 4,611 |
| 20270101/10 | 30 | 17 | 3.41 | 0.10 | 3.51 | 1.19 | +0.26 | 4,638 |
| 20270101/11 | 29 | 1 | 2.42 | 1.06 | 3.48 | 1.60 | -2.50 | 4,594 |
| 20270101/12 | 32 | 3 | 1.93 | 1.69 | 3.62 | 2.40 | +1.29 | 4,614 |
| 20270101/13 | 33 | 3 | 1.15 | -6.25 | -5.10 | -5.82 | +2.00 | 4,599 |
| 20270101/14 | 34 | 5 | 3.49 | -17.90 | -14.41 | -16.67 | -0.33 | 4,599 |
| 20270101/15 | 29 | 2 | 1.85 | 7.16 | 9.01 | 7.88 | +0.82 | 4,546 |
| 20270101/15 | 33 | 16 | 6.20 | 10.60 | 16.81 | 12.99 | -0.70 | 4,562 |
| 20270101/16 | 36 | 16 | 7.81 | -6.75 | 1.05 | -3.98 | -0.08 | 4,565 |
| 20270101/17 | 34 | 10 | 6.22 | -4.06 | 2.16 | -1.79 | -0.31 | 4,578 |
| 20270101/18 | 37 | 14 | 4.73 | -19.82 | -15.08 | -18.05 | -0.32 | 4,688 |
| 20270101/19 | 35 | 6 | 4.80 | -3.65 | 1.15 | -1.89 | +0.16 | 4,628 |
| 20270101/20 | 34 | 15 | 3.98 | -12.42 | -8.43 | -10.98 | -0.27 | 4,549 |
| 20270101/20 | 35 | 24 | 3.92 | -17.85 | -13.93 | -16.47 | -0.32 | 4,570 |
| 20270101/21 | 34 | 62 | 10.29 | 28.26 | 38.55 | 32.31 | -0.30 | 4,653 |
| 20270101/22 | 34 | 26 | 3.64 | -32.44 | -28.79 | -31.20 | -0.32 | 4,565 |
| 20270101/23 | 31 | 6 | 2.02 | -45.91 | -43.89 | -45.13 | -2.41 | 4,544 |
| 20270102/00 | 29 | 11 | 1.86 | -9.41 | -7.55 | -8.53 | -4.02 | 4,612 |
| 20270102/01 | 27 | 4 | 2.20 | -38.25 | -36.05 | -37.31 | -2.29 | 4,591 |
| 20270102/02 | 28 | 0 | 0.21 | 19.80 | 20.01 | 19.89 | +nan | 4,611 |
| 20270102/02 | 30 | 0 | 0.98 | -5.06 | -4.08 | -4.66 | +nan | 4,606 |
| 20270102/03 | 34 | 1 | 1.25 | 5.13 | 6.38 | 5.61 | -1.15 | 4,640 |
| 20270102/04 | 28 | 4 | 2.19 | -3.94 | -1.75 | -2.85 | -0.42 | 4,700 |
| 20270102/05 | 28 | 4 | 1.21 | -2.88 | -1.67 | -2.38 | -0.35 | 4,639 |
| 20270102/06 | 29 | 6 | 3.34 | 1.90 | 5.24 | 3.62 | +0.41 | 4,701 |
| 20270102/07 | 25 | 4 | 1.34 | 11.60 | 12.94 | 12.21 | -0.59 | 4,614 |
| 20270102/07 | 28 | 1 | 1.40 | -0.90 | 0.50 | -0.36 | -0.50 | 4,618 |
| 20270102/08 | 31 | 12 | 2.36 | 5.95 | 8.31 | 6.94 | +0.32 | 4,675 |
| 20270102/09 | 34 | 3 | 3.69 | -11.23 | -7.54 | -9.37 | +0.08 | 4,625 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be less than $403,000 on December 31? | 15.09 | -77.90 | -62.81 |
| Will Tesla deliver between 500000 and 525000 vehicles in Q4 2026 | 2.22 | -42.58 | -40.36 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -47.63 | -37.67 |
| Will the Ornn RTX 6000 Index be between $1.25 and $1.50 on December 31, 2026? | 12.02 | -46.24 | -34.22 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 5.04 | -33.52 | -28.47 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.42 | -26.00 | -21.58 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 1.45 | 35.16 | 36.61 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 48.57 | -7.26 | 41.32 |
| Israel x Iran ceasefire continues through January 2, 2027? | 16.43 | 26.01 | 42.44 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 14.72 | 30.94 | 45.66 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 16.07 | 34.75 | 50.82 |
| Will Paul vs. Doumbe go the distance? | 8.14 | 62.57 | 70.71 |