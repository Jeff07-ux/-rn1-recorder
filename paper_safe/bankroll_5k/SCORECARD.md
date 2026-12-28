# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 251 (216.0 h of data).
- **Reward:** $1,602.55 (pessimistic $689.05, optimistic $2,361.65).
- **Fill PnL** (marked to mid): $-746.77 on 2,555 fills, $45,136 traded.
- **Net:** $855.79, pessimistic $-57.72. That is about $95 per day (pessimistic $-6).
- **Hours with a positive net:** 145 of 251.

- **Open inventory now:** $4,349.64 across 144 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $458.68, pessimistic $-454.83. Inventory at liquidation $3,952.53 against $4,349.64 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +17.12% (pessimistic -1.15%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $4,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $65.82 (pessimistic $24.04, optimistic $94.13).
- **Fill PnL** (marked to mid): $-34.84 on 262 fills, $4,246 traded.
- **Net:** $30.98, pessimistic $-10.81. That is about $37 per day (pessimistic $-13).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be less than $403,000 on December 31? | 15.09 | -77.90 | -62.81 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -47.63 | -37.67 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 4.95 | -32.75 | -27.80 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 11.64 | -37.85 | -26.21 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.42 | -26.00 | -21.58 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 1.50 | -20.87 | -19.37 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 37.39 | 0.45 | 37.84 |
| Will Emir Zildžović be the next Serbian Minister of Finance? | 6.41 | 32.60 | 39.01 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 28.85 | 11.10 | 39.95 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 45.21 | -0.69 | 44.53 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 14.72 | 30.94 | 45.66 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 16.07 | 34.75 | 50.82 |
| Will Paul vs. Doumbe go the distance? | 8.14 | 62.57 | 70.71 |