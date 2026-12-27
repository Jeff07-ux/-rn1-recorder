# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 102 (88.0 h of data).
- **Reward:** $316.52 (pessimistic $135.61, optimistic $437.27).
- **Fill PnL** (marked to mid): $-213.13 on 658 fills, $13,116 traded.
- **Net:** $103.39, pessimistic $-77.52. That is about $28 per day (pessimistic $-21).
- **Hours with a positive net:** 59 of 102.

- **Open inventory now:** $127.36 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $100.28, pessimistic $-80.63. Inventory at liquidation $124.25 against $127.36 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +20.68% (pessimistic -15.50%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $53.15 (pessimistic $20.74, optimistic $68.78).
- **Fill PnL** (marked to mid): $-30.42 on 207 fills, $3,352 traded.
- **Net:** $22.73, pessimistic $-9.68. That is about $26 per day (pessimistic $-11).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261226/19 | 8 | 19 | 3.31 | 8.59 | 11.90 | 10.03 | +0.30 | 212 |
| 20261226/20 | 9 | 1 | 0.95 | -2.85 | -1.90 | -2.50 | +1.00 | 212 |
| 20261226/23 | 10 | 3 | 0.90 | -0.17 | 0.73 | 0.12 | +0.93 | 209 |
| 20261227/00 | 10 | 0 | 0.53 | -6.35 | -5.82 | -6.19 | +nan | 155 |
| 20261227/01 | 10 | 6 | 2.28 | 2.09 | 4.37 | 2.43 | -0.34 | 181 |
| 20261227/02 | 9 | 4 | 2.04 | -2.73 | -0.69 | -1.99 | -0.13 | 162 |
| 20261227/03 | 8 | 1 | 1.71 | -1.69 | 0.02 | -1.02 | +0.70 | 161 |
| 20261227/04 | 9 | 2 | 0.76 | -4.86 | -4.10 | -4.57 | -7.20 | 139 |
| 20261227/04 | 9 | 0 | 0.71 | 0.74 | 1.45 | 1.04 | +nan | 140 |
| 20261227/05 | 7 | 12 | 2.74 | 5.02 | 7.76 | 6.07 | +1.24 | 148 |
| 20261227/06 | 8 | 4 | 2.14 | -5.33 | -3.19 | -4.55 | +2.38 | 160 |
| 20261227/07 | 9 | 3 | 2.56 | -3.87 | -1.31 | -2.83 | -1.77 | 170 |
| 20261227/08 | 9 | 3 | 2.00 | -4.06 | -2.06 | -3.27 | -1.67 | 168 |
| 20261227/09 | 6 | 12 | 2.51 | -6.37 | -3.86 | -5.53 | -3.35 | 180 |
| 20261227/09 | 6 | 0 | 0.10 | -0.47 | -0.36 | -0.43 | +nan | 180 |
| 20261227/10 | 0 | 0 | 0.00 | -1.34 | -1.34 | -1.34 | +nan | 176 |
| 20261227/10 | 8 | 5 | 2.19 | 2.95 | 5.14 | 3.93 | -3.26 | 162 |
| 20261227/11 | 8 | 42 | 2.55 | -1.78 | 0.78 | -0.72 | -0.37 | 169 |
| 20261227/12 | 9 | 12 | 5.62 | 21.61 | 27.23 | 24.02 | +1.15 | 172 |
| 20261227/13 | 9 | 12 | 2.30 | -0.94 | 1.36 | -0.02 | +0.90 | 216 |
| 20261227/14 | 9 | 47 | 7.59 | -8.46 | -0.87 | -5.24 | -0.61 | 109 |
| 20261227/15 | 9 | 4 | 4.27 | -3.02 | 1.25 | -1.16 | -1.00 | 172 |
| 20261227/15 | 10 | 9 | 1.93 | -13.38 | -11.45 | -12.72 | +0.98 | 127 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 40.78 | -81.53 | -40.74 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.61 | -29.52 | -17.92 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 4.33 | -21.76 | -17.44 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.74 | -11.40 | -7.66 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 2.77 | -6.45 | -3.68 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 3.69 | -7.32 | -3.63 |
| Trump tries to fire Warsh by December 31, 2027? | 1.71 | -4.00 | -2.29 |
| Will South Korea's SA Unemployment Rate increase between November and December 2 | 2.49 | -4.38 | -1.89 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 5.67 | 0.00 | 5.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 4.28 | 1.60 | 5.88 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.54 | -3.12 | 15.42 |
| Will Trump veto the chip export bill? | 22.45 | -1.05 | 21.40 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 11.25 | 14.01 | 25.26 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 12.23 | 15.94 | 28.17 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 59.74 | -26.83 | 32.91 |
| US strike on Cuba by December 31? | 21.81 | 13.22 | 35.03 |