# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 195 (167.4 h of data).
- **Reward:** $225.07 (pessimistic $94.74, optimistic $312.69).
- **Fill PnL** (marked to mid): $-238.95 on 304 fills, $8,306 traded.
- **Net:** $-13.88, pessimistic $-144.20. That is about $-2 per day (pessimistic $-21).
- **Hours with a positive net:** 131 of 195.

- **Open inventory now:** $351.07 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-24.49, pessimistic $-154.81. Inventory at liquidation $340.46 against $351.07 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -2.78% (pessimistic -28.84%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $19.26 (pessimistic $5.91, optimistic $22.22).
- **Fill PnL** (marked to mid): $-1.22 on 63 fills, $1,715 traded.
- **Net:** $18.03, pessimistic $4.69. That is about $21 per day (pessimistic $6).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/13 | 7 | 0 | 0.80 | -0.88 | -0.08 | -0.53 | +nan | 155 |
| 20261226/14 | 7 | 0 | 0.72 | 1.12 | 1.84 | 1.43 | +nan | 157 |
| 20261226/15 | 7 | 0 | 0.06 | -0.23 | -0.17 | -0.21 | +nan | 156 |
| 20261226/15 | 7 | 0 | 0.28 | 0.23 | 0.52 | 0.36 | +nan | 157 |
| 20261226/16 | 7 | 1 | 1.21 | 3.27 | 4.48 | 3.89 | +1.00 | 149 |
| 20261226/17 | 7 | 0 | 1.48 | 0.00 | 1.48 | 0.76 | +nan | 149 |
| 20261226/18 | 7 | 0 | 1.57 | 0.00 | 1.57 | 0.85 | +nan | 149 |
| 20261226/19 | 7 | 0 | 1.19 | -4.12 | -2.93 | -3.58 | +nan | 145 |
| 20261226/20 | 7 | 0 | 0.26 | 3.74 | 3.99 | 3.84 | +nan | 148 |
| 20261226/23 | 7 | 1 | 0.75 | 4.62 | 5.37 | 4.87 | -0.00 | 229 |
| 20261227/00 | 7 | 1 | 1.10 | -0.28 | 0.82 | -0.00 | +1.50 | 191 |
| 20261227/01 | 8 | 0 | 1.43 | 1.40 | 2.83 | 1.66 | +nan | 192 |
| 20261227/02 | 8 | 0 | 1.57 | -0.51 | 1.05 | -0.14 | +nan | 192 |
| 20261227/03 | 8 | 2 | 0.89 | 0.39 | 1.28 | 0.57 | +0.50 | 162 |
| 20261227/04 | 8 | 2 | 0.15 | -0.04 | 0.11 | 0.02 | +0.50 | 242 |
| 20261227/04 | 7 | 0 | 0.52 | 0.00 | 0.52 | 0.37 | +nan | 242 |
| 20261227/05 | 6 | 11 | 0.62 | -0.70 | -0.08 | -0.46 | -1.32 | 251 |
| 20261227/06 | 7 | 0 | 1.58 | -0.86 | 0.72 | -0.57 | +nan | 250 |
| 20261227/07 | 7 | 0 | 0.30 | -3.77 | -3.46 | -3.65 | +nan | 246 |
| 20261227/08 | 7 | 7 | 1.48 | -1.14 | 0.34 | -0.28 | +0.50 | 260 |
| 20261227/09 | 7 | 0 | 0.51 | -2.55 | -2.04 | -2.38 | +nan | 257 |
| 20261227/09 | 7 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 257 |
| 20261227/10 | 7 | 1 | 0.32 | 5.61 | 5.93 | 5.71 | +0.50 | 243 |
| 20261227/11 | 7 | 0 | 0.48 | -0.78 | -0.30 | -0.60 | +nan | 242 |
| 20261227/12 | 7 | 2 | 0.56 | 0.29 | 0.85 | 0.44 | +1.00 | 263 |
| 20261227/13 | 7 | 1 | 1.12 | 0.24 | 1.36 | 0.80 | +0.00 | 242 |
| 20261227/14 | 7 | 0 | 0.46 | -1.10 | -0.64 | -0.91 | +nan | 241 |
| 20261227/15 | 7 | 0 | 0.18 | -0.78 | -0.60 | -0.70 | +nan | 240 |
| 20261227/15 | 7 | 2 | 0.30 | 0.00 | 0.30 | 0.17 | -0.50 | 240 |
| 20261227/16 | 7 | 5 | 0.35 | -0.27 | 0.07 | -0.16 | +0.46 | 256 |
| 20261227/17 | 7 | 2 | 0.65 | -4.83 | -4.18 | -4.58 | +0.50 | 249 |
| 20261227/18 | 7 | 17 | 1.49 | 2.45 | 3.94 | 2.85 | -3.76 | 169 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.51 | -103.71 | -73.21 |
| US x Iran effective ceasefire continues through January 8, 2027? | 5.00 | -18.95 | -13.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.16 | -8.00 | -6.84 |
| US x Iran effective ceasefire continues through December 31, 2026? | 11.73 | -17.93 | -6.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.47 | -8.00 | -5.53 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.21 | -9.59 | -4.38 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.34 | -5.62 | -4.27 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.12 | -6.91 | -3.79 |
| Will Raphaël Glucksmann win the most votes in the first round of the 2027 French | 4.10 | 0.00 | 4.10 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.41 | 0.00 | 4.41 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.11 | 0.00 | 5.11 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.28 | 0.00 | 5.28 |
| Will the Ornn H100 Index be between $2.50 and $2.75 on December 31, 2026? | 7.93 | -0.87 | 7.06 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.18 | 2.50 | 7.68 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 10.64 | 9.37 | 20.02 |
| Israel x Iran ceasefire continues through January 31, 2027? | 1.19 | 20.87 | 22.06 |