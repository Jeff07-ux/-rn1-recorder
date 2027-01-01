# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 350 (300.9 h of data).
- **Reward:** $1,899.19 (pessimistic $800.41, optimistic $2,784.99).
- **Fill PnL** (marked to mid): $-872.83 on 3,121 fills, $57,782 traded.
- **Net:** $1,026.36, pessimistic $-72.42. That is about $82 per day (pessimistic $-6).
- **Hours with a positive net:** 205 of 350.

- **Open inventory now:** $4,570.14 across 177 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $746.10, pessimistic $-352.68. Inventory at liquidation $4,289.88 against $4,570.14 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +20.53% (pessimistic -1.45%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 35 markets with about $3,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.7 h of data).
- **Reward:** $81.89 (pessimistic $29.20, optimistic $119.62).
- **Fill PnL** (marked to mid): $-109.23 on 193 fills, $4,751 traded.
- **Net:** $-27.35, pessimistic $-80.03. That is about $-33 per day (pessimistic $-97).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/19 | 28 | 2 | 1.80 | -4.86 | -3.06 | -4.21 | -8.00 | 4,500 |
| 20261230/20 | 31 | 9 | 1.51 | -6.48 | -4.97 | -5.99 | -1.25 | 4,549 |
| 20261230/21 | 29 | 2 | 0.70 | 2.39 | 3.08 | 2.67 | -0.31 | 4,571 |
| 20261231/00 | 35 | 17 | 1.72 | -1.04 | 0.67 | -0.46 | +0.58 | 4,517 |
| 20261231/01 | 34 | 7 | 3.25 | 39.47 | 42.72 | 40.90 | -1.69 | 4,497 |
| 20261231/02 | 38 | 7 | 1.16 | -6.92 | -5.77 | -6.49 | +0.91 | 4,516 |
| 20261231/03 | 36 | 1 | 2.52 | 3.60 | 6.12 | 4.59 | +1.00 | 4,556 |
| 20261231/04 | 37 | 8 | 5.42 | 7.16 | 12.58 | 9.18 | +0.51 | 4,580 |
| 20261231/05 | 33 | 16 | 4.53 | -10.16 | -5.63 | -8.54 | +0.33 | 4,610 |
| 20261231/05 | 34 | 1 | 2.19 | 3.85 | 6.04 | 4.66 | -0.00 | 4,597 |
| 20261231/06 | 36 | 13 | 5.96 | 5.10 | 11.07 | 7.66 | -0.67 | 4,561 |
| 20261231/07 | 38 | 6 | 5.13 | -2.59 | 2.54 | -0.67 | -0.29 | 4,584 |
| 20261231/08 | 35 | 15 | 3.55 | 12.34 | 15.89 | 13.54 | +0.14 | 4,714 |
| 20261231/09 | 38 | 15 | 3.79 | -1.43 | 2.36 | -0.19 | -0.53 | 4,672 |
| 20261231/10 | 38 | 5 | 2.79 | 0.02 | 2.82 | 1.01 | -0.84 | 4,661 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be less than $403,000 on December 31? | 15.09 | -77.90 | -62.81 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -47.63 | -37.67 |
| Will the Ornn RTX 6000 Index be between $1.25 and $1.50 on December 31, 2026? | 12.02 | -46.24 | -34.22 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 5.04 | -33.14 | -28.10 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.42 | -26.00 | -21.58 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 12.07 | -31.93 | -19.86 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 1.45 | 35.16 | 36.61 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 38.61 | -1.61 | 37.00 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 48.57 | -7.26 | 41.32 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 14.72 | 30.94 | 45.66 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 16.07 | 34.75 | 50.82 |
| Will Paul vs. Doumbe go the distance? | 8.14 | 62.57 | 70.71 |