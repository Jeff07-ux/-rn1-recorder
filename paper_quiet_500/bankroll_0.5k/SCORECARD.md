# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 237 (204.1 h of data).
- **Reward:** $319.17 (pessimistic $130.27, optimistic $450.23).
- **Fill PnL** (marked to mid): $-271.92 on 492 fills, $13,905 traded.
- **Net:** $47.26, pessimistic $-141.65. That is about $6 per day (pessimistic $-17).
- **Hours with a positive net:** 155 of 237.

- **Open inventory now:** $132.01 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $41.44, pessimistic $-147.47. Inventory at liquidation $126.19 against $132.01 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +9.45% (pessimistic -28.33%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $41.36 (pessimistic $14.85, optimistic $66.32).
- **Fill PnL** (marked to mid): $-20.41 on 66 fills, $2,318 traded.
- **Net:** $20.95, pessimistic $-5.56. That is about $24 per day (pessimistic $-6).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261230/00 | 10 | 0 | 1.22 | -2.17 | -0.95 | -1.75 | +nan | 216 |
| 20261230/01 | 10 | 3 | 2.13 | -6.37 | -4.25 | -5.75 | -0.91 | 149 |
| 20261230/02 | 11 | 5 | 1.12 | -1.82 | -0.70 | -1.42 | -0.12 | 233 |
| 20261230/03 | 10 | 2 | 0.47 | 1.71 | 2.18 | 1.91 | -0.17 | 199 |
| 20261230/04 | 10 | 1 | 1.37 | 1.32 | 2.69 | 1.86 | +1.00 | 128 |
| 20261230/04 | 11 | 0 | 0.06 | 0.00 | 0.06 | 0.03 | +nan | 128 |
| 20261230/05 | 11 | 4 | 2.35 | 0.00 | 2.35 | 0.95 | -1.33 | 151 |
| 20261230/06 | 11 | 0 | 1.50 | -0.27 | 1.23 | 0.32 | +nan | 151 |
| 20261230/07 | 12 | 1 | 1.10 | 1.73 | 2.83 | 2.18 | +1.00 | 128 |
| 20261230/08 | 11 | 3 | 1.11 | -1.27 | -0.16 | -0.87 | +0.00 | 132 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.51 | -103.72 | -73.21 |
| Cuban regime falls by December 31, 2027? | 14.50 | -28.49 | -13.98 |
| US x Iran effective ceasefire continues through January 8, 2027? | 5.00 | -18.95 | -13.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.16 | -8.00 | -6.84 |
| US x Cuba effective ceasefire continues through December 31, 2026? | 12.83 | -18.70 | -5.87 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.47 | -8.00 | -5.53 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.21 | -9.59 | -4.38 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.12 | -6.91 | -3.79 |
| Will the Ornn H100 Index be between $2.50 and $2.75 on December 31, 2026? | 7.93 | -0.87 | 7.06 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 7.20 | 0.00 | 7.20 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.18 | 2.50 | 7.68 |
| US x Cuba effective ceasefire continues through December 29, 2026? | 8.20 | 0.11 | 8.31 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 15.05 | -5.99 | 9.06 |
| US x Cuba effective ceasefire continues through December 30, 2026? | 16.32 | 0.40 | 16.72 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 12.47 | 9.37 | 21.84 |
| Israel x Iran ceasefire continues through January 31, 2027? | 2.61 | 27.73 | 30.34 |