# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 260 (224.4 h of data).
- **Reward:** $541.31 (pessimistic $216.00, optimistic $766.50).
- **Fill PnL** (marked to mid): $-444.52 on 1,467 fills, $29,917 traded.
- **Net:** $96.79, pessimistic $-228.52. That is about $10 per day (pessimistic $-24).
- **Hours with a positive net:** 148 of 260.

- **Open inventory now:** $283.58 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $90.22, pessimistic $-235.09. Inventory at liquidation $277.01 against $283.58 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +19.36% (pessimistic -45.70%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $51.23 (pessimistic $19.01, optimistic $74.90).
- **Fill PnL** (marked to mid): $-32.98 on 209 fills, $4,611 traded.
- **Net:** $18.25, pessimistic $-13.97. That is about $21 per day (pessimistic $-16).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/07 | 13 | 11 | 3.48 | 4.89 | 8.37 | 6.02 | +0.25 | 75 |
| 20261229/08 | 15 | 0 | 2.31 | -1.15 | 1.16 | -0.35 | +nan | 74 |
| 20261229/09 | 15 | 6 | 1.49 | -11.41 | -9.92 | -10.89 | +0.09 | 147 |
| 20261229/10 | 16 | 1 | 2.42 | 0.40 | 2.82 | 1.44 | +0.50 | 191 |
| 20261229/11 | 16 | 2 | 0.98 | 2.08 | 3.06 | 2.30 | -3.25 | 157 |
| 20261229/18 | 12 | 6 | 1.17 | -5.47 | -4.31 | -5.07 | +0.71 | 191 |
| 20261229/19 | 15 | 1 | 1.58 | 2.34 | 3.92 | 2.93 | +1.00 | 138 |
| 20261229/20 | 14 | 3 | 1.17 | -4.00 | -2.83 | -3.59 | -0.92 | 131 |
| 20261229/21 | 14 | 6 | 1.77 | -4.69 | -2.92 | -4.05 | -2.30 | 163 |
| 20261229/22 | 14 | 0 | 1.65 | 0.71 | 2.37 | 1.28 | +nan | 164 |
| 20261229/23 | 14 | 3 | 1.25 | -3.27 | -2.02 | -2.79 | +0.00 | 181 |
| 20261229/23 | 13 | 2 | 0.45 | 1.30 | 1.75 | 1.48 | +0.68 | 175 |
| 20261230/00 | 13 | 2 | 1.56 | -9.36 | -7.80 | -8.64 | +0.77 | 150 |
| 20261230/01 | 13 | 16 | 1.41 | 0.43 | 1.84 | 0.95 | -0.11 | 185 |
| 20261230/02 | 14 | 1 | 2.03 | 2.54 | 4.57 | 3.25 | -1.00 | 176 |
| 20261230/03 | 14 | 1 | 2.15 | -2.50 | -0.35 | -1.71 | +1.00 | 198 |
| 20261230/04 | 14 | 8 | 2.38 | 4.96 | 7.33 | 5.89 | -2.00 | 161 |
| 20261230/04 | 13 | 0 | 0.09 | 0.00 | 0.09 | 0.04 | +nan | 161 |
| 20261230/05 | 13 | 4 | 2.74 | -1.32 | 1.42 | -0.32 | -1.60 | 161 |
| 20261230/06 | 13 | 1 | 1.11 | -0.55 | 0.57 | -0.14 | +0.50 | 209 |
| 20261230/07 | 12 | 2 | 0.88 | -0.01 | 0.87 | 0.33 | +1.00 | 148 |
| 20261230/08 | 14 | 5 | 3.01 | -0.60 | 2.41 | 0.63 | -0.41 | 149 |
| 20261230/09 | 14 | 2 | 1.16 | -1.10 | 0.06 | -0.67 | +3.00 | 153 |
| 20261230/10 | 13 | 1 | 0.57 | -3.97 | -3.40 | -3.75 | -0.00 | 200 |
| 20261230/10 | 13 | 0 | 1.22 | 1.53 | 2.74 | 1.96 | +nan | 201 |
| 20261230/11 | 12 | 5 | 1.89 | 10.16 | 12.05 | 10.92 | -2.50 | 160 |
| 20261230/12 | 12 | 11 | 1.57 | -2.67 | -1.10 | -2.26 | +0.40 | 306 |
| 20261230/13 | 10 | 16 | 1.51 | -1.90 | -0.39 | -1.41 | -1.08 | 274 |
| 20261230/14 | 11 | 1 | 0.91 | 0.24 | 1.15 | 0.57 | +0.50 | 241 |
| 20261230/15 | 12 | 8 | 0.97 | 2.44 | 3.40 | 2.79 | -0.61 | 296 |
| 20261230/15 | 13 | 1 | 0.24 | -7.01 | -6.77 | -6.93 | -0.50 | 331 |
| 20261230/16 | 12 | 16 | 1.28 | 8.87 | 10.15 | 9.37 | +0.07 | 172 |
| 20261230/17 | 14 | 5 | 1.57 | -10.21 | -8.64 | -9.63 | -1.21 | 240 |
| 20261230/18 | 12 | 2 | 1.13 | 0.48 | 1.62 | 0.86 | +0.25 | 195 |
| 20261230/19 | 13 | 4 | 1.79 | -1.59 | 0.20 | -0.84 | +2.26 | 273 |
| 20261230/20 | 12 | 10 | 1.73 | -13.62 | -11.90 | -12.90 | -1.84 | 214 |
| 20261230/21 | 13 | 0 | 0.55 | 0.80 | 1.35 | 1.03 | +nan | 215 |
| 20261231/00 | 11 | 29 | 0.75 | -17.59 | -16.84 | -17.34 | +0.84 | 219 |
| 20261231/01 | 12 | 15 | 1.14 | -8.16 | -7.01 | -7.80 | -1.45 | 180 |
| 20261231/02 | 13 | 7 | 1.41 | 1.20 | 2.61 | 1.70 | +0.81 | 225 |
| 20261231/03 | 12 | 0 | 1.32 | 5.88 | 7.21 | 6.39 | +nan | 231 |
| 20261231/04 | 12 | 28 | 6.39 | 12.48 | 18.88 | 14.87 | -0.12 | 219 |
| 20261231/05 | 11 | 4 | 1.96 | -11.80 | -9.84 | -11.12 | +2.42 | 167 |
| 20261231/05 | 13 | 0 | 2.77 | 0.41 | 3.18 | 1.49 | +nan | 168 |
| 20261231/06 | 13 | 17 | 6.56 | 7.38 | 13.93 | 9.87 | -0.39 | 266 |
| 20261231/07 | 12 | 12 | 4.39 | -18.70 | -14.32 | -17.01 | -0.96 | 243 |
| 20261231/08 | 13 | 7 | 3.52 | 2.79 | 6.31 | 4.11 | -0.27 | 210 |
| 20261231/09 | 13 | 11 | 4.67 | 5.61 | 10.28 | 7.32 | -0.58 | 284 |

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
| US x Iran effective ceasefire continues through January 31, 2027? | 0.30 | -14.59 | -14.29 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 19.83 | -0.44 | 19.40 |
| O/U 7.5 Rounds | 18.30 | 3.38 | 21.68 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 13.67 | 9.06 | 22.73 |
| Will 4 Jensen Huang affairs be reported by December 31? | 23.79 | 0.50 | 24.29 |
| Israel x Iran ceasefire continues through January 31, 2027? | 3.67 | 24.34 | 28.01 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 59.51 | -20.58 | 38.92 |
| US strike on Cuba by December 31? | 26.46 | 16.69 | 43.15 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.77 | 39.50 | 58.27 |