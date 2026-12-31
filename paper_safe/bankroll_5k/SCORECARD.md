# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 316 (272.1 h of data).
- **Reward:** $1,797.31 (pessimistic $764.11, optimistic $2,638.56).
- **Fill PnL** (marked to mid): $-707.27 on 2,897 fills, $52,110 traded.
- **Net:** $1,090.04, pessimistic $56.85. That is about $96 per day (pessimistic $5).
- **Hours with a positive net:** 189 of 316.

- **Open inventory now:** $4,671.80 across 168 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $757.34, pessimistic $-275.85. Inventory at liquidation $4,339.10 against $4,671.80 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +21.80% (pessimistic +1.14%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 38 markets with about $4,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $63.65 (pessimistic $24.50, optimistic $91.12).
- **Fill PnL** (marked to mid): $51.10 on 173 fills, $3,700 traded.
- **Net:** $114.75, pessimistic $75.60. That is about $132 per day (pessimistic $87).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/07 | 38 | 9 | 5.12 | 1.02 | 6.14 | 2.86 | +0.45 | 4,549 |
| 20261229/08 | 36 | 1 | 3.11 | 3.60 | 6.71 | 4.67 | -1.50 | 4,507 |
| 20261229/09 | 31 | 0 | 2.08 | 1.32 | 3.40 | 2.34 | +nan | 4,508 |
| 20261229/10 | 36 | 0 | 1.78 | -3.07 | -1.29 | -2.42 | +nan | 4,505 |
| 20261229/11 | 34 | 3 | 1.10 | -0.79 | 0.30 | -0.50 | -0.32 | 4,554 |
| 20261229/18 | 23 | 5 | 0.98 | -5.20 | -4.22 | -4.89 | +0.94 | 4,501 |
| 20261229/19 | 25 | 6 | 1.94 | -14.29 | -12.35 | -13.57 | -1.25 | 4,421 |
| 20261229/20 | 30 | 0 | 2.40 | 5.76 | 8.16 | 6.75 | +nan | 4,427 |
| 20261229/21 | 29 | 1 | 1.65 | -4.18 | -2.53 | -3.56 | +1.50 | 4,424 |
| 20261229/22 | 32 | 1 | 3.21 | -0.69 | 2.51 | 0.49 | +2.50 | 4,414 |
| 20261229/23 | 30 | 3 | 1.42 | 0.48 | 1.90 | 1.01 | -0.38 | 4,497 |
| 20261229/23 | 28 | 4 | 1.07 | -5.20 | -4.12 | -4.79 | -0.24 | 4,561 |
| 20261230/00 | 28 | 1 | 0.78 | -1.11 | -0.33 | -0.77 | +0.50 | 4,558 |
| 20261230/01 | 31 | 4 | 1.60 | -3.88 | -2.27 | -3.32 | -0.75 | 4,690 |
| 20261230/02 | 32 | 3 | 1.32 | 4.29 | 5.61 | 4.77 | -1.95 | 4,673 |
| 20261230/03 | 39 | 0 | 2.75 | 0.67 | 3.41 | 1.77 | +nan | 4,673 |
| 20261230/04 | 37 | 5 | 1.55 | -0.54 | 1.02 | 0.01 | -2.11 | 4,619 |
| 20261230/04 | 33 | 0 | 0.08 | 0.00 | 0.08 | 0.03 | +nan | 4,619 |
| 20261230/05 | 37 | 4 | 2.30 | 11.95 | 14.25 | 12.80 | -1.60 | 4,633 |
| 20261230/06 | 34 | 0 | 0.94 | -3.38 | -2.45 | -3.02 | +nan | 4,630 |
| 20261230/07 | 32 | 1 | 1.04 | 1.14 | 2.17 | 1.54 | +1.00 | 4,534 |
| 20261230/08 | 35 | 3 | 2.10 | 2.17 | 4.27 | 3.04 | -0.17 | 4,529 |
| 20261230/09 | 34 | 2 | 1.37 | 0.95 | 2.32 | 1.45 | +3.00 | 4,534 |
| 20261230/10 | 33 | 0 | 0.44 | -2.07 | -1.63 | -1.92 | +nan | 4,532 |
| 20261230/10 | 35 | 0 | 0.64 | -20.34 | -19.70 | -20.13 | +nan | 4,512 |
| 20261230/11 | 34 | 1 | 1.21 | 4.14 | 5.35 | 4.60 | -15.00 | 4,487 |
| 20261230/12 | 34 | 8 | 2.23 | 1.75 | 3.99 | 2.53 | +0.75 | 4,411 |
| 20261230/13 | 33 | 8 | 2.22 | -11.84 | -9.62 | -11.01 | -4.28 | 4,464 |
| 20261230/14 | 38 | 3 | 2.15 | 3.25 | 5.40 | 4.08 | -0.28 | 4,430 |
| 20261230/15 | 28 | 12 | 2.87 | 13.57 | 16.44 | 14.84 | -1.08 | 4,519 |
| 20261230/15 | 27 | 0 | 0.58 | 3.93 | 4.51 | 4.16 | +nan | 4,523 |
| 20261230/16 | 28 | 7 | 3.57 | 26.83 | 30.40 | 28.38 | -1.80 | 4,445 |
| 20261230/17 | 27 | 11 | 2.61 | -12.12 | -9.52 | -11.14 | -1.67 | 4,470 |
| 20261230/18 | 28 | 4 | 2.37 | 1.49 | 3.85 | 2.65 | +0.15 | 4,499 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be less than $403,000 on December 31? | 15.09 | -77.90 | -62.81 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -47.63 | -37.67 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 5.02 | -33.14 | -28.12 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 12.12 | -35.85 | -23.73 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.42 | -26.00 | -21.58 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 1.50 | -20.87 | -19.37 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 1.45 | 35.16 | 36.61 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 38.61 | -1.61 | 37.00 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 48.57 | -7.26 | 41.32 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 14.72 | 30.94 | 45.66 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 16.07 | 34.75 | 50.82 |
| Will the Ornn RTX 6000 Index be between $1.25 and $1.50 on December 31, 2026? | 8.88 | 46.89 | 55.77 |
| Will Paul vs. Doumbe go the distance? | 8.14 | 62.57 | 70.71 |