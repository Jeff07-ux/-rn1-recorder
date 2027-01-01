# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 295 (254.2 h of data).
- **Reward:** $682.95 (pessimistic $265.87, optimistic $973.53).
- **Fill PnL** (marked to mid): $-513.71 on 1,995 fills, $42,372 traded.
- **Net:** $169.24, pessimistic $-247.83. That is about $16 per day (pessimistic $-23).
- **Hours with a positive net:** 173 of 295.

- **Open inventory now:** $164.90 across 18 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $166.65, pessimistic $-250.42. Inventory at liquidation $162.31 against $164.90 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +33.85% (pessimistic -49.57%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 19 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.7 h of data).
- **Reward:** $120.05 (pessimistic $42.34, optimistic $175.21).
- **Fill PnL** (marked to mid): $-59.05 on 437 fills, $10,764 traded.
- **Net:** $61.00, pessimistic $-16.71. That is about $74 per day (pessimistic $-20).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/10 | 14 | 11 | 2.68 | -9.49 | -6.81 | -8.46 | +0.06 | 243 |
| 20261231/11 | 14 | 16 | 3.35 | -1.60 | 1.75 | -0.38 | -0.84 | 205 |
| 20261231/12 | 13 | 13 | 1.62 | -1.50 | 0.12 | -0.92 | -0.50 | 221 |
| 20261231/13 | 14 | 19 | 1.84 | 3.73 | 5.57 | 4.30 | -0.76 | 228 |
| 20261231/14 | 14 | 1 | 1.73 | 1.50 | 3.23 | 2.02 | -2.00 | 234 |
| 20261231/15 | 15 | 0 | 1.17 | 1.25 | 2.42 | 1.61 | +nan | 235 |
| 20261231/16 | 14 | 0 | 0.79 | 1.50 | 2.29 | 1.75 | +nan | 237 |
| 20261231/16 | 15 | 2 | 0.88 | -1.22 | -0.34 | -0.91 | +0.61 | 254 |
| 20261231/17 | 15 | 8 | 1.93 | 1.87 | 3.80 | 2.64 | +0.03 | 237 |
| 20261231/18 | 15 | 12 | 1.60 | -4.85 | -3.25 | -4.30 | +0.01 | 202 |
| 20261231/19 | 14 | 9 | 3.99 | -1.34 | 2.66 | 0.06 | -0.76 | 225 |
| 20261231/20 | 14 | 16 | 8.24 | -0.91 | 7.33 | 1.93 | +0.80 | 243 |
| 20261231/21 | 13 | 31 | 6.20 | -10.27 | -4.07 | -8.13 | -0.17 | 194 |
| 20261231/21 | 14 | 2 | 0.98 | -6.11 | -5.14 | -5.77 | +0.37 | 204 |
| 20261231/22 | 14 | 47 | 5.37 | -18.51 | -13.13 | -16.72 | -0.12 | 181 |
| 20261231/23 | 15 | 27 | 10.49 | 7.45 | 17.94 | 11.14 | -0.03 | 219 |
| 20270101/00 | 15 | 20 | 9.80 | -6.70 | 3.10 | -3.24 | -0.54 | 157 |
| 20270101/01 | 15 | 1 | 3.64 | 2.52 | 6.15 | 3.62 | -0.00 | 168 |
| 20270101/02 | 16 | 3 | 3.95 | -2.56 | 1.39 | -1.42 | +0.06 | 187 |
| 20270101/03 | 15 | 4 | 1.34 | 0.10 | 1.44 | 0.54 | -2.50 | 193 |
| 20270101/09 | 14 | 3 | 0.33 | 3.81 | 4.14 | 3.91 | -0.79 | 201 |
| 20270101/10 | 12 | 16 | 4.68 | 1.55 | 6.23 | 3.15 | -0.43 | 203 |
| 20270101/11 | 12 | 16 | 2.57 | 7.52 | 10.09 | 8.41 | +0.35 | 288 |
| 20270101/12 | 14 | 4 | 2.75 | -2.09 | 0.66 | -1.08 | +0.26 | 180 |
| 20270101/13 | 15 | 6 | 2.51 | 1.23 | 3.74 | 2.02 | -1.09 | 98 |
| 20270101/14 | 16 | 6 | 5.67 | -0.97 | 4.70 | 1.01 | +0.08 | 157 |
| 20270101/15 | 14 | 6 | 2.04 | 2.47 | 4.51 | 3.22 | +0.35 | 140 |
| 20270101/15 | 15 | 10 | 7.15 | 4.36 | 11.51 | 6.97 | -0.67 | 185 |
| 20270101/16 | 15 | 19 | 4.54 | -2.59 | 1.95 | -0.96 | -0.45 | 126 |
| 20270101/17 | 15 | 15 | 8.34 | -0.51 | 7.83 | 2.53 | +0.54 | 164 |
| 20270101/18 | 16 | 18 | 8.72 | -9.05 | -0.33 | -5.70 | +0.38 | 203 |
| 20270101/19 | 16 | 26 | 7.29 | -8.13 | -0.84 | -5.28 | -0.40 | 226 |
| 20270101/20 | 17 | 44 | 4.73 | -11.51 | -6.78 | -9.86 | -0.39 | 139 |
| 20270101/20 | 17 | 12 | 3.34 | -16.42 | -13.07 | -15.25 | -0.54 | 203 |
| 20270101/21 | 19 | 85 | 5.38 | 6.26 | 11.64 | 8.27 | +0.03 | 165 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 13.77 | -54.41 | -40.64 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.20 | -40.48 | -33.28 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| US x Iran effective ceasefire continues through January 4, 2027? | 4.79 | -23.41 | -18.62 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.55 | -26.28 | -17.73 |
| US x Iran effective ceasefire continues through January 2, 2027? | 16.66 | 10.06 | 26.72 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 17.44 | 16.33 | 33.77 |
| Israel x Iran ceasefire continues through January 1, 2027? | 18.07 | 18.87 | 36.94 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 59.51 | -20.58 | 38.92 |
| Israel x Iran ceasefire continues through January 2, 2027? | 28.66 | 13.36 | 42.02 |
| US strike on Cuba by December 31? | 26.46 | 16.69 | 43.15 |
| Israel x Iran ceasefire continues through January 31, 2027? | 16.05 | 31.50 | 47.55 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.77 | 39.50 | 58.27 |