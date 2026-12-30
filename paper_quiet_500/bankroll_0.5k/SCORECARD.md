# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 249 (214.3 h of data).
- **Reward:** $329.78 (pessimistic $134.12, optimistic $466.79).
- **Fill PnL** (marked to mid): $-255.36 on 529 fills, $15,078 traded.
- **Net:** $74.41, pessimistic $-121.25. That is about $8 per day (pessimistic $-14).
- **Hours with a positive net:** 163 of 249.

- **Open inventory now:** $92.83 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $69.04, pessimistic $-126.62. Inventory at liquidation $87.46 against $92.83 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +14.88% (pessimistic -24.25%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $24.40 (pessimistic $8.90, optimistic $39.83).
- **Fill PnL** (marked to mid): $5.44 on 60 fills, $1,968 traded.
- **Net:** $29.84, pessimistic $14.33. That is about $35 per day (pessimistic $17).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261230/09 | 11 | 3 | 1.19 | 5.54 | 6.73 | 6.03 | +1.00 | 125 |
| 20261230/10 | 11 | 0 | 0.38 | -0.37 | 0.01 | -0.23 | +nan | 124 |
| 20261230/10 | 10 | 1 | 0.65 | -1.25 | -0.60 | -1.03 | +0.50 | 129 |
| 20261230/11 | 11 | 4 | 0.92 | 4.30 | 5.22 | 4.60 | -1.00 | 169 |
| 20261230/12 | 11 | 7 | 0.78 | -1.02 | -0.24 | -0.76 | +0.70 | 219 |
| 20261230/13 | 10 | 0 | 0.57 | 0.00 | 0.57 | 0.21 | +nan | 219 |
| 20261230/14 | 10 | 2 | 0.84 | 2.00 | 2.84 | 2.30 | +1.00 | 235 |
| 20261230/15 | 11 | 2 | 1.26 | 2.00 | 3.27 | 2.49 | +1.22 | 237 |
| 20261230/15 | 11 | 0 | 0.10 | -0.50 | -0.40 | -0.46 | +nan | 237 |
| 20261230/16 | 11 | 2 | 1.28 | -5.52 | -4.24 | -5.12 | -2.00 | 226 |
| 20261230/17 | 10 | 7 | 0.85 | 3.51 | 4.36 | 3.82 | +0.69 | 107 |
| 20261230/18 | 12 | 9 | 1.76 | 7.87 | 9.63 | 8.55 | +0.21 | 93 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.51 | -103.72 | -73.21 |
| Cuban regime falls by December 31, 2027? | 14.50 | -28.49 | -13.98 |
| US x Iran effective ceasefire continues through January 8, 2027? | 5.00 | -18.95 | -13.95 |
| US x Cuba effective ceasefire continues through December 31, 2026? | 12.99 | -22.70 | -9.71 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.16 | -8.00 | -6.84 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.55 | -8.00 | -5.45 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.21 | -9.59 | -4.38 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.12 | -6.91 | -3.79 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.18 | 2.50 | 7.68 |
| US x Cuba effective ceasefire continues through December 29, 2026? | 8.20 | 0.11 | 8.31 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 15.42 | -5.99 | 9.42 |
| US x Cuba effective ceasefire continues through January 5, 2027? | 3.68 | 8.71 | 12.40 |
| US x Cuba effective ceasefire continues through December 30, 2026? | 16.32 | 0.10 | 16.42 |
| US x Iran effective ceasefire continues through December 31, 2026? | 16.33 | 0.44 | 16.77 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 12.47 | 9.37 | 21.84 |
| Israel x Iran ceasefire continues through January 31, 2027? | 3.18 | 27.73 | 30.91 |