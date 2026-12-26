# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 79 (68.3 h of data).
- **Reward:** $264.82 (pessimistic $115.38, optimistic $370.63).
- **Fill PnL** (marked to mid): $-186.45 on 457 fills, $9,834 traded.
- **Net:** $78.37, pessimistic $-71.07. That is about $28 per day (pessimistic $-25).
- **Hours with a positive net:** 48 of 79.

- **Open inventory now:** $201.27 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $71.52, pessimistic $-77.92. Inventory at liquidation $194.42 against $201.27 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +15.67% (pessimistic -14.21%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $71.73 (pessimistic $29.26, optimistic $111.34).
- **Fill PnL** (marked to mid): $-5.36 on 230 fills, $5,525 traded.
- **Net:** $66.37, pessimistic $23.90. That is about $78 per day (pessimistic $28).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/22 | 7 | 12 | 2.67 | -35.72 | -33.05 | -34.51 | -5.79 | 249 |
| 20261224/23 | 7 | 13 | 2.37 | 6.23 | 8.61 | 7.14 | -1.47 | 187 |
| 20261225/00 | 6 | 6 | 3.66 | -7.25 | -3.59 | -5.73 | -2.84 | 277 |
| 20261225/01 | 6 | 3 | 1.82 | -6.13 | -4.31 | -5.41 | -3.40 | 220 |
| 20261225/02 | 8 | 9 | 2.29 | -9.67 | -7.38 | -8.73 | -3.79 | 279 |
| 20261225/03 | 7 | 0 | 0.84 | 0.40 | 1.24 | 0.72 | +nan | 279 |
| 20261225/03 | 8 | 0 | 1.50 | -1.27 | 0.23 | -0.67 | +nan | 273 |
| 20261225/04 | 8 | 1 | 2.76 | 3.80 | 6.56 | 4.88 | +0.00 | 129 |
| 20261225/05 | 8 | 9 | 4.95 | 2.18 | 7.13 | 4.21 | -3.46 | 234 |
| 20261225/06 | 7 | 9 | 6.55 | 1.97 | 8.52 | 4.52 | -1.62 | 225 |
| 20261225/07 | 7 | 6 | 5.23 | 3.13 | 8.36 | 5.22 | -1.84 | 99 |
| 20261225/08 | 7 | 1 | 2.38 | -0.93 | 1.45 | 0.07 | -8.15 | 98 |
| 20261225/08 | 6 | 0 | 1.23 | -0.17 | 1.06 | 0.28 | +nan | 98 |
| 20261225/09 | 7 | 10 | 3.94 | -3.40 | 0.54 | -1.91 | -0.97 | 118 |
| 20261225/10 | 9 | 6 | 2.71 | 11.66 | 14.37 | 12.74 | -3.24 | 122 |
| 20261225/11 | 9 | 9 | 5.77 | -3.66 | 2.11 | -1.52 | -0.01 | 129 |
| 20261225/12 | 7 | 9 | 7.29 | 1.72 | 9.01 | 5.09 | -1.90 | 253 |
| 20261225/13 | 6 | 0 | 3.86 | 1.30 | 5.16 | 2.91 | +nan | 255 |
| 20261225/17 | 6 | 0 | 2.20 | -9.06 | -6.86 | -8.23 | +nan | 246 |
| 20261225/18 | 8 | 1 | 2.88 | 5.15 | 8.03 | 6.31 | -3.00 | 288 |
| 20261225/19 | 8 | 6 | 3.68 | -10.42 | -6.75 | -8.95 | -1.63 | 251 |
| 20261225/20 | 8 | 10 | 3.18 | -8.58 | -5.40 | -7.38 | -0.43 | 194 |
| 20261225/21 | 9 | 3 | 2.02 | -23.82 | -21.80 | -23.02 | +0.50 | 162 |
| 20261225/22 | 9 | 8 | 2.03 | -14.42 | -12.39 | -13.59 | -3.30 | 206 |
| 20261225/22 | 7 | 0 | 0.25 | -2.65 | -2.40 | -2.53 | +nan | 203 |
| 20261225/23 | 8 | 2 | 2.57 | 7.05 | 9.62 | 8.17 | +0.10 | 116 |
| 20261226/00 | 9 | 12 | 2.70 | 0.23 | 2.93 | 1.32 | -2.17 | 222 |
| 20261226/01 | 8 | 42 | 4.93 | 10.18 | 15.11 | 12.05 | +0.11 | 285 |
| 20261226/02 | 8 | 14 | 7.16 | -2.74 | 4.42 | 0.46 | +0.13 | 121 |
| 20261226/03 | 8 | 5 | 4.04 | -2.70 | 1.34 | -0.99 | -0.74 | 125 |
| 20261226/04 | 10 | 1 | 1.30 | -2.04 | -0.74 | -1.50 | -0.55 | 159 |
| 20261226/04 | 9 | 4 | 3.11 | -3.17 | -0.06 | -1.85 | -0.93 | 142 |
| 20261226/05 | 9 | 11 | 3.93 | 1.37 | 5.30 | 3.00 | -0.33 | 102 |
| 20261226/06 | 10 | 4 | 3.94 | 2.58 | 6.52 | 4.25 | +0.76 | 117 |
| 20261226/07 | 10 | 35 | 4.88 | 5.13 | 10.01 | 7.11 | -1.51 | 139 |
| 20261226/08 | 9 | 8 | 3.76 | -17.59 | -13.82 | -16.05 | -0.34 | 113 |
| 20261226/09 | 8 | 14 | 2.89 | -3.03 | -0.14 | -1.96 | -0.56 | 147 |
| 20261226/09 | 9 | 3 | 1.00 | 4.89 | 5.89 | 5.29 | +0.78 | 149 |
| 20261226/10 | 8 | 0 | 3.31 | -3.99 | -0.68 | -2.67 | +nan | 112 |
| 20261226/11 | 9 | 3 | 1.96 | -4.78 | -2.82 | -4.03 | -0.22 | 142 |
| 20261226/12 | 9 | 3 | 2.31 | -5.83 | -3.52 | -4.85 | -3.00 | 236 |
| 20261226/13 | 8 | 26 | 5.06 | -3.18 | 1.88 | -1.24 | +0.33 | 117 |
| 20261226/14 | 8 | 11 | 3.17 | 4.82 | 7.98 | 5.94 | +0.35 | 68 |
| 20261226/15 | 10 | 0 | 0.55 | -0.68 | -0.12 | -0.48 | +nan | 67 |
| 20261226/15 | 8 | 8 | 1.87 | 1.65 | 3.51 | 2.40 | -1.31 | 93 |
| 20261226/16 | 11 | 9 | 2.45 | 7.82 | 10.27 | 8.98 | -1.90 | 176 |
| 20261226/17 | 11 | 9 | 3.14 | 5.02 | 8.16 | 6.31 | -0.57 | 198 |
| 20261226/18 | 8 | 6 | 1.45 | -3.74 | -2.29 | -3.23 | +0.20 | 201 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 27.73 | -77.69 | -49.96 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.74 | -11.40 | -7.66 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.61 | -17.21 | -5.60 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 1.39 | -6.45 | -5.06 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 27.81 | -30.58 | -2.77 |
| Trump tries to fire Warsh by December 31, 2027? | 1.71 | -4.00 | -2.29 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 3.05 | -5.27 | -2.22 |
| Will South Korea's SA Unemployment Rate increase between November and December 2 | 2.49 | -4.38 | -1.89 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.01 | 0.00 | 5.01 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 5.67 | 0.00 | 5.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 4.28 | 1.60 | 5.88 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.54 | -3.12 | 15.42 |
| Will Trump veto the chip export bill? | 22.45 | -1.05 | 21.40 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 9.88 | 11.75 | 21.64 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 58.08 | -35.11 | 22.97 |
| US strike on Cuba by December 31? | 16.00 | 15.92 | 31.93 |