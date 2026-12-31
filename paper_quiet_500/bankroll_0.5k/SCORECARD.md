# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 256 (220.4 h of data).
- **Reward:** $341.63 (pessimistic $138.14, optimistic $481.58).
- **Fill PnL** (marked to mid): $-212.89 on 626 fills, $17,776 traded.
- **Net:** $128.75, pessimistic $-74.74. That is about $14 per day (pessimistic $-8).
- **Hours with a positive net:** 169 of 256.

- **Open inventory now:** $249.77 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $120.57, pessimistic $-82.92. Inventory at liquidation $241.59 against $249.77 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +25.75% (pessimistic -14.95%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $28.58 (pessimistic $10.28, optimistic $42.92).
- **Fill PnL** (marked to mid): $59.22 on 142 fills, $4,175 traded.
- **Net:** $87.81, pessimistic $69.50. That is about $104 per day (pessimistic $82).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261230/19 | 14 | 7 | 1.62 | 8.16 | 9.78 | 8.71 | +0.18 | 176 |
| 20261230/20 | 13 | 13 | 1.90 | 3.41 | 5.31 | 4.02 | -0.57 | 138 |
| 20261230/21 | 13 | 1 | 0.39 | -0.72 | -0.33 | -0.58 | +0.00 | 193 |
| 20261231/00 | 13 | 24 | 1.43 | 7.06 | 8.49 | 7.53 | +0.11 | 218 |
| 20261231/01 | 12 | 16 | 2.05 | 3.73 | 5.78 | 4.38 | -0.29 | 184 |
| 20261231/02 | 12 | 10 | 1.85 | 12.46 | 14.31 | 13.10 | +0.26 | 217 |
| 20261231/03 | 12 | 26 | 2.62 | 8.38 | 10.99 | 9.33 | +0.04 | 250 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.51 | -103.72 | -73.21 |
| Cuban regime falls by December 31, 2027? | 14.50 | -28.49 | -13.98 |
| US x Iran effective ceasefire continues through January 8, 2027? | 5.42 | -17.95 | -12.53 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.16 | -8.00 | -6.84 |
| US x Cuba effective ceasefire continues through December 31, 2026? | 12.99 | -18.70 | -5.71 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.55 | -8.00 | -5.45 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.21 | -9.59 | -4.38 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.12 | -6.91 | -3.79 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.18 | 2.50 | 7.68 |
| Will the Ornn H100 Index be between $2.50 and $2.75 on December 31, 2026? | 9.03 | -0.87 | 8.16 |
| US x Cuba effective ceasefire continues through December 29, 2026? | 8.20 | 0.11 | 8.31 |
| US x Cuba effective ceasefire continues through December 30, 2026? | 16.32 | 0.10 | 16.42 |
| US x Cuba effective ceasefire continues through January 5, 2027? | 4.58 | 12.49 | 17.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 13.18 | 9.37 | 22.56 |
| US x Iran effective ceasefire continues through December 31, 2026? | 17.06 | 22.39 | 39.46 |
| Israel x Iran ceasefire continues through January 31, 2027? | 3.95 | 37.34 | 41.28 |