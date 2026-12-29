# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 278 (239.6 h of data).
- **Reward:** $1,714.91 (pessimistic $732.48, optimistic $2,520.38).
- **Fill PnL** (marked to mid): $-763.83 on 2,694 fills, $47,625 traded.
- **Net:** $951.09, pessimistic $-31.35. That is about $95 per day (pessimistic $-3).
- **Hours with a positive net:** 163 of 278.

- **Open inventory now:** $4,414.45 across 157 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $566.28, pessimistic $-416.16. Inventory at liquidation $4,029.64 against $4,414.45 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +19.02% (pessimistic -0.63%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 32 markets with about $3,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.4 h of data).
- **Reward:** $99.10 (pessimistic $38.34, optimistic $141.12).
- **Fill PnL** (marked to mid): $-19.31 on 125 fills, $2,177 traded.
- **Net:** $79.79, pessimistic $19.03. That is about $89 per day (pessimistic $21).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/17 | 34 | 18 | 3.37 | 10.19 | 13.56 | 11.43 | -0.31 | 4,554 |
| 20261227/18 | 36 | 24 | 2.18 | -20.53 | -18.35 | -19.68 | +0.57 | 4,536 |
| 20261227/19 | 37 | 16 | 2.01 | -28.55 | -26.54 | -27.71 | -1.46 | 4,482 |
| 20261227/20 | 41 | 8 | 2.01 | 29.67 | 31.68 | 30.41 | -0.39 | 4,522 |
| 20261227/20 | 36 | 2 | 0.74 | 7.38 | 8.12 | 7.67 | +0.77 | 4,545 |
| 20261227/21 | 44 | 13 | 3.75 | 11.07 | 14.81 | 12.54 | +0.02 | 4,492 |
| 20261227/22 | 38 | 4 | 2.27 | 1.09 | 3.36 | 1.93 | -1.88 | 4,504 |
| 20261227/23 | 32 | 6 | 2.24 | -11.19 | -8.95 | -10.34 | -1.26 | 4,431 |
| 20261228/00 | 32 | 12 | 2.06 | -3.91 | -1.85 | -3.18 | -0.34 | 4,527 |
| 20261228/01 | 35 | 6 | 2.68 | -3.61 | -0.93 | -2.66 | +0.42 | 4,454 |
| 20261228/02 | 31 | 2 | 0.46 | -2.98 | -2.52 | -2.82 | -0.50 | 4,435 |
| 20261228/08 | 29 | 29 | 3.57 | -27.90 | -24.33 | -26.69 | -0.41 | 4,401 |
| 20261228/09 | 31 | 7 | 4.60 | -11.66 | -7.05 | -10.27 | +0.43 | 4,470 |
| 20261228/10 | 31 | 11 | 4.30 | 3.65 | 7.95 | 5.07 | +1.58 | 4,474 |
| 20261228/11 | 33 | 13 | 7.95 | -0.77 | 7.18 | 1.95 | +0.18 | 4,492 |
| 20261228/12 | 32 | 12 | 4.21 | 19.77 | 23.98 | 21.37 | -0.18 | 4,499 |
| 20261228/13 | 31 | 5 | 1.76 | -9.28 | -7.51 | -8.66 | -3.32 | 4,275 |
| 20261228/13 | 32 | 1 | 0.37 | 1.55 | 1.92 | 1.70 | +0.50 | 4,269 |
| 20261228/14 | 36 | 5 | 1.39 | 3.26 | 4.64 | 3.78 | +2.87 | 4,287 |
| 20261228/15 | 39 | 14 | 3.62 | 33.87 | 37.50 | 35.38 | -1.84 | 4,359 |
| 20261228/16 | 37 | 10 | 3.10 | -46.28 | -43.18 | -45.04 | +0.10 | 4,350 |
| 20261228/17 | 40 | 6 | 7.11 | 6.28 | 13.39 | 8.96 | -1.26 | 4,308 |
| 20261228/18 | 40 | 7 | 4.40 | -10.88 | -6.48 | -9.26 | -1.89 | 4,343 |
| 20261228/19 | 38 | 1 | 1.74 | 6.85 | 8.60 | 7.62 | -2.50 | 4,343 |
| 20261228/19 | 39 | 11 | 9.03 | -9.56 | -0.52 | -5.75 | -2.77 | 4,352 |
| 20261228/20 | 35 | 7 | 6.27 | 3.57 | 9.85 | 6.03 | -3.12 | 4,428 |
| 20261228/21 | 35 | 10 | 6.80 | 4.76 | 11.56 | 7.45 | -0.88 | 4,443 |
| 20261228/22 | 34 | 9 | 7.83 | 6.45 | 14.27 | 9.73 | -0.14 | 4,372 |
| 20261228/23 | 31 | 12 | 6.34 | 1.01 | 7.35 | 3.81 | -1.19 | 4,432 |
| 20261229/00 | 29 | 8 | 3.42 | 0.10 | 3.51 | 1.31 | +0.53 | 4,504 |
| 20261229/00 | 26 | 1 | 2.41 | 0.95 | 3.37 | 1.93 | -0.00 | 4,495 |
| 20261229/01 | 28 | 5 | 3.24 | -4.30 | -1.06 | -3.02 | -4.40 | 4,553 |
| 20261229/02 | 28 | 12 | 2.25 | -4.88 | -2.62 | -4.05 | -1.87 | 4,465 |
| 20261229/03 | 30 | 1 | 2.73 | 0.67 | 3.40 | 1.59 | +1.50 | 4,431 |
| 20261229/04 | 33 | 10 | 12.52 | 5.58 | 18.10 | 10.62 | -0.67 | 4,596 |
| 20261229/05 | 35 | 5 | 7.66 | 0.14 | 7.79 | 3.03 | +0.37 | 4,621 |
| 20261229/05 | 33 | 0 | 0.20 | 0.20 | 0.40 | 0.28 | +nan | 4,621 |
| 20261229/06 | 37 | 8 | 5.02 | -7.48 | -2.46 | -6.09 | -2.75 | 4,606 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be less than $403,000 on December 31? | 15.09 | -77.90 | -62.81 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -47.63 | -37.67 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 11.64 | -40.80 | -29.16 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 5.00 | -32.75 | -27.76 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.42 | -26.00 | -21.58 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 1.50 | -20.87 | -19.37 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 1.45 | 35.16 | 36.61 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 48.56 | -7.16 | 41.40 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 38.50 | 3.19 | 41.69 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 14.72 | 30.94 | 45.66 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 16.07 | 34.75 | 50.82 |
| Will Paul vs. Doumbe go the distance? | 8.14 | 62.57 | 70.71 |