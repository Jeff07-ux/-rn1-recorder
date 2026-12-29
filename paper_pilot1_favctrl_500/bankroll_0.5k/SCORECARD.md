# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 209 (180.5 h of data).
- **Reward:** $445.50 (pessimistic $180.61, optimistic $623.31).
- **Fill PnL** (marked to mid): $-368.15 on 1,160 fills, $22,815 traded.
- **Net:** $77.35, pessimistic $-187.54. That is about $10 per day (pessimistic $-25).
- **Hours with a positive net:** 116 of 209.

- **Open inventory now:** $285.29 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $70.17, pessimistic $-194.72. Inventory at liquidation $278.11 against $285.29 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +15.47% (pessimistic -37.51%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $56.16 (pessimistic $22.12, optimistic $79.88).
- **Fill PnL** (marked to mid): $13.49 on 154 fills, $3,040 traded.
- **Net:** $69.65, pessimistic $35.61. That is about $80 per day (pessimistic $41).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261227/20 | 14 | 14 | 2.63 | 15.76 | 18.39 | 16.78 | -2.00 | 215 |
| 20261227/20 | 12 | 1 | 0.46 | 3.24 | 3.70 | 3.42 | +0.50 | 220 |
| 20261227/21 | 14 | 4 | 1.57 | 1.80 | 3.37 | 2.35 | +1.19 | 204 |
| 20261227/22 | 15 | 3 | 1.61 | -3.21 | -1.60 | -2.79 | -1.87 | 222 |
| 20261227/23 | 13 | 17 | 1.68 | 12.82 | 14.50 | 13.42 | -0.72 | 215 |
| 20261228/00 | 13 | 24 | 1.93 | -15.22 | -13.30 | -14.62 | -0.66 | 125 |
| 20261228/01 | 13 | 9 | 1.98 | 6.76 | 8.74 | 7.49 | +1.11 | 177 |
| 20261228/02 | 13 | 1 | 0.29 | 0.43 | 0.71 | 0.53 | +2.00 | 174 |
| 20261228/08 | 10 | 23 | 4.71 | 11.41 | 16.12 | 12.92 | -1.32 | 225 |
| 20261228/09 | 11 | 7 | 1.69 | -0.96 | 0.73 | -0.36 | +0.09 | 114 |
| 20261228/10 | 11 | 7 | 1.99 | 1.30 | 3.28 | 2.00 | +1.51 | 233 |
| 20261228/11 | 12 | 11 | 2.58 | -2.33 | 0.26 | -1.40 | -0.09 | 209 |
| 20261228/12 | 10 | 6 | 1.87 | 1.87 | 3.74 | 2.56 | -0.71 | 194 |
| 20261228/13 | 12 | 3 | 0.91 | -6.09 | -5.18 | -5.75 | -4.33 | 187 |
| 20261228/13 | 13 | 1 | 0.30 | 11.63 | 11.94 | 11.76 | -4.50 | 177 |
| 20261228/14 | 13 | 9 | 1.48 | -0.22 | 1.26 | 0.37 | -2.64 | 167 |
| 20261228/15 | 14 | 13 | 0.98 | -3.97 | -2.98 | -3.63 | -0.32 | 203 |
| 20261228/16 | 13 | 14 | 1.58 | 4.65 | 6.23 | 5.38 | +0.70 | 240 |
| 20261228/17 | 12 | 12 | 2.98 | -3.91 | -0.92 | -2.69 | -2.23 | 171 |
| 20261228/18 | 14 | 2 | 3.75 | -2.37 | 1.39 | -0.81 | +0.21 | 198 |
| 20261228/19 | 13 | 0 | 0.23 | -2.07 | -1.84 | -1.99 | +nan | 196 |
| 20261228/19 | 13 | 8 | 5.83 | -0.98 | 4.85 | 1.69 | -1.05 | 241 |
| 20261228/20 | 12 | 0 | 2.91 | -2.16 | 0.75 | -0.83 | +nan | 239 |
| 20261228/21 | 13 | 0 | 1.45 | -2.98 | -1.53 | -2.39 | +nan | 236 |
| 20261228/22 | 13 | 5 | 3.15 | -2.24 | 0.91 | -0.93 | +0.59 | 267 |
| 20261228/23 | 13 | 0 | 2.29 | 1.97 | 4.26 | 2.91 | +nan | 269 |
| 20261229/00 | 12 | 9 | 0.55 | -1.45 | -0.90 | -1.23 | +0.53 | 383 |
| 20261229/00 | 12 | 3 | 0.15 | 2.77 | 2.92 | 2.82 | -0.62 | 367 |
| 20261229/01 | 11 | 2 | 1.04 | 0.14 | 1.18 | 0.52 | +0.25 | 204 |
| 20261229/02 | 12 | 1 | 1.17 | 3.11 | 4.28 | 3.50 | +1.50 | 265 |
| 20261229/03 | 12 | 5 | 2.47 | 1.79 | 4.26 | 2.66 | -0.79 | 275 |
| 20261229/04 | 13 | 13 | 10.06 | 4.56 | 14.62 | 8.53 | -0.67 | 285 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 13.77 | -54.41 | -40.64 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.20 | -40.48 | -33.28 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.55 | -26.28 | -17.73 |
| Will Trump veto the chip export bill? | 11.23 | -25.36 | -14.13 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 19.83 | -0.44 | 19.40 |
| Israel x Iran ceasefire continues through January 31, 2027? | 1.63 | 18.03 | 19.66 |
| O/U 7.5 Rounds | 18.30 | 3.38 | 21.68 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.81 | 2.45 | 23.26 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 5.54 | 25.05 | 30.59 |
| US strike on Cuba by December 31? | 26.46 | 16.69 | 43.15 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 59.51 | -16.18 | 43.32 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.77 | 39.50 | 58.27 |