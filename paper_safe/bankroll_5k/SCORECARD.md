# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 168 (144.1 h of data).
- **Reward:** $1,332.51 (pessimistic $582.05, optimistic $1,968.38).
- **Fill PnL** (marked to mid): $-675.44 on 1,783 fills, $31,406 traded.
- **Net:** $657.07, pessimistic $-93.39. That is about $109 per day (pessimistic $-16).
- **Hours with a positive net:** 95 of 168.

- **Open inventory now:** $4,511.41 across 122 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $345.00, pessimistic $-405.46. Inventory at liquidation $4,199.34 against $4,511.41 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +13.14% (pessimistic -1.87%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 32 markets with about $3,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.2 h of data).
- **Reward:** $101.21 (pessimistic $39.07, optimistic $144.49).
- **Fill PnL** (marked to mid): $35.65 on 92 fills, $1,808 traded.
- **Net:** $136.85, pessimistic $74.71. That is about $163 per day (pessimistic $89).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/09 | 38 | 1 | 4.79 | -22.50 | -17.71 | -20.59 | -0.50 | 4,259 |
| 20261223/10 | 42 | 11 | 6.09 | -23.04 | -16.94 | -20.51 | -3.59 | 4,241 |
| 20261223/11 | 41 | 6 | 8.48 | -13.96 | -5.47 | -9.98 | -1.58 | 4,258 |
| 20261223/12 | 35 | 11 | 8.86 | 34.02 | 42.88 | 37.53 | -2.42 | 4,250 |
| 20261223/13 | 44 | 11 | 6.19 | -41.31 | -35.11 | -38.86 | -7.03 | 4,359 |
| 20261223/14 | 36 | 7 | 4.83 | -4.27 | 0.55 | -2.31 | -0.98 | 4,297 |
| 20261223/14 | 38 | 9 | 3.33 | -23.58 | -20.26 | -22.15 | -0.12 | 4,217 |
| 20261223/15 | 42 | 27 | 8.68 | 5.64 | 14.32 | 9.30 | -0.56 | 4,117 |
| 20261223/16 | 44 | 14 | 6.58 | -10.90 | -4.32 | -8.01 | -6.34 | 4,077 |
| 20261223/17 | 47 | 13 | 6.32 | 50.93 | 57.25 | 53.42 | -4.01 | 4,093 |
| 20261223/18 | 49 | 6 | 7.26 | 1.15 | 8.41 | 4.24 | -6.42 | 4,060 |
| 20261223/19 | 41 | 4 | 7.12 | -1.18 | 5.94 | 1.73 | -4.74 | 4,042 |
| 20261223/19 | 37 | 0 | 0.25 | 0.03 | 0.28 | 0.15 | +nan | 4,042 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be less than $403,000 on December 31? | 15.09 | -59.32 | -44.23 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -47.39 | -37.44 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 4.85 | -31.99 | -27.14 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 7.77 | -33.75 | -25.98 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.42 | -26.00 | -21.58 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 1.50 | -20.87 | -19.38 |
| O/U 7.5 Rounds | 21.87 | 12.28 | 34.15 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 1.45 | 35.16 | 36.61 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 14.72 | 28.56 | 43.28 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 29.97 | 13.70 | 43.67 |
| Will "Big Walk" win Sit Back and Relax at the 2026 Steam Awards? | 16.08 | 33.36 | 49.44 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Paul vs. Doumbe go the distance? | 8.14 | 62.57 | 70.71 |