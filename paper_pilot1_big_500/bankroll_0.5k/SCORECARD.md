# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 162 (140.0 h of data).
- **Reward:** $349.95 (pessimistic $142.14, optimistic $488.58).
- **Fill PnL** (marked to mid): $-336.57 on 768 fills, $15,052 traded.
- **Net:** $13.38, pessimistic $-194.43. That is about $2 per day (pessimistic $-33).
- **Hours with a positive net:** 92 of 162.

- **Open inventory now:** $192.95 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $7.37, pessimistic $-200.44. Inventory at liquidation $186.94 against $192.95 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +2.68% (pessimistic -38.89%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $44.72 (pessimistic $17.91, optimistic $57.70).
- **Fill PnL** (marked to mid): $-36.11 on 166 fills, $3,205 traded.
- **Net:** $8.61, pessimistic $-18.20. That is about $10 per day (pessimistic $-21).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/01 | 8 | 20 | 2.64 | -3.43 | -0.78 | -2.35 | -0.36 | 109 |
| 20261226/02 | 10 | 12 | 2.74 | -4.21 | -1.47 | -2.98 | -0.48 | 166 |
| 20261226/03 | 9 | 4 | 2.82 | 4.92 | 7.74 | 6.07 | +0.43 | 161 |
| 20261226/04 | 11 | 0 | 0.84 | 0.00 | 0.84 | 0.30 | +nan | 161 |
| 20261226/04 | 11 | 2 | 2.43 | -10.85 | -8.42 | -9.87 | -4.00 | 174 |
| 20261226/05 | 11 | 9 | 4.40 | 2.40 | 6.81 | 4.28 | -0.64 | 129 |
| 20261226/06 | 11 | 7 | 3.47 | 5.00 | 8.46 | 6.42 | +0.53 | 213 |
| 20261226/07 | 10 | 26 | 3.62 | 1.25 | 4.87 | 2.58 | -1.30 | 128 |
| 20261226/08 | 11 | 8 | 2.77 | -2.87 | -0.10 | -1.81 | -0.34 | 116 |
| 20261226/09 | 9 | 7 | 3.08 | 3.00 | 6.08 | 4.11 | -0.10 | 119 |
| 20261226/09 | 10 | 4 | 0.83 | 4.01 | 4.83 | 4.33 | +0.78 | 116 |
| 20261226/10 | 9 | 0 | 1.98 | 1.12 | 3.11 | 1.91 | +nan | 106 |
| 20261226/11 | 10 | 3 | 1.58 | 0.16 | 1.74 | 0.73 | +1.09 | 167 |
| 20261226/12 | 10 | 0 | 1.12 | -2.28 | -1.16 | -1.85 | +nan | 165 |
| 20261226/13 | 9 | 33 | 3.12 | 9.94 | 13.06 | 11.11 | -0.81 | 142 |
| 20261226/14 | 9 | 11 | 2.65 | 4.57 | 7.21 | 5.50 | +0.30 | 105 |
| 20261226/15 | 11 | 0 | 0.42 | 0.00 | 0.42 | 0.15 | +nan | 105 |
| 20261226/15 | 9 | 8 | 1.26 | 2.24 | 3.49 | 2.71 | -1.08 | 115 |
| 20261226/16 | 12 | 9 | 1.80 | 8.88 | 10.68 | 9.63 | -2.26 | 209 |
| 20261226/17 | 12 | 8 | 3.13 | 1.22 | 4.36 | 2.53 | -0.45 | 207 |
| 20261226/18 | 10 | 4 | 1.13 | -0.02 | 1.10 | 0.38 | -0.20 | 204 |
| 20261226/19 | 10 | 19 | 3.08 | 9.39 | 12.47 | 10.90 | +0.53 | 190 |
| 20261226/20 | 11 | 2 | 1.09 | -1.92 | -0.83 | -1.51 | +0.48 | 189 |
| 20261226/23 | 12 | 1 | 1.19 | -2.08 | -0.90 | -1.67 | -0.00 | 263 |
| 20261227/00 | 12 | 2 | 1.41 | -11.83 | -10.41 | -11.31 | -2.81 | 178 |
| 20261227/01 | 13 | 1 | 1.59 | 1.62 | 3.21 | 2.16 | -0.45 | 212 |
| 20261227/02 | 11 | 1 | 1.58 | 0.02 | 1.60 | 0.61 | +1.65 | 183 |
| 20261227/03 | 10 | 0 | 0.68 | 1.09 | 1.77 | 1.33 | +nan | 184 |
| 20261227/04 | 12 | 2 | 0.43 | -1.57 | -1.15 | -1.43 | +0.50 | 165 |
| 20261227/04 | 12 | 0 | 0.66 | -0.03 | 0.63 | 0.21 | +nan | 165 |
| 20261227/05 | 10 | 6 | 0.84 | -4.77 | -3.94 | -4.45 | -0.08 | 136 |
| 20261227/06 | 12 | 0 | 0.75 | 2.57 | 3.32 | 2.87 | +nan | 139 |
| 20261227/07 | 12 | 2 | 0.92 | -2.36 | -1.45 | -2.05 | -0.88 | 166 |
| 20261227/08 | 11 | 1 | 1.55 | -4.11 | -2.56 | -3.61 | +0.50 | 180 |
| 20261227/09 | 10 | 2 | 0.71 | -1.46 | -0.76 | -1.24 | -0.60 | 209 |
| 20261227/09 | 9 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 209 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 209 |
| 20261227/10 | 11 | 1 | 1.16 | 3.36 | 4.52 | 3.76 | +1.00 | 186 |
| 20261227/11 | 12 | 6 | 1.25 | 0.34 | 1.59 | 0.71 | +0.17 | 174 |
| 20261227/12 | 12 | 12 | 4.70 | 10.44 | 15.15 | 12.30 | -0.15 | 247 |
| 20261227/13 | 11 | 3 | 1.76 | 5.44 | 7.21 | 6.03 | -1.37 | 236 |
| 20261227/14 | 11 | 30 | 6.12 | 3.83 | 9.96 | 6.36 | +0.23 | 185 |
| 20261227/15 | 12 | 8 | 4.90 | 2.98 | 7.88 | 5.34 | +0.00 | 215 |
| 20261227/15 | 12 | 29 | 3.29 | -23.69 | -20.40 | -22.35 | -0.03 | 151 |
| 20261227/16 | 12 | 8 | 1.71 | -12.70 | -10.99 | -12.02 | -0.11 | 170 |
| 20261227/17 | 14 | 10 | 1.95 | -1.57 | 0.38 | -1.06 | +0.21 | 156 |
| 20261227/18 | 13 | 34 | 5.70 | -0.98 | 4.72 | 1.98 | +0.24 | 196 |
| 20261227/19 | 14 | 8 | 1.00 | -2.72 | -1.72 | -2.37 | +0.12 | 193 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.27 | -26.28 | -18.01 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 6.69 | -23.54 | -16.86 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.07 | 4.86 | 8.93 |
| Liu Guoliang purged by March 31, 2027? | 3.95 | 6.54 | 10.49 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 15.13 | 6.40 | 21.53 |
| O/U 7.5 Rounds | 18.28 | 3.38 | 21.66 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.28 | 12.46 | 31.74 |
| US strike on Cuba by December 31? | 20.95 | 13.16 | 34.11 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 13.39 | 23.74 | 37.14 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 59.44 | 1.64 | 61.08 |