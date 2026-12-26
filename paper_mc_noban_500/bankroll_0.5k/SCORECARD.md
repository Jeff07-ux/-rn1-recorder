# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 72 (62.2 h of data).
- **Reward:** $247.14 (pessimistic $108.40, optimistic $344.88).
- **Fill PnL** (marked to mid): $-198.16 on 388 fills, $8,456 traded.
- **Net:** $48.97, pessimistic $-89.77. That is about $19 per day (pessimistic $-35).
- **Hours with a positive net:** 43 of 72.

- **Open inventory now:** $235.81 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $39.29, pessimistic $-99.45. Inventory at liquidation $226.13 against $235.81 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +9.79% (pessimistic -17.95%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $73.89 (pessimistic $30.17, optimistic $115.53).
- **Fill PnL** (marked to mid): $-76.92 on 189 fills, $4,555 traded.
- **Net:** $-3.03, pessimistic $-46.75. That is about $-3 per day (pessimistic $-54).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/16 | 6 | 0 | 1.31 | -1.95 | -0.64 | -1.48 | +nan | 205 |
| 20261224/17 | 5 | 4 | 1.59 | 11.10 | 12.69 | 11.81 | -3.65 | 236 |
| 20261224/18 | 5 | 3 | 2.25 | -7.16 | -4.91 | -6.30 | -0.25 | 230 |
| 20261224/19 | 5 | 4 | 2.35 | -16.44 | -14.09 | -15.43 | -1.68 | 222 |
| 20261224/20 | 5 | 5 | 3.08 | 6.75 | 9.83 | 8.23 | +0.60 | 171 |
| 20261224/21 | 6 | 4 | 3.26 | 0.94 | 4.20 | 2.38 | -0.17 | 212 |
| 20261224/21 | 6 | 0 | 0.29 | 0.18 | 0.46 | 0.30 | +nan | 212 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 26.05 | -77.73 | -51.68 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.74 | -11.40 | -7.66 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.61 | -19.16 | -7.55 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 1.39 | -6.45 | -5.06 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 27.52 | -31.05 | -3.53 |
| Trump tries to fire Warsh by December 31, 2027? | 1.71 | -4.00 | -2.29 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 1.13 | -3.03 | -1.90 |
| Will South Korea's SA Unemployment Rate increase between November and December 2 | 2.49 | -4.38 | -1.89 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.01 | 0.00 | 5.01 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 5.67 | 0.00 | 5.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 4.28 | 1.60 | 5.88 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.54 | -3.12 | 15.42 |
| Will Trump veto the chip export bill? | 22.45 | -1.05 | 21.40 |
| US strike on Cuba by December 31? | 10.35 | 11.77 | 22.13 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 55.64 | -24.77 | 30.87 |