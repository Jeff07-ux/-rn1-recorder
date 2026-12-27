# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 177 (153.1 h of data).
- **Reward:** $377.20 (pessimistic $154.28, optimistic $527.74).
- **Fill PnL** (marked to mid): $-404.01 on 933 fills, $18,000 traded.
- **Net:** $-26.80, pessimistic $-249.73. That is about $-4 per day (pessimistic $-39).
- **Hours with a positive net:** 92 of 177.

- **Open inventory now:** $194.70 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-38.70, pessimistic $-261.63. Inventory at liquidation $182.80 against $194.70 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -5.36% (pessimistic -49.95%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $51.65 (pessimistic $20.82, optimistic $64.27).
- **Fill PnL** (marked to mid): $-42.12 on 226 fills, $4,014 traded.
- **Net:** $9.52, pessimistic $-21.30. That is about $11 per day (pessimistic $-24).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/01 | 8 | 20 | 2.92 | -3.43 | -0.50 | -2.26 | -0.36 | 109 |
| 20261226/02 | 10 | 12 | 3.70 | -4.21 | -0.51 | -2.64 | -0.48 | 166 |
| 20261226/03 | 9 | 4 | 2.82 | 4.92 | 7.74 | 6.07 | +0.43 | 161 |
| 20261226/04 | 11 | 0 | 0.85 | 0.00 | 0.86 | 0.33 | +nan | 161 |
| 20261226/04 | 11 | 2 | 1.88 | -10.85 | -8.97 | -10.09 | -4.00 | 174 |
| 20261226/05 | 11 | 9 | 4.40 | 2.40 | 6.80 | 4.28 | -0.64 | 129 |
| 20261226/06 | 11 | 7 | 3.47 | 5.00 | 8.46 | 6.42 | +0.53 | 213 |
| 20261226/07 | 10 | 26 | 3.76 | 1.25 | 5.00 | 2.70 | -1.30 | 128 |
| 20261226/08 | 11 | 9 | 2.54 | -2.67 | -0.13 | -1.68 | -0.07 | 140 |
| 20261226/09 | 9 | 7 | 2.37 | 1.47 | 3.84 | 2.30 | -0.11 | 142 |
| 20261226/09 | 10 | 3 | 0.58 | 3.51 | 4.09 | 3.72 | +1.21 | 117 |
| 20261226/10 | 9 | 0 | 1.98 | 1.12 | 3.11 | 1.91 | +nan | 107 |
| 20261226/11 | 10 | 3 | 1.58 | 0.15 | 1.74 | 0.73 | +1.09 | 167 |
| 20261226/12 | 10 | 0 | 1.12 | -2.28 | -1.16 | -1.85 | +nan | 165 |
| 20261226/13 | 9 | 33 | 4.08 | 9.94 | 14.02 | 11.47 | -0.81 | 142 |
| 20261226/14 | 9 | 11 | 2.65 | 4.61 | 7.25 | 5.54 | +0.30 | 106 |
| 20261226/15 | 11 | 0 | 0.42 | 0.00 | 0.42 | 0.15 | +nan | 106 |
| 20261226/15 | 9 | 8 | 1.32 | 2.24 | 3.57 | 2.74 | -1.08 | 116 |
| 20261226/16 | 12 | 9 | 1.80 | 8.88 | 10.68 | 9.64 | -2.26 | 209 |
| 20261226/17 | 12 | 8 | 3.13 | 1.20 | 4.33 | 2.50 | -0.45 | 207 |
| 20261226/18 | 10 | 4 | 1.13 | -0.01 | 1.12 | 0.39 | -0.20 | 204 |
| 20261226/19 | 10 | 19 | 3.17 | 9.38 | 12.55 | 10.94 | +0.53 | 190 |
| 20261226/20 | 11 | 2 | 1.09 | -1.92 | -0.82 | -1.51 | +0.47 | 189 |
| 20261226/23 | 12 | 2 | 0.84 | -1.78 | -0.93 | -1.49 | -0.00 | 267 |
| 20261227/00 | 12 | 2 | 1.37 | -11.97 | -10.60 | -11.47 | -2.81 | 182 |
| 20261227/01 | 13 | 6 | 2.60 | 6.62 | 9.22 | 7.09 | -0.34 | 213 |
| 20261227/02 | 11 | 1 | 1.58 | 0.01 | 1.59 | 0.60 | +1.65 | 183 |
| 20261227/03 | 10 | 0 | 0.68 | 1.05 | 1.73 | 1.30 | +nan | 184 |
| 20261227/04 | 12 | 2 | 0.53 | -1.57 | -1.04 | -1.40 | +0.50 | 164 |
| 20261227/04 | 12 | 0 | 0.66 | -0.02 | 0.64 | 0.22 | +nan | 164 |
| 20261227/05 | 10 | 6 | 0.84 | -4.78 | -3.94 | -4.45 | -0.08 | 136 |
| 20261227/06 | 12 | 0 | 0.75 | 2.51 | 3.26 | 2.81 | +nan | 139 |
| 20261227/07 | 12 | 2 | 1.25 | -2.36 | -1.11 | -1.92 | -0.88 | 167 |
| 20261227/08 | 11 | 1 | 1.58 | -4.13 | -2.55 | -3.63 | +0.50 | 181 |
| 20261227/09 | 10 | 2 | 0.63 | -1.54 | -0.90 | -1.34 | -0.60 | 210 |
| 20261227/09 | 9 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 210 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 210 |
| 20261227/10 | 11 | 1 | 1.16 | 3.46 | 4.61 | 3.85 | +1.00 | 186 |
| 20261227/11 | 12 | 7 | 1.26 | 0.41 | 1.67 | 0.78 | +0.16 | 177 |
| 20261227/12 | 12 | 22 | 7.95 | 23.34 | 31.29 | 27.04 | +0.87 | 274 |
| 20261227/13 | 12 | 34 | 3.38 | -11.95 | -8.57 | -10.61 | +0.31 | 228 |
| 20261227/14 | 12 | 33 | 4.76 | 17.51 | 22.27 | 19.99 | -0.49 | 157 |
| 20261227/15 | 13 | 5 | 5.77 | 0.15 | 5.92 | 2.94 | +0.41 | 233 |
| 20261227/15 | 13 | 29 | 2.69 | -23.04 | -20.34 | -21.97 | -0.18 | 156 |
| 20261227/16 | 13 | 7 | 1.55 | -16.06 | -14.51 | -15.40 | -0.24 | 170 |
| 20261227/17 | 14 | 9 | 1.97 | -3.99 | -2.02 | -3.42 | -0.05 | 175 |
| 20261227/18 | 13 | 37 | 6.55 | -12.76 | -6.21 | -10.14 | +0.15 | 178 |
| 20261227/19 | 14 | 20 | 2.07 | -3.01 | -0.94 | -2.21 | -1.81 | 195 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 13.77 | -54.41 | -40.64 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.20 | -40.48 | -33.28 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 8.19 | -33.57 | -25.38 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.55 | -26.28 | -17.73 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.07 | 4.86 | 8.93 |
| Liu Guoliang purged by March 31, 2027? | 3.95 | 6.54 | 10.49 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 19.83 | -0.44 | 19.40 |
| O/U 7.5 Rounds | 18.30 | 3.38 | 21.68 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.18 | 12.53 | 31.70 |
| US strike on Cuba by December 31? | 23.51 | 15.74 | 39.25 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 14.52 | 25.57 | 40.09 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 57.86 | 4.02 | 61.88 |