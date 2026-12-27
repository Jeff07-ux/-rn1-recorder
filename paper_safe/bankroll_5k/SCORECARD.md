# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 232 (199.8 h of data).
- **Reward:** $1,549.47 (pessimistic $669.81, optimistic $2,284.58).
- **Fill PnL** (marked to mid): $-711.96 on 2,379 fills, $42,308 traded.
- **Net:** $837.51, pessimistic $-42.15. That is about $101 per day (pessimistic $-5).
- **Hours with a positive net:** 135 of 232.

- **Open inventory now:** $4,535.67 across 138 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $515.67, pessimistic $-363.99. Inventory at liquidation $4,213.83 against $4,535.67 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +16.75% (pessimistic -0.84%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 36 markets with about $4,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $53.67 (pessimistic $19.28, optimistic $70.14).
- **Fill PnL** (marked to mid): $39.89 on 235 fills, $4,000 traded.
- **Net:** $93.56, pessimistic $59.17. That is about $109 per day (pessimistic $69).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/23 | 37 | 17 | 6.64 | -16.26 | -9.61 | -13.66 | -0.70 | 4,245 |
| 20261226/00 | 34 | 15 | 4.98 | 12.61 | 17.59 | 14.66 | -1.08 | 4,218 |
| 20261226/01 | 41 | 16 | 7.17 | -22.52 | -15.35 | -19.55 | -0.59 | 4,219 |
| 20261226/02 | 34 | 12 | 7.34 | -5.02 | 2.32 | -1.48 | -0.29 | 4,230 |
| 20261226/03 | 34 | 20 | 5.76 | -4.19 | 1.57 | -1.84 | -0.81 | 4,306 |
| 20261226/04 | 33 | 7 | 1.23 | 0.93 | 2.16 | 1.43 | -2.09 | 4,373 |
| 20261226/04 | 33 | 27 | 3.70 | -3.04 | 0.66 | -1.48 | -0.82 | 4,376 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be less than $403,000 on December 31? | 15.09 | -75.26 | -60.17 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -47.63 | -37.67 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 4.92 | -32.75 | -27.83 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 10.18 | -36.25 | -26.07 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.42 | -26.00 | -21.58 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 1.50 | -20.87 | -19.37 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 1.45 | 35.16 | 36.61 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 28.58 | 11.10 | 39.68 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 13.46 | 30.17 | 43.63 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 14.72 | 30.92 | 45.63 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 36.91 | 15.68 | 52.59 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 43.25 | 14.03 | 57.28 |
| Will Paul vs. Doumbe go the distance? | 8.14 | 62.57 | 70.71 |