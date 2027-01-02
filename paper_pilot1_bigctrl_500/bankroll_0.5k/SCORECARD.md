# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 296 (255.2 h of data).
- **Reward:** $707.47 (pessimistic $275.06, optimistic $1,009.39).
- **Fill PnL** (marked to mid): $-558.96 on 2,066 fills, $45,519 traded.
- **Net:** $148.50, pessimistic $-283.91. That is about $14 per day (pessimistic $-27).
- **Hours with a positive net:** 174 of 296.

- **Open inventory now:** $281.33 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $141.27, pessimistic $-291.14. Inventory at liquidation $274.10 against $281.33 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +29.70% (pessimistic -56.78%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $75.51 (pessimistic $27.69, optimistic $112.33).
- **Fill PnL** (marked to mid): $-136.61 on 467 fills, $11,404 traded.
- **Net:** $-61.10, pessimistic $-108.92. That is about $-70 per day (pessimistic $-125).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/13 | 13 | 7 | 1.49 | 7.99 | 9.48 | 8.45 | -0.35 | 204 |
| 20261231/14 | 14 | 3 | 1.68 | 0.46 | 2.15 | 0.98 | +1.20 | 222 |
| 20261231/15 | 14 | 5 | 1.61 | -0.79 | 0.82 | -0.25 | -0.53 | 203 |
| 20261231/16 | 13 | 0 | 0.92 | -1.00 | -0.08 | -0.71 | +nan | 202 |
| 20261231/16 | 15 | 1 | 0.67 | -1.84 | -1.17 | -1.63 | +0.50 | 221 |
| 20261231/17 | 15 | 16 | 1.99 | 2.37 | 4.36 | 3.18 | -0.13 | 244 |
| 20261231/18 | 15 | 14 | 1.91 | -8.04 | -6.13 | -7.33 | -0.43 | 189 |
| 20261231/19 | 14 | 21 | 7.21 | -4.70 | 2.51 | -1.98 | -2.25 | 219 |
| 20261231/20 | 15 | 29 | 7.49 | -15.06 | -7.57 | -12.57 | +0.66 | 238 |
| 20261231/21 | 13 | 1 | 1.42 | -3.81 | -2.38 | -3.33 | +1.00 | 230 |
| 20261231/21 | 12 | 3 | 0.51 | -3.79 | -3.28 | -3.60 | +0.37 | 300 |
| 20261231/22 | 13 | 22 | 5.98 | 3.97 | 9.95 | 6.02 | +0.26 | 198 |
| 20261231/23 | 13 | 30 | 15.14 | 13.10 | 28.24 | 18.25 | +0.51 | 117 |
| 20270101/00 | 13 | 10 | 5.09 | -7.73 | -2.64 | -5.90 | -1.68 | 182 |
| 20270101/01 | 14 | 6 | 3.58 | -0.86 | 2.71 | 0.21 | +0.08 | 181 |
| 20270101/02 | 15 | 4 | 2.82 | -1.44 | 1.38 | -0.40 | -0.46 | 241 |
| 20270101/03 | 14 | 7 | 2.79 | -1.12 | 1.67 | -0.12 | -2.12 | 227 |
| 20270101/09 | 13 | 7 | 1.15 | -1.82 | -0.67 | -1.44 | +0.29 | 267 |
| 20270101/10 | 12 | 29 | 4.38 | 3.65 | 8.03 | 5.04 | -0.49 | 293 |
| 20270101/11 | 12 | 17 | 2.14 | 3.51 | 5.65 | 4.26 | -0.34 | 192 |
| 20270101/12 | 15 | 6 | 3.40 | -8.18 | -4.78 | -6.98 | -0.76 | 232 |
| 20270101/13 | 15 | 4 | 2.10 | -2.50 | -0.40 | -1.80 | -1.24 | 123 |
| 20270101/14 | 15 | 1 | 4.08 | -7.72 | -3.64 | -6.35 | +1.50 | 141 |
| 20270101/15 | 14 | 2 | 1.78 | 1.75 | 3.53 | 2.38 | +0.12 | 224 |
| 20270101/15 | 14 | 17 | 4.85 | -4.13 | 0.72 | -2.29 | -1.15 | 141 |
| 20270101/16 | 15 | 15 | 7.78 | 1.13 | 8.91 | 3.83 | +0.20 | 207 |
| 20270101/17 | 14 | 21 | 5.02 | 6.61 | 11.63 | 8.38 | +0.14 | 144 |
| 20270101/18 | 15 | 33 | 8.74 | -7.73 | 1.01 | -4.34 | +0.33 | 151 |
| 20270101/19 | 16 | 8 | 5.93 | 0.42 | 6.35 | 2.63 | -0.72 | 173 |
| 20270101/20 | 16 | 36 | 5.20 | -16.93 | -11.73 | -15.10 | -0.02 | 146 |
| 20270101/20 | 16 | 13 | 3.30 | -16.60 | -13.30 | -15.37 | -1.06 | 174 |
| 20270101/21 | 16 | 87 | 9.90 | 23.30 | 33.20 | 26.91 | -0.02 | 289 |
| 20270101/22 | 16 | 116 | 4.42 | -89.47 | -85.06 | -87.96 | -0.33 | 126 |
| 20270101/23 | 11 | 6 | 0.98 | 2.03 | 3.01 | 2.34 | -1.22 | 107 |
| 20270102/00 | 10 | 1 | 0.64 | -0.20 | 0.44 | -0.02 | +0.50 | 121 |
| 20270102/01 | 10 | 4 | 0.89 | -0.65 | 0.24 | -0.26 | -1.17 | 202 |
| 20270102/02 | 10 | 0 | 0.19 | 0.11 | 0.31 | 0.18 | +nan | 201 |
| 20270102/02 | 9 | 2 | 0.77 | -0.07 | 0.69 | 0.20 | +1.00 | 207 |
| 20270102/03 | 11 | 1 | 0.81 | -2.90 | -2.10 | -2.61 | -1.15 | 234 |
| 20270102/04 | 11 | 3 | 1.15 | -5.75 | -4.60 | -5.32 | +0.51 | 242 |
| 20270102/05 | 12 | 8 | 1.47 | -4.67 | -3.20 | -4.08 | +0.51 | 276 |
| 20270102/06 | 12 | 11 | 2.04 | -2.50 | -0.46 | -1.71 | -0.33 | 237 |
| 20270102/07 | 11 | 5 | 1.19 | -4.00 | -2.81 | -3.54 | -0.09 | 137 |
| 20270102/07 | 13 | 0 | 1.30 | -0.00 | 1.30 | 0.51 | +nan | 137 |
| 20270102/08 | 13 | 11 | 1.64 | 4.15 | 5.79 | 4.78 | -0.06 | 100 |
| 20270102/09 | 12 | 3 | 2.29 | 2.86 | 5.16 | 3.70 | +1.07 | 100 |
| 20270102/10 | 13 | 41 | 2.81 | -11.46 | -8.66 | -10.50 | -0.24 | 237 |
| 20270102/11 | 13 | 25 | 2.20 | -10.15 | -7.95 | -9.27 | -0.00 | 281 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| US x Iran effective ceasefire continues through January 3, 2027? | 0.68 | -26.37 | -25.69 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.55 | -26.28 | -17.73 |
| Israel x Iran ceasefire continues through January 1, 2027? | 14.28 | 14.41 | 28.69 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 17.46 | 11.27 | 28.73 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 21.12 | 8.45 | 29.57 |
| Israel x Iran ceasefire continues through January 31, 2027? | 21.75 | 12.85 | 34.60 |
| Israel x Iran ceasefire continues through January 2, 2027? | 30.65 | 6.21 | 36.87 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 60.07 | -20.54 | 39.53 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.76 | 25.50 | 44.27 |
| US strike on Cuba by December 31? | 28.13 | 17.39 | 45.52 |