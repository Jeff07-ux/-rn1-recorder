# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 211 (181.6 h of data).
- **Reward:** $1,501.44 (pessimistic $652.26, optimistic $2,221.18).
- **Fill PnL** (marked to mid): $-756.84 on 2,153 fills, $38,381 traded.
- **Net:** $744.59, pessimistic $-104.58. That is about $98 per day (pessimistic $-14).
- **Hours with a positive net:** 119 of 211.

- **Open inventory now:** $4,639.60 across 134 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $428.19, pessimistic $-420.98. Inventory at liquidation $4,323.20 against $4,639.60 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +14.89% (pessimistic -2.09%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 33 markets with about $3,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $77.28 (pessimistic $31.78, optimistic $118.47).
- **Fill PnL** (marked to mid): $-25.64 on 264 fills, $4,819 traded.
- **Net:** $51.63, pessimistic $6.14. That is about $60 per day (pessimistic $7).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/02 | 38 | 7 | 7.73 | -1.70 | 6.03 | 1.08 | -0.27 | 4,296 |
| 20261225/03 | 30 | 0 | 1.68 | -3.08 | -1.40 | -2.56 | +nan | 4,293 |
| 20261225/03 | 37 | 1 | 4.77 | 18.36 | 23.12 | 19.79 | -4.50 | 4,360 |
| 20261225/04 | 33 | 1 | 5.72 | -4.99 | 0.73 | -3.18 | -6.00 | 4,306 |
| 20261225/05 | 32 | 6 | 6.45 | -6.57 | -0.12 | -4.16 | -3.10 | 4,511 |
| 20261225/06 | 35 | 6 | 8.07 | -9.61 | -1.54 | -6.44 | -1.16 | 4,459 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be less than $403,000 on December 31? | 15.09 | -75.26 | -60.17 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -47.63 | -37.67 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 4.90 | -32.75 | -27.86 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 9.58 | -35.85 | -26.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.42 | -26.00 | -21.58 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 1.50 | -20.87 | -19.37 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 1.45 | 35.16 | 36.61 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 28.53 | 10.79 | 39.32 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 43.17 | -2.31 | 40.86 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 36.73 | 8.77 | 45.50 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 14.72 | 30.92 | 45.63 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Paul vs. Doumbe go the distance? | 8.14 | 62.57 | 70.71 |