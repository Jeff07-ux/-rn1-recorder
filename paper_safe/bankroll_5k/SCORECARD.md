# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 270 (232.2 h of data).
- **Reward:** $1,699.78 (pessimistic $726.69, optimistic $2,497.88).
- **Fill PnL** (marked to mid): $-742.68 on 2,678 fills, $47,307 traded.
- **Net:** $957.11, pessimistic $-15.99. That is about $99 per day (pessimistic $-2).
- **Hours with a positive net:** 159 of 270.

- **Open inventory now:** $4,506.64 across 157 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $522.34, pessimistic $-450.76. Inventory at liquidation $4,071.87 against $4,506.64 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +19.14% (pessimistic -0.32%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 36 markets with about $3,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $107.47 (pessimistic $41.67, optimistic $151.34).
- **Fill PnL** (marked to mid): $-12.79 on 158 fills, $2,568 traded.
- **Net:** $94.69, pessimistic $28.88. That is about $112 per day (pessimistic $34).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be less than $403,000 on December 31? | 15.09 | -77.90 | -62.81 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -47.63 | -37.67 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 4.98 | -32.75 | -27.77 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 11.64 | -37.85 | -26.21 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.42 | -26.00 | -21.58 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 1.50 | -20.87 | -19.37 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 30.28 | 7.40 | 37.68 |
| Will Emir Zildžović be the next Serbian Minister of Finance? | 6.41 | 32.60 | 39.01 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 48.22 | -6.54 | 41.68 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 38.50 | 3.19 | 41.69 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 14.72 | 30.94 | 45.66 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 16.07 | 34.75 | 50.82 |
| Will Paul vs. Doumbe go the distance? | 8.14 | 62.57 | 70.71 |