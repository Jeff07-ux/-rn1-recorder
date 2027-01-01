# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 283 (244.0 h of data).
- **Reward:** $487.97 (pessimistic $191.05, optimistic $679.28).
- **Fill PnL** (marked to mid): $-135.62 on 1,149 fills, $30,769 traded.
- **Net:** $352.35, pessimistic $55.43. That is about $35 per day (pessimistic $5).
- **Hours with a positive net:** 192 of 283.

- **Open inventory now:** $245.49 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $347.53, pessimistic $50.61. Inventory at liquidation $240.67 against $245.49 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +70.47% (pessimistic +11.09%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.5 h of data).
- **Reward:** $129.06 (pessimistic $46.19, optimistic $175.20).
- **Fill PnL** (marked to mid): $120.42 on 486 fills, $12,008 traded.
- **Net:** $249.48, pessimistic $166.61. That is about $278 per day (pessimistic $186).
- **Hours with a positive net:** 21 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.51 | -103.72 | -73.21 |
| Cuban regime falls by December 31, 2027? | 14.50 | -28.49 | -13.98 |
| US x Cuba effective ceasefire continues through January 31, 2027? | 23.07 | -34.42 | -11.36 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 21.49 | -30.03 | -8.54 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.16 | -8.00 | -6.84 |
| US x Cuba effective ceasefire continues through December 31, 2026? | 12.99 | -18.70 | -5.71 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.55 | -8.00 | -5.45 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.21 | -9.59 | -4.38 |
| US x Cuba effective ceasefire continues through January 8, 2027? | 5.97 | 15.35 | 21.32 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 13.26 | 9.37 | 22.63 |
| Israel x Iran ceasefire continues through January 1, 2027? | 18.37 | 8.16 | 26.53 |
| Israel x Iran ceasefire continues through January 3, 2027? | 17.32 | 12.88 | 30.20 |
| Israel x Iran ceasefire continues through January 4, 2027? | 17.46 | 14.23 | 31.69 |
| US x Iran effective ceasefire continues through December 31, 2026? | 18.32 | 41.94 | 60.25 |
| Israel x Iran ceasefire continues through January 2, 2027? | 33.39 | 28.33 | 61.72 |
| Israel x Iran ceasefire continues through January 31, 2027? | 16.92 | 52.91 | 69.83 |