# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 227 (195.1 h of data).
- **Reward:** $306.75 (pessimistic $125.68, optimistic $428.92).
- **Fill PnL** (marked to mid): $-264.78 on 473 fills, $13,195 traded.
- **Net:** $41.97, pessimistic $-139.09. That is about $5 per day (pessimistic $-17).
- **Hours with a positive net:** 149 of 227.

- **Open inventory now:** $218.26 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $37.25, pessimistic $-143.81. Inventory at liquidation $213.54 against $218.26 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +8.39% (pessimistic -27.82%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $73.19 (pessimistic $26.52, optimistic $104.88).
- **Fill PnL** (marked to mid): $-14.22 on 132 fills, $3,702 traded.
- **Net:** $58.97, pessimistic $12.29. That is about $69 per day (pessimistic $14).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/19 | 7 | 0 | 0.63 | 0.00 | 0.63 | 0.20 | +nan | 169 |
| 20261227/20 | 7 | 0 | 0.73 | 0.69 | 1.42 | 0.82 | +nan | 170 |
| 20261227/20 | 7 | 0 | 0.24 | 0.00 | 0.24 | 0.03 | +nan | 170 |
| 20261227/21 | 7 | 2 | 1.66 | 2.84 | 4.50 | 3.06 | -0.17 | 177 |
| 20261227/22 | 7 | 2 | 1.38 | 1.62 | 3.00 | 1.84 | -0.00 | 199 |
| 20261227/23 | 7 | 9 | 1.30 | 11.69 | 13.00 | 11.96 | +0.41 | 241 |
| 20261228/00 | 6 | 0 | 0.68 | -4.58 | -3.90 | -4.41 | +nan | 236 |
| 20261228/01 | 6 | 0 | 0.48 | -2.36 | -1.88 | -2.21 | +nan | 234 |
| 20261228/02 | 6 | 0 | 0.03 | -1.45 | -1.42 | -1.44 | +nan | 232 |
| 20261228/08 | 6 | 0 | 1.24 | 2.36 | 3.60 | 2.86 | +nan | 235 |
| 20261228/09 | 5 | 12 | 1.06 | -5.70 | -4.64 | -5.32 | -0.22 | 109 |
| 20261228/10 | 7 | 1 | 2.14 | -10.38 | -8.24 | -9.57 | -2.50 | 170 |
| 20261228/11 | 7 | 0 | 1.28 | 1.06 | 2.34 | 1.49 | +nan | 171 |
| 20261228/12 | 8 | 6 | 0.80 | -3.61 | -2.81 | -3.34 | +1.20 | 273 |
| 20261228/13 | 7 | 1 | 0.32 | 0.50 | 0.82 | 0.63 | +0.50 | 362 |
| 20261228/13 | 6 | 1 | 0.17 | 10.11 | 10.28 | 10.16 | -5.50 | 351 |
| 20261228/14 | 6 | 21 | 0.44 | -12.09 | -11.64 | -11.96 | -1.59 | 127 |
| 20261228/15 | 7 | 11 | 0.76 | 3.98 | 4.74 | 4.25 | +0.26 | 68 |
| 20261228/16 | 9 | 1 | 0.66 | 0.50 | 1.16 | 0.72 | +0.50 | 78 |
| 20261228/17 | 9 | 1 | 1.06 | 0.50 | 1.56 | 0.81 | -0.00 | 148 |
| 20261228/18 | 8 | 1 | 1.39 | -1.50 | -0.11 | -0.91 | +1.00 | 75 |
| 20261228/19 | 9 | 0 | 0.05 | -1.50 | -1.45 | -1.47 | +nan | 74 |
| 20261228/19 | 8 | 1 | 2.08 | 2.50 | 4.58 | 4.05 | +0.50 | 124 |
| 20261228/20 | 8 | 1 | 2.04 | -4.00 | -1.96 | -2.67 | -1.50 | 168 |
| 20261228/21 | 8 | 0 | 1.07 | 0.00 | 1.07 | 0.52 | +nan | 168 |
| 20261228/22 | 8 | 3 | 1.01 | 0.50 | 1.51 | 0.93 | -0.17 | 188 |
| 20261228/23 | 8 | 4 | 0.73 | 5.97 | 6.69 | 6.19 | +0.60 | 201 |
| 20261229/00 | 7 | 4 | 1.42 | 2.04 | 3.45 | 2.60 | +1.24 | 248 |
| 20261229/00 | 8 | 3 | 1.79 | -5.96 | -4.17 | -5.27 | -2.77 | 208 |
| 20261229/01 | 7 | 17 | 1.74 | 10.74 | 12.49 | 11.31 | -1.03 | 309 |
| 20261229/02 | 8 | 7 | 1.29 | 4.85 | 6.14 | 5.28 | +0.07 | 152 |
| 20261229/03 | 9 | 13 | 4.46 | -11.58 | -7.12 | -10.33 | -0.47 | 150 |
| 20261229/04 | 10 | 29 | 20.04 | -6.52 | 13.52 | 1.28 | -0.66 | 133 |
| 20261229/05 | 9 | 5 | 10.71 | -0.98 | 9.73 | 2.79 | +0.38 | 158 |
| 20261229/05 | 9 | 0 | 0.44 | 0.00 | 0.44 | 0.18 | +nan | 158 |
| 20261229/06 | 10 | 12 | 5.65 | 0.16 | 5.81 | 2.23 | -1.51 | 180 |
| 20261229/07 | 10 | 9 | 7.26 | 2.47 | 9.73 | 4.94 | +0.26 | 108 |
| 20261229/08 | 10 | 4 | 4.53 | -4.93 | -0.40 | -3.27 | -0.25 | 131 |
| 20261229/09 | 10 | 0 | 2.40 | -3.08 | -0.67 | -2.23 | +nan | 128 |
| 20261229/10 | 12 | 1 | 2.23 | -4.05 | -1.82 | -3.19 | +0.50 | 168 |
| 20261229/11 | 10 | 2 | 1.11 | -6.04 | -4.93 | -5.74 | -0.25 | 207 |
| 20261229/18 | 9 | 4 | 0.47 | -3.59 | -3.11 | -3.41 | +1.17 | 205 |
| 20261229/19 | 10 | 1 | 0.55 | 2.50 | 3.05 | 2.68 | +1.00 | 196 |
| 20261229/20 | 11 | 6 | 1.55 | 7.74 | 9.28 | 8.32 | -0.70 | 199 |
| 20261229/21 | 11 | 3 | 0.44 | 0.46 | 0.90 | 0.61 | +0.41 | 180 |
| 20261229/22 | 11 | 1 | 0.92 | -0.93 | -0.01 | -0.61 | +2.50 | 179 |
| 20261229/23 | 11 | 1 | 0.49 | -1.75 | -1.26 | -1.57 | +0.50 | 251 |
| 20261229/23 | 10 | 3 | 0.88 | -2.22 | -1.34 | -1.95 | +0.83 | 218 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.51 | -103.72 | -73.21 |
| Cuban regime falls by December 31, 2027? | 14.50 | -28.49 | -13.98 |
| US x Iran effective ceasefire continues through January 8, 2027? | 5.00 | -18.95 | -13.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.16 | -8.00 | -6.84 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.47 | -8.00 | -5.53 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.21 | -9.59 | -4.38 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.12 | -6.91 | -3.79 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.84 | -5.62 | -3.78 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 7.20 | 0.00 | 7.20 |
| US x Iran effective ceasefire continues through December 31, 2026? | 15.07 | -7.84 | 7.23 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.18 | 2.50 | 7.68 |
| US x Cuba effective ceasefire continues through December 29, 2026? | 8.20 | 0.11 | 8.31 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 14.40 | -5.99 | 8.41 |
| US x Cuba effective ceasefire continues through December 30, 2026? | 16.32 | 0.40 | 16.72 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 12.37 | 9.37 | 21.74 |
| Israel x Iran ceasefire continues through January 31, 2027? | 2.46 | 29.73 | 32.18 |