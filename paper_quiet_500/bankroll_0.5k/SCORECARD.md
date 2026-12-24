# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 100 (85.4 h of data).
- **Reward:** $138.92 (pessimistic $57.91, optimistic $193.61).
- **Fill PnL** (marked to mid): $-205.26 on 186 fills, $4,952 traded.
- **Net:** $-66.34, pessimistic $-147.35. That is about $-19 per day (pessimistic $-41).
- **Hours with a positive net:** 66 of 100.

- **Open inventory now:** $141.61 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-74.38, pessimistic $-155.39. Inventory at liquidation $133.57 against $141.61 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -13.27% (pessimistic -29.47%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.1 h of data).
- **Reward:** $26.19 (pessimistic $10.61, optimistic $35.93).
- **Fill PnL** (marked to mid): $-69.46 on 40 fills, $740 traded.
- **Net:** $-43.27, pessimistic $-58.85. That is about $-52 per day (pessimistic $-70).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261223/22 | 6 | 0 | 0.51 | 0.00 | 0.51 | 0.19 | +nan | 127 |
| 20261223/23 | 7 | 0 | 1.18 | -0.30 | 0.88 | 0.20 | +nan | 127 |
| 20261224/00 | 8 | 1 | 0.68 | 1.24 | 1.92 | 1.49 | -0.50 | 106 |
| 20261224/01 | 7 | 0 | 0.47 | 0.00 | 0.47 | 0.17 | +nan | 106 |
| 20261224/01 | 6 | 0 | 1.80 | -0.24 | 1.56 | 0.70 | +nan | 106 |
| 20261224/02 | 6 | 2 | 0.97 | -6.11 | -5.15 | -5.76 | -0.00 | 87 |
| 20261224/03 | 7 | 0 | 0.57 | -0.02 | 0.55 | 0.20 | +nan | 87 |
| 20261224/04 | 8 | 0 | 0.58 | 0.11 | 0.69 | 0.30 | +nan | 87 |
| 20261224/05 | 9 | 0 | 0.41 | -4.83 | -4.42 | -4.69 | +nan | 82 |
| 20261224/06 | 9 | 0 | 0.35 | 0.25 | 0.60 | 0.35 | +nan | 82 |
| 20261224/10 | 6 | 0 | 0.02 | -0.20 | -0.18 | -0.19 | +nan | 82 |
| 20261224/11 | 8 | 4 | 0.96 | -41.40 | -40.44 | -41.02 | -4.22 | 148 |
| 20261224/12 | 6 | 4 | 2.33 | -0.91 | 1.42 | -0.06 | -0.50 | 164 |
| 20261224/13 | 8 | 0 | 1.60 | -0.80 | 0.80 | -0.37 | +nan | 164 |
| 20261224/14 | 8 | 3 | 1.00 | 2.00 | 3.00 | 2.38 | -5.50 | 103 |
| 20261224/15 | 7 | 3 | 1.28 | -8.00 | -6.72 | -7.45 | -3.67 | 119 |
| 20261224/16 | 6 | 7 | 0.28 | -9.13 | -8.85 | -9.01 | -3.17 | 127 |
| 20261224/16 | 6 | 7 | 0.66 | -2.59 | -1.93 | -2.33 | -3.17 | 142 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.51 | -103.71 | -73.20 |
| US x Iran effective ceasefire continues through December 31, 2026? | 5.74 | -13.42 | -7.68 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.16 | -8.00 | -6.84 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.82 | -8.00 | -6.18 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.56 | -11.00 | -4.44 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.21 | -9.59 | -4.38 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.12 | -6.91 | -3.79 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.59 | -7.88 | -1.29 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.98 | -0.07 | 2.91 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.18 | 0.00 | 3.18 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.07 | 0.00 | 4.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.29 | 0.00 | 4.29 |
| Cuban regime falls by December 31, 2027? | 6.70 | -2.40 | 4.30 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.28 | 0.00 | 5.28 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.18 | 2.50 | 7.68 |