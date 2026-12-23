# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 82 (70.3 h of data).
- **Reward:** $123.29 (pessimistic $51.87, optimistic $172.55).
- **Fill PnL** (marked to mid): $-134.33 on 155 fills, $4,395 traded.
- **Net:** $-11.04, pessimistic $-82.47. That is about $-4 per day (pessimistic $-28).
- **Hours with a positive net:** 55 of 82.

- **Open inventory now:** $127.43 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-18.97, pessimistic $-90.40. Inventory at liquidation $119.50 against $127.43 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -2.21% (pessimistic -16.49%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $42.95 (pessimistic $18.39, optimistic $58.38).
- **Fill PnL** (marked to mid): $-119.68 on 61 fills, $1,886 traded.
- **Net:** $-76.73, pessimistic $-101.29. That is about $-92 per day (pessimistic $-122).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/04 | 5 | 0 | 0.51 | 0.00 | 0.51 | 0.25 | +nan | 160 |
| 20261222/05 | 5 | 0 | 1.28 | -2.00 | -0.72 | -1.28 | +nan | 158 |
| 20261222/06 | 5 | 0 | 1.39 | -1.00 | 0.39 | -0.26 | +nan | 157 |
| 20261222/07 | 5 | 3 | 2.08 | 5.91 | 7.99 | 6.57 | -4.83 | 143 |
| 20261222/08 | 5 | 2 | 1.88 | -4.78 | -2.91 | -4.27 | -1.50 | 153 |
| 20261222/09 | 5 | 0 | 0.97 | 3.64 | 4.61 | 4.06 | +nan | 157 |
| 20261222/10 | 4 | 0 | 0.62 | 1.76 | 2.38 | 2.05 | +nan | 158 |
| 20261222/10 | 4 | 3 | 1.99 | 0.72 | 2.71 | 1.57 | -1.50 | 145 |
| 20261222/11 | 4 | 5 | 1.58 | 1.73 | 3.31 | 2.40 | +1.12 | 249 |
| 20261222/12 | 5 | 3 | 0.98 | 4.88 | 5.86 | 5.34 | -6.12 | 156 |
| 20261222/13 | 4 | 2 | 1.69 | 1.32 | 3.01 | 2.17 | +1.00 | 175 |
| 20261222/14 | 4 | 2 | 1.20 | -7.28 | -6.08 | -6.80 | +0.17 | 208 |
| 20261222/15 | 5 | 4 | 1.82 | -8.79 | -6.97 | -8.07 | -2.07 | 220 |
| 20261222/15 | 3 | 0 | 0.82 | 1.95 | 2.77 | 2.28 | +nan | 222 |
| 20261222/16 | 5 | 2 | 2.36 | 11.66 | 14.02 | 12.67 | +0.50 | 209 |
| 20261222/17 | 5 | 5 | 2.49 | 6.22 | 8.71 | 7.44 | -0.40 | 221 |
| 20261222/18 | 5 | 12 | 1.16 | -2.81 | -1.65 | -2.34 | +0.07 | 139 |
| 20261222/19 | 5 | 7 | 1.50 | 0.46 | 1.96 | 1.04 | -1.01 | 203 |
| 20261222/20 | 6 | 9 | 2.10 | -1.60 | 0.50 | -0.57 | -0.19 | 227 |
| 20261222/20 | 5 | 0 | 0.02 | 0.37 | 0.39 | 0.38 | +nan | 228 |
| 20261222/21 | 5 | 2 | 1.49 | -1.60 | -0.11 | -0.99 | +0.75 | 176 |
| 20261222/22 | 5 | 7 | 2.28 | -6.12 | -3.85 | -5.02 | -1.37 | 136 |
| 20261222/23 | 4 | 4 | 0.96 | -1.96 | -1.01 | -1.59 | +0.70 | 151 |
| 20261223/00 | 3 | 8 | 1.26 | -2.10 | -0.85 | -1.62 | -0.16 | 283 |
| 20261223/01 | 4 | 4 | 0.50 | -8.29 | -7.79 | -8.06 | +0.18 | 219 |
| 20261223/02 | 4 | 9 | 0.62 | -12.45 | -11.82 | -12.21 | -0.73 | 126 |
| 20261223/03 | 4 | 0 | 0.18 | 5.79 | 5.97 | 5.86 | +nan | 132 |
| 20261223/04 | 3 | 4 | 2.94 | 0.57 | 3.51 | 1.86 | -1.50 | 104 |
| 20261223/05 | 3 | 4 | 3.81 | 7.35 | 11.17 | 8.86 | +0.58 | 118 |
| 20261223/06 | 3 | 3 | 2.19 | -23.96 | -21.78 | -23.03 | -4.00 | 165 |
| 20261223/07 | 4 | 2 | 1.78 | 4.55 | 6.33 | 5.27 | +0.05 | 99 |
| 20261223/08 | 6 | 0 | 3.03 | 7.68 | 10.71 | 9.29 | +nan | 107 |
| 20261223/09 | 4 | 0 | 0.13 | -0.96 | -0.83 | -0.91 | +nan | 106 |
| 20261223/09 | 4 | 1 | 0.34 | 3.84 | 4.18 | 3.97 | -0.00 | 110 |
| 20261223/10 | 3 | 1 | 3.15 | -9.92 | -6.77 | -8.45 | -6.50 | 194 |
| 20261223/11 | 5 | 9 | 2.82 | -41.02 | -38.19 | -39.84 | -2.97 | 197 |
| 20261223/12 | 5 | 5 | 2.86 | -2.26 | 0.61 | -1.19 | -0.20 | 229 |
| 20261223/13 | 5 | 0 | 2.49 | -25.16 | -22.67 | -24.12 | +nan | 203 |
| 20261223/14 | 4 | 0 | 1.07 | -7.40 | -6.33 | -6.95 | +nan | 196 |
| 20261223/14 | 5 | 2 | 1.17 | -15.78 | -14.61 | -15.30 | +1.00 | 253 |
| 20261223/15 | 6 | 8 | 1.42 | -3.73 | -2.31 | -3.18 | +1.14 | 123 |
| 20261223/16 | 6 | 0 | 1.88 | 0.00 | 1.88 | 0.81 | +nan | 123 |
| 20261223/17 | 7 | 2 | 2.08 | -1.46 | 0.62 | -0.59 | -1.36 | 147 |
| 20261223/18 | 9 | 0 | 1.75 | 0.50 | 2.25 | 1.24 | +nan | 148 |
| 20261223/19 | 8 | 0 | 1.62 | -0.61 | 1.01 | 0.03 | +nan | 147 |
| 20261223/19 | 6 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 147 |
| 20261223/20 | 6 | 2 | 1.57 | 2.62 | 4.18 | 3.31 | +0.50 | 94 |
| 20261223/21 | 9 | 5 | 3.48 | 0.42 | 3.90 | 2.02 | -7.50 | 127 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.51 | -103.71 | -73.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.28 | -11.40 | -6.11 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.21 | -9.59 | -4.38 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.45 | -7.88 | -1.43 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.51 | -2.14 | -0.63 |
| US x Iran effective ceasefire continues through January 8, 2027? | 0.95 | -1.45 | -0.50 |
| Israel x Iran ceasefire continues through January 31, 2027? | 0.02 | 0.00 | 0.02 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.03 | 0.00 | 0.03 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.98 | -0.07 | 2.91 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.18 | 0.00 | 3.18 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.07 | 0.00 | 4.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.23 | 0.00 | 4.23 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.28 | 0.00 | 5.28 |
| Cuban regime falls by December 31, 2027? | 5.55 | 1.36 | 6.90 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.18 | 2.50 | 7.68 |