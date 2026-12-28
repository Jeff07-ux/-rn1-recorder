# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 239 (205.9 h of data).
- **Reward:** $1,564.54 (pessimistic $675.57, optimistic $2,306.35).
- **Fill PnL** (marked to mid): $-706.39 on 2,440 fills, $43,168 traded.
- **Net:** $858.15, pessimistic $-30.82. That is about $100 per day (pessimistic $-4).
- **Hours with a positive net:** 139 of 239.

- **Open inventory now:** $4,527.28 across 139 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $443.40, pessimistic $-445.57. Inventory at liquidation $4,112.53 against $4,527.28 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +17.16% (pessimistic -0.62%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 32 markets with about $3,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $54.48 (pessimistic $20.69, optimistic $74.46).
- **Fill PnL** (marked to mid): $80.04 on 268 fills, $4,248 traded.
- **Net:** $134.53, pessimistic $100.73. That is about $156 per day (pessimistic $117).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/05 | 40 | 20 | 6.40 | 19.82 | 26.22 | 22.44 | -0.65 | 4,353 |
| 20261226/06 | 36 | 4 | 3.64 | -0.74 | 2.90 | 0.79 | +1.49 | 4,444 |
| 20261226/07 | 30 | 24 | 4.25 | -6.75 | -2.50 | -5.07 | -2.98 | 4,548 |
| 20261226/08 | 32 | 18 | 3.66 | -14.44 | -10.78 | -12.89 | -1.03 | 4,473 |
| 20261226/09 | 33 | 11 | 1.81 | 6.67 | 8.48 | 7.40 | -0.35 | 4,289 |
| 20261226/09 | 32 | 5 | 1.36 | -2.12 | -0.75 | -1.59 | +0.72 | 4,358 |
| 20261226/10 | 28 | 3 | 2.67 | -5.27 | -2.60 | -4.14 | -1.00 | 4,417 |
| 20261226/11 | 36 | 9 | 2.83 | 3.70 | 6.54 | 4.80 | -0.05 | 4,327 |
| 20261226/12 | 32 | 7 | 3.27 | -0.03 | 3.24 | 1.30 | -0.00 | 4,348 |
| 20261226/13 | 32 | 13 | 2.69 | 9.60 | 12.29 | 10.68 | -2.24 | 4,353 |
| 20261226/14 | 36 | 18 | 4.41 | -11.67 | -7.26 | -9.77 | -0.98 | 4,392 |
| 20261226/15 | 30 | 0 | 0.50 | -0.37 | 0.13 | -0.18 | +nan | 4,392 |
| 20261226/15 | 34 | 6 | 3.18 | -9.81 | -6.62 | -8.53 | -2.48 | 4,404 |
| 20261226/16 | 34 | 8 | 2.73 | -6.89 | -4.16 | -5.82 | -2.25 | 4,575 |
| 20261226/17 | 36 | 13 | 3.90 | 5.79 | 9.69 | 7.36 | -0.62 | 4,758 |
| 20261226/18 | 36 | 9 | 2.92 | -19.59 | -16.67 | -18.35 | -0.47 | 4,697 |
| 20261226/19 | 33 | 21 | 3.36 | 22.78 | 26.15 | 24.32 | -0.31 | 4,633 |
| 20261226/20 | 31 | 6 | 1.37 | -0.47 | 0.89 | 0.09 | -2.96 | 4,645 |
| 20261226/23 | 36 | 3 | 1.19 | -3.38 | -2.20 | -2.94 | -3.63 | 4,641 |
| 20261227/00 | 33 | 0 | 3.09 | -1.14 | 1.95 | -0.41 | +nan | 4,640 |
| 20261227/01 | 31 | 2 | 3.65 | 0.75 | 4.40 | 1.47 | -0.16 | 4,700 |
| 20261227/02 | 33 | 6 | 1.46 | 8.46 | 9.92 | 9.03 | +0.37 | 4,557 |
| 20261227/03 | 33 | 7 | 1.90 | -3.59 | -1.69 | -2.88 | -0.49 | 4,558 |
| 20261227/04 | 37 | 4 | 1.62 | -35.22 | -33.60 | -34.59 | -3.83 | 4,604 |
| 20261227/04 | 34 | 0 | 0.71 | 5.22 | 5.94 | 5.50 | +nan | 4,610 |
| 20261227/05 | 33 | 12 | 2.38 | 18.34 | 20.73 | 19.25 | +0.15 | 4,561 |
| 20261227/06 | 33 | 5 | 1.86 | 3.47 | 5.33 | 4.19 | -2.07 | 4,589 |
| 20261227/07 | 32 | 0 | 1.08 | 1.47 | 2.54 | 1.88 | +nan | 4,590 |
| 20261227/08 | 35 | 5 | 3.19 | 4.53 | 7.72 | 5.63 | -0.88 | 4,589 |
| 20261227/09 | 34 | 9 | 1.48 | 1.78 | 3.26 | 2.44 | -1.88 | 4,588 |
| 20261227/09 | 29 | 0 | 0.13 | 0.00 | 0.13 | 0.06 | +nan | 4,588 |
| 20261227/10 | 36 | 5 | 1.64 | 6.20 | 7.84 | 6.89 | -5.70 | 4,575 |
| 20261227/11 | 37 | 12 | 2.20 | -2.65 | -0.45 | -1.73 | -0.81 | 4,505 |
| 20261227/12 | 37 | 34 | 5.86 | 22.13 | 27.99 | 24.16 | +0.94 | 4,648 |
| 20261227/13 | 36 | 21 | 4.22 | 0.93 | 5.15 | 2.51 | +0.86 | 4,663 |
| 20261227/14 | 37 | 18 | 1.92 | 13.08 | 15.01 | 13.85 | +0.58 | 4,592 |
| 20261227/15 | 32 | 12 | 1.85 | -1.40 | 0.46 | -0.60 | -1.66 | 4,592 |
| 20261227/15 | 33 | 13 | 1.45 | -6.59 | -5.14 | -6.05 | -1.40 | 4,602 |
| 20261227/16 | 34 | 19 | 3.89 | 18.28 | 22.18 | 19.67 | -1.21 | 4,523 |
| 20261227/17 | 34 | 18 | 3.37 | 10.19 | 13.56 | 11.43 | -0.31 | 4,554 |
| 20261227/18 | 36 | 24 | 2.18 | -20.53 | -18.35 | -19.68 | +0.57 | 4,536 |
| 20261227/19 | 37 | 16 | 2.01 | -28.55 | -26.54 | -27.71 | -1.46 | 4,482 |
| 20261227/20 | 41 | 8 | 2.01 | 29.67 | 31.68 | 30.41 | -0.39 | 4,522 |
| 20261227/20 | 36 | 2 | 0.74 | 7.38 | 8.12 | 7.67 | +0.77 | 4,545 |
| 20261227/21 | 44 | 13 | 3.75 | 11.07 | 14.81 | 12.54 | +0.02 | 4,492 |
| 20261227/22 | 38 | 4 | 2.27 | 1.09 | 3.36 | 1.93 | -1.88 | 4,504 |
| 20261227/23 | 32 | 6 | 2.24 | -11.19 | -8.95 | -10.34 | -1.26 | 4,431 |
| 20261228/00 | 32 | 12 | 2.06 | -3.91 | -1.85 | -3.18 | -0.34 | 4,527 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be less than $403,000 on December 31? | 15.09 | -77.90 | -62.81 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -47.63 | -37.67 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 4.93 | -32.75 | -27.82 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 11.12 | -36.40 | -25.28 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.42 | -26.00 | -21.58 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 1.50 | -20.87 | -19.37 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 1.45 | 35.16 | 36.61 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 28.65 | 11.11 | 39.76 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 14.72 | 30.94 | 45.66 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 36.98 | 9.75 | 46.74 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.80 | 36.12 | 51.93 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 43.25 | 9.07 | 52.32 |
| Will Paul vs. Doumbe go the distance? | 8.14 | 62.57 | 70.71 |