# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 300 (258.3 h of data).
- **Reward:** $592.61 (pessimistic $229.27, optimistic $832.75).
- **Fill PnL** (marked to mid): $-106.54 on 1,975 fills, $52,306 traded.
- **Net:** $486.06, pessimistic $122.73. That is about $45 per day (pessimistic $11).
- **Hours with a positive net:** 204 of 300.

- **Open inventory now:** $101.64 across 19 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $484.55, pessimistic $121.22. Inventory at liquidation $100.13 against $101.64 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +97.21% (pessimistic +24.55%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.8 h of data).
- **Reward:** $169.34 (pessimistic $61.43, optimistic $242.36).
- **Fill PnL** (marked to mid): $49.54 on 936 fills, $24,487 traded.
- **Net:** $218.88, pessimistic $110.97. That is about $265 per day (pessimistic $134).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20270101/20 | 18 | 93 | 4.95 | -26.01 | -21.07 | -24.30 | -0.21 | 181 |
| 20270101/20 | 18 | 63 | 2.93 | -16.52 | -13.59 | -15.50 | +0.21 | 140 |
| 20270101/21 | 19 | 139 | 9.57 | 101.86 | 111.44 | 105.31 | +0.27 | 239 |
| 20270101/22 | 18 | 177 | 6.59 | -30.73 | -24.15 | -28.34 | -0.45 | 2 |
| 20270101/23 | 11 | 4 | 1.97 | 4.05 | 6.02 | 5.19 | -1.03 | 102 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.51 | -103.72 | -73.21 |
| Israel x Iran ceasefire continues through January 8, 2027? | 1.09 | -35.65 | -34.56 |
| US x Iran effective ceasefire continues through January 3, 2027? | 5.52 | -23.99 | -18.48 |
| Cuban regime falls by December 31, 2027? | 14.50 | -28.49 | -13.98 |
| US x Iran effective ceasefire continues through January 4, 2027? | 5.02 | -18.47 | -13.45 |
| US x Cuba effective ceasefire continues through January 31, 2027? | 23.07 | -34.42 | -11.36 |
| Cuban regime falls by June 30, 2027? | 4.43 | -13.42 | -8.99 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 21.49 | -30.02 | -8.54 |
| US x Cuba effective ceasefire continues through January 5, 2027? | 9.09 | 16.40 | 25.49 |
| US x Iran effective ceasefire continues through January 2, 2027? | 22.58 | 19.82 | 42.41 |
| Israel x Iran ceasefire continues through January 1, 2027? | 23.22 | 28.18 | 51.40 |
| US x Iran effective ceasefire continues through December 31, 2026? | 18.32 | 41.94 | 60.25 |
| Israel x Iran ceasefire continues through January 31, 2027? | 27.29 | 33.51 | 60.80 |
| Israel x Iran ceasefire continues through January 3, 2027? | 29.13 | 56.21 | 85.34 |
| Israel x Iran ceasefire continues through January 4, 2027? | 27.70 | 63.26 | 90.96 |
| Israel x Iran ceasefire continues through January 2, 2027? | 49.23 | 64.93 | 114.16 |