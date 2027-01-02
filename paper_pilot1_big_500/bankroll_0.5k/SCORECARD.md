# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 283 (244.1 h of data).
- **Reward:** $733.96 (pessimistic $286.21, optimistic $1,042.94).
- **Fill PnL** (marked to mid): $-507.79 on 1,999 fills, $44,589 traded.
- **Net:** $226.16, pessimistic $-221.58. That is about $22 per day (pessimistic $-22).
- **Hours with a positive net:** 171 of 283.

- **Open inventory now:** $111.66 across 19 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $224.61, pessimistic $-223.13. Inventory at liquidation $110.11 against $111.66 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +45.23% (pessimistic -44.32%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $143.15 (pessimistic $51.57, optimistic $206.09).
- **Fill PnL** (marked to mid): $-0.99 on 579 fills, $14,292 traded.
- **Net:** $142.16, pessimistic $50.58. That is about $165 per day (pessimistic $59).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/01 | 9 | 4 | 0.64 | -7.13 | -6.49 | -6.91 | -2.34 | 156 |
| 20261231/02 | 11 | 11 | 1.70 | 1.75 | 3.44 | 2.37 | -0.21 | 210 |
| 20261231/03 | 11 | 6 | 1.72 | -1.90 | -0.18 | -1.25 | -0.03 | 233 |
| 20261231/04 | 11 | 27 | 4.40 | 3.26 | 7.67 | 4.73 | +0.20 | 225 |
| 20261231/05 | 11 | 18 | 6.74 | -35.27 | -28.53 | -32.58 | -1.44 | 228 |
| 20261231/05 | 11 | 5 | 4.48 | 5.21 | 9.69 | 6.93 | +1.17 | 200 |
| 20261231/06 | 11 | 13 | 5.50 | 6.43 | 11.93 | 8.94 | -0.69 | 200 |
| 20261231/07 | 12 | 11 | 3.84 | -16.92 | -13.08 | -15.34 | -0.65 | 165 |
| 20261231/08 | 12 | 6 | 2.47 | 7.83 | 10.31 | 8.72 | +0.36 | 158 |
| 20261231/09 | 12 | 9 | 3.65 | -4.64 | -0.99 | -3.37 | -1.25 | 210 |
| 20261231/10 | 12 | 13 | 3.86 | -18.16 | -14.31 | -16.69 | -0.94 | 182 |
| 20261231/11 | 15 | 4 | 2.29 | -10.35 | -8.05 | -9.49 | -1.02 | 178 |
| 20261231/12 | 15 | 22 | 2.12 | 4.29 | 6.41 | 5.15 | -0.43 | 179 |
| 20261231/13 | 15 | 14 | 2.59 | 4.06 | 6.66 | 4.98 | -1.44 | 146 |
| 20261231/14 | 15 | 3 | 2.48 | 5.44 | 7.92 | 6.29 | +1.20 | 213 |
| 20261231/15 | 15 | 12 | 3.71 | -4.72 | -1.01 | -3.28 | +0.10 | 236 |
| 20261231/16 | 14 | 2 | 1.08 | 4.01 | 5.09 | 4.39 | -0.50 | 218 |
| 20261231/16 | 15 | 4 | 1.48 | -1.48 | -0.00 | -1.06 | -0.02 | 280 |
| 20261231/17 | 15 | 18 | 3.97 | 1.05 | 5.02 | 3.17 | -0.38 | 197 |
| 20261231/18 | 16 | 30 | 2.56 | -0.41 | 2.15 | 0.56 | -0.02 | 100 |
| 20261231/19 | 15 | 33 | 8.44 | 0.03 | 8.47 | 3.45 | -1.05 | 122 |
| 20261231/20 | 16 | 13 | 9.12 | -27.82 | -18.69 | -24.57 | +0.79 | 172 |
| 20261231/21 | 15 | 10 | 8.24 | -11.62 | -3.38 | -8.56 | +0.28 | 203 |
| 20261231/21 | 14 | 5 | 1.02 | -5.61 | -4.59 | -5.22 | -0.05 | 259 |
| 20261231/22 | 14 | 31 | 7.83 | -1.67 | 6.15 | 1.05 | +0.09 | 92 |
| 20261231/23 | 15 | 34 | 20.09 | 16.74 | 36.83 | 23.81 | +1.30 | 169 |
| 20270101/00 | 15 | 20 | 12.18 | 0.61 | 12.79 | 4.90 | -1.96 | 128 |
| 20270101/01 | 15 | 7 | 3.16 | 3.26 | 6.42 | 4.28 | -2.87 | 145 |
| 20270101/02 | 16 | 4 | 4.52 | 0.35 | 4.87 | 1.95 | +0.10 | 200 |
| 20270101/03 | 15 | 1 | 2.44 | -6.95 | -4.51 | -6.04 | -2.50 | 178 |
| 20270101/09 | 15 | 4 | 0.65 | -3.58 | -2.93 | -3.37 | -0.81 | 192 |
| 20270101/10 | 14 | 26 | 4.43 | -2.87 | 1.56 | -1.44 | -0.13 | 308 |
| 20270101/11 | 13 | 26 | 3.01 | 11.26 | 14.27 | 12.32 | -0.09 | 192 |
| 20270101/12 | 15 | 5 | 2.86 | -4.05 | -1.19 | -3.01 | +1.31 | 210 |
| 20270101/13 | 15 | 13 | 5.58 | -3.19 | 2.40 | -1.08 | -1.67 | 188 |
| 20270101/14 | 15 | 8 | 4.24 | 6.91 | 11.16 | 8.39 | -1.18 | 174 |
| 20270101/15 | 15 | 10 | 2.52 | 5.86 | 8.38 | 6.76 | +0.14 | 80 |
| 20270101/15 | 15 | 11 | 4.47 | 1.30 | 5.77 | 3.03 | -0.80 | 199 |
| 20270101/16 | 15 | 17 | 8.25 | -2.22 | 6.03 | 0.64 | +0.52 | 145 |
| 20270101/17 | 15 | 23 | 8.46 | -6.00 | 2.46 | -2.95 | +0.81 | 159 |
| 20270101/18 | 16 | 59 | 13.31 | 6.83 | 20.14 | 12.20 | +0.09 | 163 |
| 20270101/19 | 17 | 36 | 8.27 | 4.81 | 13.08 | 7.90 | -0.14 | 243 |
| 20270101/20 | 17 | 27 | 5.64 | -11.92 | -6.28 | -9.91 | -0.24 | 132 |
| 20270101/20 | 17 | 28 | 3.67 | -22.56 | -18.90 | -21.12 | -0.89 | 113 |
| 20270101/21 | 19 | 81 | 8.60 | 54.79 | 63.39 | 57.94 | +0.27 | 261 |
| 20270101/22 | 18 | 102 | 7.37 | -50.28 | -42.90 | -47.72 | +0.05 | 106 |
| 20270101/23 | 11 | 5 | 0.96 | 0.86 | 1.82 | 1.17 | -0.60 | 115 |
| 20270102/00 | 10 | 1 | 0.64 | 0.72 | 1.36 | 0.91 | +0.50 | 112 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 5.61 | -34.16 | -28.54 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| US x Iran effective ceasefire continues through January 3, 2027? | 10.34 | -29.79 | -19.45 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 15.11 | 9.16 | 24.26 |
| Israel x Iran ceasefire continues through January 1, 2027? | 16.55 | 12.89 | 29.44 |
| US strike on Cuba by December 31? | 23.11 | 12.06 | 35.16 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 60.84 | -18.61 | 42.23 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 17.17 | 32.42 | 49.59 |
| US x Iran effective ceasefire continues through January 2, 2027? | 20.18 | 33.94 | 54.12 |
| Israel x Iran ceasefire continues through January 31, 2027? | 23.32 | 37.47 | 60.79 |
| Israel x Iran ceasefire continues through January 2, 2027? | 46.86 | 42.98 | 89.84 |