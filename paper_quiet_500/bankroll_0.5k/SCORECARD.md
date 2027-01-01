# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 295 (254.2 h of data).
- **Reward:** $566.60 (pessimistic $219.55, optimistic $795.37).
- **Fill PnL** (marked to mid): $-139.19 on 1,499 fills, $40,062 traded.
- **Net:** $427.40, pessimistic $80.36. That is about $40 per day (pessimistic $8).
- **Hours with a positive net:** 202 of 295.

- **Open inventory now:** $192.56 across 18 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $424.82, pessimistic $77.78. Inventory at liquidation $189.98 against $192.56 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +85.48% (pessimistic +16.07%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $177.84 (pessimistic $64.11, optimistic $252.56).
- **Fill PnL** (marked to mid): $43.27 on 645 fills, $16,430 traded.
- **Net:** $221.11, pessimistic $107.38. That is about $257 per day (pessimistic $125).
- **Hours with a positive net:** 20 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/17 | 10 | 7 | 0.85 | 3.51 | 4.36 | 3.82 | +0.69 | 107 |
| 20261230/18 | 12 | 9 | 1.76 | 7.87 | 9.63 | 8.55 | +0.21 | 93 |
| 20261230/19 | 14 | 7 | 1.62 | 8.16 | 9.78 | 8.71 | +0.18 | 176 |
| 20261230/20 | 13 | 13 | 1.90 | 3.41 | 5.31 | 4.02 | -0.57 | 138 |
| 20261230/21 | 13 | 1 | 0.39 | -0.72 | -0.33 | -0.58 | +0.00 | 193 |
| 20261231/00 | 13 | 24 | 1.43 | 7.06 | 8.49 | 7.53 | +0.11 | 218 |
| 20261231/01 | 12 | 16 | 2.05 | 3.73 | 5.78 | 4.38 | -0.29 | 184 |
| 20261231/02 | 12 | 10 | 1.85 | 12.46 | 14.31 | 13.10 | +0.26 | 217 |
| 20261231/03 | 12 | 26 | 2.62 | 8.38 | 10.99 | 9.33 | +0.04 | 250 |
| 20261231/04 | 12 | 18 | 7.29 | 1.24 | 8.54 | 3.84 | +0.08 | 235 |
| 20261231/05 | 11 | 18 | 6.48 | -45.95 | -39.47 | -43.12 | -1.74 | 235 |
| 20261231/05 | 12 | 1 | 3.50 | 1.55 | 5.06 | 2.85 | +0.75 | 242 |
| 20261231/06 | 11 | 11 | 2.75 | 17.20 | 19.95 | 18.18 | -0.30 | 231 |
| 20261231/07 | 12 | 6 | 2.93 | 0.33 | 3.26 | 1.40 | -0.79 | 202 |
| 20261231/08 | 13 | 42 | 2.67 | 18.92 | 21.59 | 19.83 | +0.06 | 191 |
| 20261231/09 | 14 | 17 | 2.90 | 8.64 | 11.54 | 9.50 | +0.00 | 243 |
| 20261231/10 | 15 | 28 | 2.64 | 3.49 | 6.13 | 4.41 | -0.72 | 189 |
| 20261231/11 | 16 | 22 | 2.49 | 3.17 | 5.67 | 4.11 | -0.27 | 226 |
| 20261231/12 | 15 | 10 | 2.18 | -4.80 | -2.62 | -4.02 | +0.07 | 44 |
| 20261231/13 | 17 | 8 | 3.40 | 4.63 | 8.04 | 6.13 | -1.40 | 62 |
| 20261231/14 | 16 | 2 | 2.71 | 3.67 | 6.38 | 4.59 | -0.04 | 56 |
| 20261231/15 | 17 | 24 | 2.18 | 10.24 | 12.42 | 10.99 | +0.08 | 137 |
| 20261231/16 | 17 | 9 | 1.21 | 4.45 | 5.66 | 4.88 | +0.23 | 154 |
| 20261231/16 | 15 | 12 | 1.77 | 3.65 | 5.42 | 4.16 | +0.35 | 207 |
| 20261231/17 | 15 | 56 | 3.56 | 8.76 | 12.33 | 10.12 | +0.62 | 226 |
| 20261231/18 | 16 | 34 | 4.61 | 11.95 | 16.56 | 13.84 | +0.30 | 187 |
| 20261231/19 | 16 | 42 | 7.81 | 1.51 | 9.32 | 4.19 | -0.14 | 170 |
| 20261231/20 | 16 | 37 | 11.70 | 6.30 | 18.00 | 10.49 | +0.42 | 139 |
| 20261231/21 | 13 | 16 | 6.83 | -2.14 | 4.69 | 0.15 | +0.25 | 159 |
| 20261231/21 | 11 | 3 | 1.69 | -2.81 | -1.12 | -2.21 | +0.47 | 198 |
| 20261231/22 | 11 | 22 | 8.10 | 8.38 | 16.48 | 11.20 | +0.35 | 152 |
| 20261231/23 | 12 | 33 | 19.85 | 18.21 | 38.06 | 25.45 | +0.33 | 157 |
| 20270101/00 | 12 | 25 | 14.40 | 2.83 | 17.23 | 7.99 | -0.01 | 123 |
| 20270101/01 | 13 | 10 | 8.46 | 3.99 | 12.45 | 6.83 | -1.68 | 178 |
| 20270101/02 | 14 | 12 | 8.71 | -3.56 | 5.15 | -0.32 | -0.02 | 186 |
| 20270101/03 | 14 | 5 | 3.49 | -6.58 | -3.09 | -5.29 | -2.62 | 245 |
| 20270101/09 | 14 | 5 | 0.88 | -17.95 | -17.07 | -17.67 | -1.10 | 141 |
| 20270101/10 | 14 | 27 | 6.56 | 0.92 | 7.47 | 3.19 | +0.13 | 123 |
| 20270101/11 | 14 | 17 | 3.56 | 6.53 | 10.09 | 7.75 | +0.09 | 232 |
| 20270101/12 | 15 | 13 | 3.47 | -2.90 | 0.57 | -1.64 | +0.82 | 260 |
| 20270101/13 | 15 | 18 | 4.57 | 2.85 | 7.41 | 4.30 | -0.77 | 217 |
| 20270101/14 | 16 | 13 | 5.03 | -0.33 | 4.70 | 1.36 | +0.76 | 196 |
| 20270101/15 | 16 | 7 | 3.48 | 4.08 | 7.57 | 5.38 | +0.38 | 204 |
| 20270101/15 | 15 | 9 | 6.24 | 0.56 | 6.80 | 2.78 | -0.71 | 214 |
| 20270101/16 | 15 | 39 | 11.33 | -7.25 | 4.07 | -3.21 | -0.22 | 137 |
| 20270101/17 | 16 | 46 | 10.39 | -18.64 | -8.25 | -14.91 | -0.47 | 183 |
| 20270101/18 | 17 | 71 | 15.69 | 3.60 | 19.30 | 9.87 | +0.08 | 114 |
| 20270101/19 | 18 | 85 | 7.44 | 24.96 | 32.40 | 27.71 | +0.37 | 193 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.51 | -103.72 | -73.21 |
| US x Iran effective ceasefire continues through January 3, 2027? | 5.52 | -24.00 | -18.48 |
| Cuban regime falls by December 31, 2027? | 14.50 | -28.49 | -13.98 |
| US x Iran effective ceasefire continues through January 4, 2027? | 5.02 | -17.91 | -12.89 |
| US x Cuba effective ceasefire continues through January 31, 2027? | 23.07 | -34.43 | -11.36 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 21.49 | -30.02 | -8.54 |
| Cuban regime falls by June 30, 2027? | 4.43 | -12.52 | -8.09 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.16 | -8.00 | -6.84 |
| US x Cuba effective ceasefire continues through January 5, 2027? | 9.09 | 16.40 | 25.49 |
| US x Iran effective ceasefire continues through January 2, 2027? | 22.52 | 15.78 | 38.30 |
| Israel x Iran ceasefire continues through January 1, 2027? | 22.64 | 19.57 | 42.21 |
| Israel x Iran ceasefire continues through January 4, 2027? | 24.70 | 20.41 | 45.11 |
| Israel x Iran ceasefire continues through January 3, 2027? | 25.68 | 29.73 | 55.41 |
| US x Iran effective ceasefire continues through December 31, 2026? | 18.32 | 41.94 | 60.25 |
| Israel x Iran ceasefire continues through January 31, 2027? | 23.24 | 59.04 | 82.28 |
| Israel x Iran ceasefire continues through January 2, 2027? | 42.54 | 43.29 | 85.83 |