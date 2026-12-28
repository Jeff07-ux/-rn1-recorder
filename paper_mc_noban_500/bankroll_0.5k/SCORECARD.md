# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 116 (100.1 h of data).
- **Reward:** $366.75 (pessimistic $156.69, optimistic $499.63).
- **Fill PnL** (marked to mid): $-242.43 on 951 fills, $17,800 traded.
- **Net:** $124.33, pessimistic $-85.74. That is about $30 per day (pessimistic $-21).
- **Hours with a positive net:** 68 of 116.

- **Open inventory now:** $166.76 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $120.95, pessimistic $-89.12. Inventory at liquidation $163.38 against $166.76 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +24.87% (pessimistic -17.15%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $79.30 (pessimistic $33.06, optimistic $98.73).
- **Fill PnL** (marked to mid): $-40.51 on 436 fills, $7,035 traded.
- **Net:** $38.80, pessimistic $-7.45. That is about $46 per day (pessimistic $-9).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261227/16 | 9 | 19 | 2.55 | -7.82 | -5.27 | -6.59 | +0.20 | 122 |
| 20261227/17 | 10 | 24 | 10.35 | 13.73 | 24.08 | 19.08 | -0.99 | 116 |
| 20261227/18 | 9 | 86 | 7.51 | -20.46 | -12.96 | -16.80 | -0.05 | 170 |
| 20261227/19 | 8 | 19 | 3.41 | -2.27 | 1.14 | -0.83 | -0.74 | 184 |
| 20261227/20 | 10 | 15 | 2.11 | 4.77 | 6.88 | 5.53 | -0.87 | 167 |
| 20261227/20 | 8 | 1 | 0.62 | -0.35 | 0.27 | -0.12 | +3.00 | 163 |
| 20261227/21 | 9 | 18 | 3.60 | 2.18 | 5.77 | 3.37 | -1.46 | 174 |
| 20261227/22 | 11 | 15 | 2.95 | 3.52 | 6.47 | 4.38 | -0.56 | 264 |
| 20261227/23 | 9 | 12 | 2.84 | 3.57 | 6.42 | 4.58 | -0.72 | 146 |
| 20261228/00 | 8 | 25 | 3.04 | 4.52 | 7.55 | 5.45 | +0.34 | 245 |
| 20261228/01 | 8 | 16 | 4.76 | -7.36 | -2.60 | -5.32 | +0.67 | 301 |
| 20261228/02 | 8 | 5 | 0.32 | 0.01 | 0.34 | 0.12 | -0.32 | 222 |
| 20261228/08 | 6 | 22 | 3.47 | -13.31 | -9.84 | -12.15 | -1.90 | 199 |
| 20261228/09 | 8 | 16 | 2.72 | -10.04 | -7.32 | -8.94 | -0.25 | 167 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 46.93 | -69.56 | -22.63 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.61 | -29.52 | -17.92 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.74 | -11.40 | -7.66 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 2.77 | -6.45 | -3.68 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 3.69 | -7.32 | -3.63 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 41.04 | -44.57 | -3.53 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 10.34 | -13.34 | -3.00 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 9.19 | -11.52 | -2.34 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 5.67 | 0.00 | 5.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 4.28 | 1.60 | 5.88 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 22.27 | -11.43 | 10.85 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.54 | -3.12 | 15.42 |
| Will Trump veto the chip export bill? | 22.45 | -1.05 | 21.40 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 60.29 | -32.30 | 27.99 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.62 | 18.01 | 37.63 |
| US strike on Cuba by December 31? | 24.95 | 17.38 | 42.32 |