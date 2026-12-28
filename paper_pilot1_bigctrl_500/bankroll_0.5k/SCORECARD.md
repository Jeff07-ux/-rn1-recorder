# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 184 (158.3 h of data).
- **Reward:** $415.74 (pessimistic $167.84, optimistic $582.22).
- **Fill PnL** (marked to mid): $-334.48 on 1,009 fills, $19,650 traded.
- **Net:** $81.26, pessimistic $-166.63. That is about $12 per day (pessimistic $-25).
- **Hours with a positive net:** 104 of 184.

- **Open inventory now:** $219.76 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $73.86, pessimistic $-174.03. Inventory at liquidation $212.36 against $219.76 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +16.25% (pessimistic -33.33%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $65.36 (pessimistic $25.24, optimistic $92.65).
- **Fill PnL** (marked to mid): $-7.96 on 237 fills, $4,582 traded.
- **Net:** $57.40, pessimistic $17.28. That is about $68 per day (pessimistic $20).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/20 | 11 | 2 | 1.09 | -1.92 | -0.83 | -1.51 | +0.48 | 189 |
| 20261226/23 | 12 | 2 | 0.84 | -1.78 | -0.94 | -1.49 | -0.00 | 266 |
| 20261227/00 | 12 | 2 | 1.37 | -11.95 | -10.58 | -11.45 | -2.81 | 181 |
| 20261227/01 | 13 | 6 | 2.60 | 6.63 | 9.23 | 7.10 | -0.34 | 212 |
| 20261227/02 | 11 | 1 | 1.58 | 0.02 | 1.60 | 0.61 | +1.65 | 183 |
| 20261227/03 | 10 | 0 | 0.68 | 1.09 | 1.77 | 1.33 | +nan | 184 |
| 20261227/04 | 12 | 2 | 0.53 | -1.57 | -1.04 | -1.40 | +0.50 | 165 |
| 20261227/04 | 12 | 0 | 0.66 | -0.03 | 0.63 | 0.21 | +nan | 165 |
| 20261227/05 | 10 | 6 | 0.83 | -4.77 | -3.94 | -4.45 | -0.08 | 136 |
| 20261227/06 | 12 | 0 | 0.75 | 2.57 | 3.32 | 2.87 | +nan | 138 |
| 20261227/07 | 12 | 2 | 1.25 | -2.36 | -1.11 | -1.92 | -0.88 | 166 |
| 20261227/08 | 11 | 1 | 1.57 | -4.10 | -2.53 | -3.60 | +0.50 | 180 |
| 20261227/09 | 10 | 2 | 0.63 | -1.46 | -0.83 | -1.26 | -0.60 | 208 |
| 20261227/09 | 9 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 208 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 208 |
| 20261227/10 | 11 | 1 | 1.16 | 3.36 | 4.51 | 3.75 | +1.00 | 186 |
| 20261227/11 | 12 | 7 | 1.26 | 0.44 | 1.70 | 0.81 | +0.16 | 176 |
| 20261227/12 | 12 | 22 | 7.75 | 23.31 | 31.06 | 26.93 | +0.87 | 274 |
| 20261227/13 | 12 | 34 | 3.38 | -11.99 | -8.60 | -10.64 | +0.31 | 228 |
| 20261227/14 | 12 | 33 | 4.76 | 17.52 | 22.28 | 20.00 | -0.49 | 156 |
| 20261227/15 | 13 | 5 | 5.71 | 0.17 | 5.88 | 2.94 | +0.41 | 232 |
| 20261227/15 | 13 | 29 | 2.69 | -23.04 | -20.34 | -21.97 | -0.18 | 155 |
| 20261227/16 | 13 | 7 | 1.92 | -16.11 | -14.19 | -15.29 | -0.24 | 168 |
| 20261227/17 | 14 | 9 | 1.97 | -4.08 | -2.11 | -3.51 | -0.05 | 174 |
| 20261227/18 | 13 | 37 | 6.57 | -12.80 | -6.23 | -10.18 | +0.15 | 177 |
| 20261227/19 | 14 | 20 | 2.07 | -3.01 | -0.94 | -2.20 | -1.81 | 194 |
| 20261227/20 | 14 | 14 | 2.63 | 15.74 | 18.37 | 16.76 | -2.00 | 214 |
| 20261227/20 | 12 | 1 | 0.46 | 3.24 | 3.70 | 3.42 | +0.50 | 219 |
| 20261227/21 | 14 | 4 | 1.57 | 1.81 | 3.38 | 2.36 | +1.19 | 203 |
| 20261227/22 | 15 | 5 | 1.90 | -3.21 | -1.31 | -2.70 | -1.45 | 225 |
| 20261227/23 | 13 | 13 | 0.64 | 5.05 | 5.68 | 5.26 | -0.24 | 228 |
| 20261228/00 | 13 | 26 | 1.88 | -15.60 | -13.72 | -15.02 | -0.60 | 130 |
| 20261228/01 | 13 | 10 | 3.19 | 0.98 | 4.16 | 2.21 | +0.88 | 231 |
| 20261228/02 | 12 | 2 | 0.47 | 0.54 | 1.01 | 0.70 | +1.74 | 259 |
| 20261228/08 | 9 | 25 | 4.84 | 17.65 | 22.49 | 19.17 | -1.39 | 253 |
| 20261228/09 | 10 | 10 | 3.17 | -9.36 | -6.20 | -8.02 | +0.01 | 155 |
| 20261228/10 | 11 | 10 | 3.00 | 12.96 | 15.96 | 14.03 | +1.09 | 175 |
| 20261228/11 | 12 | 11 | 12.95 | 2.25 | 15.20 | 7.32 | +0.38 | 186 |
| 20261228/12 | 11 | 4 | 1.93 | -0.91 | 1.02 | -0.17 | -0.12 | 203 |
| 20261228/13 | 11 | 4 | 0.82 | -6.30 | -5.48 | -5.99 | -3.19 | 222 |
| 20261228/13 | 12 | 1 | 0.28 | 15.48 | 15.76 | 15.59 | -4.50 | 215 |
| 20261228/14 | 12 | 7 | 1.26 | -10.65 | -9.39 | -10.17 | -3.99 | 169 |
| 20261228/15 | 13 | 6 | 0.92 | -8.31 | -7.39 | -7.98 | +0.03 | 192 |
| 20261228/16 | 13 | 8 | 2.13 | -5.17 | -3.04 | -4.16 | -1.56 | 229 |
| 20261228/17 | 12 | 11 | 3.05 | -2.99 | 0.06 | -1.74 | -2.98 | 137 |
| 20261228/18 | 13 | 2 | 4.13 | -2.43 | 1.70 | -0.75 | +0.21 | 164 |
| 20261228/19 | 12 | 0 | 0.44 | -2.10 | -1.66 | -1.93 | +nan | 162 |
| 20261228/19 | 12 | 6 | 5.07 | -0.81 | 4.25 | 1.48 | -1.49 | 220 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.55 | -26.28 | -17.73 |
| Will Trump veto the chip export bill? | 11.23 | -25.36 | -14.13 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 4.50 | 13.55 | 18.06 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 19.76 | -0.44 | 19.32 |
| O/U 7.5 Rounds | 18.30 | 3.38 | 21.68 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 16.77 | 5.42 | 22.19 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.84 | 3.07 | 22.91 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.76 | 25.50 | 44.27 |
| US strike on Cuba by December 31? | 28.13 | 17.39 | 45.52 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 60.07 | -13.14 | 46.93 |