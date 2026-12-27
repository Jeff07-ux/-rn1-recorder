# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 217 (186.7 h of data).
- **Reward:** $1,513.16 (pessimistic $656.07, optimistic $2,236.78).
- **Fill PnL** (marked to mid): $-762.87 on 2,184 fills, $39,031 traded.
- **Net:** $750.29, pessimistic $-106.80. That is about $96 per day (pessimistic $-14).
- **Hours with a positive net:** 123 of 217.

- **Open inventory now:** $4,560.93 across 134 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $417.45, pessimistic $-439.64. Inventory at liquidation $4,228.09 against $4,560.93 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +15.01% (pessimistic -2.14%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 33 markets with about $3,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $60.92 (pessimistic $23.48, optimistic $89.74).
- **Fill PnL** (marked to mid): $-39.43 on 205 fills, $4,047 traded.
- **Net:** $21.49, pessimistic $-15.95. That is about $25 per day (pessimistic $-18).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/07 | 29 | 4 | 5.72 | 2.90 | 8.63 | 5.24 | -1.30 | 4,283 |
| 20261225/08 | 28 | 1 | 2.64 | 15.10 | 17.74 | 16.10 | +1.00 | 4,274 |
| 20261225/08 | 30 | 4 | 1.32 | -6.26 | -4.94 | -5.76 | +0.94 | 4,255 |
| 20261225/09 | 33 | 10 | 5.14 | -22.91 | -17.77 | -20.71 | -1.85 | 4,311 |
| 20261225/10 | 33 | 4 | 4.20 | 0.81 | 5.01 | 2.42 | -2.68 | 4,325 |
| 20261225/11 | 32 | 1 | 4.96 | -5.72 | -0.76 | -3.74 | -2.00 | 4,311 |
| 20261225/12 | 32 | 8 | 5.97 | 15.23 | 21.21 | 17.78 | -3.42 | 4,270 |
| 20261225/13 | 33 | 0 | 3.16 | -4.41 | -1.25 | -3.14 | +nan | 4,265 |
| 20261225/17 | 31 | 0 | 2.28 | 1.87 | 4.14 | 2.67 | +nan | 4,267 |
| 20261225/18 | 37 | 4 | 6.30 | -10.26 | -3.97 | -7.43 | -8.62 | 4,243 |
| 20261225/19 | 35 | 4 | 6.47 | -12.02 | -5.55 | -9.21 | -3.08 | 4,260 |
| 20261225/20 | 37 | 3 | 4.48 | 19.65 | 24.13 | 21.34 | +1.01 | 4,251 |
| 20261225/21 | 39 | 4 | 6.79 | -23.77 | -16.97 | -19.87 | -7.16 | 4,167 |
| 20261225/22 | 35 | 4 | 4.84 | 8.23 | 13.07 | 10.22 | -3.74 | 4,167 |
| 20261225/22 | 29 | 1 | 0.51 | 1.57 | 2.09 | 1.76 | +1.45 | 4,173 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be less than $403,000 on December 31? | 15.09 | -75.26 | -60.17 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -47.63 | -37.67 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 4.90 | -32.75 | -27.85 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 9.58 | -35.85 | -26.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.42 | -26.00 | -21.58 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 1.50 | -20.87 | -19.37 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 1.45 | 35.16 | 36.61 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 28.54 | 10.89 | 39.44 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 14.72 | 30.92 | 45.63 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 43.17 | 6.44 | 49.62 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 36.91 | 15.68 | 52.59 |
| Will Paul vs. Doumbe go the distance? | 8.14 | 62.57 | 70.71 |