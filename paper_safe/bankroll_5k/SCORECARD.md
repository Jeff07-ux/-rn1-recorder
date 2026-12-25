# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 181 (155.8 h of data).
- **Reward:** $1,393.21 (pessimistic $606.79, optimistic $2,058.59).
- **Fill PnL** (marked to mid): $-691.06 on 1,832 fills, $32,328 traded.
- **Net:** $702.15, pessimistic $-84.27. That is about $108 per day (pessimistic $-13).
- **Hours with a positive net:** 101 of 181.

- **Open inventory now:** $4,250.85 across 124 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $463.85, pessimistic $-322.57. Inventory at liquidation $4,012.55 against $4,250.85 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +14.04% (pessimistic -1.69%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $4,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $109.29 (pessimistic $42.89, optimistic $158.05).
- **Fill PnL** (marked to mid): $70.19 on 88 fills, $1,678 traded.
- **Net:** $179.47, pessimistic $113.08. That is about $207 per day (pessimistic $130).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/20 | 43 | 0 | 6.85 | -8.50 | -1.66 | -5.68 | +nan | 4,033 |
| 20261223/21 | 46 | 5 | 8.79 | 15.03 | 23.82 | 18.68 | -13.46 | 4,068 |
| 20261223/22 | 44 | 8 | 6.79 | 29.31 | 36.10 | 32.01 | -0.29 | 4,074 |
| 20261223/23 | 47 | 1 | 8.07 | -32.55 | -24.49 | -29.45 | -9.00 | 4,084 |
| 20261224/00 | 47 | 16 | 7.52 | -7.86 | -0.34 | -4.59 | +0.25 | 4,015 |
| 20261224/01 | 39 | 0 | 2.26 | -0.63 | 1.62 | 0.35 | +nan | 4,015 |
| 20261224/01 | 39 | 5 | 4.96 | 11.10 | 16.06 | 13.37 | -0.33 | 4,052 |
| 20261224/02 | 40 | 5 | 5.31 | -19.19 | -13.88 | -16.90 | -0.32 | 4,045 |
| 20261224/03 | 43 | 0 | 5.87 | 7.54 | 13.41 | 10.10 | +nan | 4,053 |
| 20261224/04 | 44 | 5 | 5.73 | -2.76 | 2.97 | -0.51 | +0.00 | 4,111 |
| 20261224/05 | 42 | 12 | 5.20 | -20.78 | -15.59 | -18.67 | -6.89 | 4,181 |
| 20261224/06 | 44 | 6 | 5.15 | -3.46 | 1.68 | -1.41 | -0.14 | 4,177 |
| 20261224/10 | 34 | 0 | 0.12 | -2.24 | -2.12 | -2.19 | +nan | 4,175 |
| 20261224/11 | 42 | 7 | 4.09 | 49.45 | 53.54 | 50.94 | -4.78 | 4,220 |
| 20261224/12 | 40 | 8 | 5.28 | -21.46 | -16.18 | -19.58 | -0.36 | 4,107 |
| 20261224/13 | 45 | 7 | 6.29 | -8.44 | -2.15 | -5.96 | -4.50 | 4,217 |
| 20261224/14 | 42 | 5 | 4.67 | -11.10 | -6.43 | -9.15 | -4.44 | 4,182 |
| 20261224/15 | 38 | 0 | 4.64 | -42.71 | -38.07 | -40.70 | +nan | 4,140 |
| 20261224/16 | 38 | 0 | 1.87 | 4.88 | 6.76 | 5.58 | +nan | 4,145 |
| 20261224/16 | 41 | 3 | 3.01 | -8.05 | -5.05 | -6.82 | -4.00 | 4,298 |
| 20261224/17 | 41 | 4 | 3.76 | 16.05 | 19.80 | 17.62 | -1.50 | 4,291 |
| 20261224/18 | 40 | 3 | 4.49 | -6.01 | -1.52 | -4.34 | +0.98 | 4,250 |
| 20261224/19 | 35 | 3 | 5.09 | -17.31 | -12.23 | -15.26 | -2.16 | 4,257 |
| 20261224/20 | 36 | 7 | 4.19 | 0.24 | 4.43 | 2.04 | +0.97 | 4,247 |
| 20261224/21 | 39 | 2 | 4.80 | 5.90 | 10.70 | 7.98 | +0.50 | 4,260 |
| 20261224/21 | 37 | 0 | 0.53 | -3.27 | -2.74 | -3.04 | +nan | 4,257 |
| 20261224/22 | 41 | 6 | 4.50 | 69.04 | 73.55 | 71.20 | -1.06 | 4,364 |
| 20261224/23 | 39 | 7 | 4.11 | -10.84 | -6.74 | -9.02 | -7.46 | 4,361 |
| 20261225/00 | 36 | 4 | 3.30 | 19.10 | 22.40 | 20.40 | -1.70 | 4,361 |
| 20261225/01 | 34 | 5 | 5.00 | 3.86 | 8.86 | 5.47 | +0.08 | 4,273 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be less than $403,000 on December 31? | 15.09 | -59.32 | -44.23 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -47.40 | -37.45 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 8.16 | -37.15 | -28.99 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 4.87 | -32.37 | -27.50 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.42 | -26.00 | -21.58 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 1.50 | -20.87 | -19.38 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.7%? | 26.11 | 8.93 | 35.05 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 1.45 | 35.16 | 36.61 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 26.98 | 11.04 | 38.02 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 35.67 | 4.82 | 40.49 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 14.72 | 28.56 | 43.28 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Paul vs. Doumbe go the distance? | 8.14 | 62.57 | 70.71 |