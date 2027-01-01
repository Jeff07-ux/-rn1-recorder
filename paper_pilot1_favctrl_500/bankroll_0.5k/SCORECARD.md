# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 278 (240.6 h of data).
- **Reward:** $607.62 (pessimistic $238.90, optimistic $860.33).
- **Fill PnL** (marked to mid): $-487.20 on 1,702 fills, $34,436 traded.
- **Net:** $120.42, pessimistic $-248.30. That is about $12 per day (pessimistic $-25).
- **Hours with a positive net:** 160 of 278.

- **Open inventory now:** $167.79 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $115.62, pessimistic $-253.10. Inventory at liquidation $162.99 against $167.79 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +24.08% (pessimistic -49.66%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $90.18 (pessimistic $31.89, optimistic $130.63).
- **Fill PnL** (marked to mid): $-57.00 on 286 fills, $5,921 traded.
- **Net:** $33.18, pessimistic $-25.11. That is about $38 per day (pessimistic $-28).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| O/U 7.5 Rounds | 18.30 | 3.38 | 21.68 |
| Israel x Iran ceasefire continues through January 2, 2027? | 20.36 | 2.08 | 22.45 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 15.78 | 15.06 | 30.83 |
| Israel x Iran ceasefire continues through January 31, 2027? | 10.12 | 25.85 | 35.98 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 59.51 | -20.58 | 38.92 |
| US strike on Cuba by December 31? | 26.46 | 16.69 | 43.15 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.77 | 39.50 | 58.27 |