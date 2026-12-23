# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 68 (58.2 h of data).
- **Reward:** $95.86 (pessimistic $40.25, optimistic $135.21).
- **Fill PnL** (marked to mid): $-30.53 on 121 fills, $3,497 traded.
- **Net:** $65.34, pessimistic $9.72. That is about $27 per day (pessimistic $4).
- **Hours with a positive net:** 47 of 68.

- **Open inventory now:** $109.90 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $63.49, pessimistic $7.87. Inventory at liquidation $108.05 against $109.90 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +13.07% (pessimistic +1.94%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $36.67 (pessimistic $16.04, optimistic $55.64).
- **Fill PnL** (marked to mid): $-26.17 on 91 fills, $2,700 traded.
- **Net:** $10.51, pessimistic $-10.12. That is about $13 per day (pessimistic $-12).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/14 | 4 | 0 | 1.06 | 0.00 | 1.06 | 0.45 | +nan | 151 |
| 20261221/15 | 4 | 0 | 1.31 | 0.00 | 1.31 | 0.74 | +nan | 151 |
| 20261221/15 | 4 | 0 | 0.11 | 0.00 | 0.11 | 0.05 | +nan | 151 |
| 20261221/16 | 4 | 0 | 2.65 | -0.75 | 1.90 | 0.14 | +nan | 132 |
| 20261221/17 | 4 | 0 | 1.34 | 0.00 | 1.34 | 0.53 | +nan | 132 |
| 20261221/18 | 4 | 0 | 0.99 | 0.00 | 0.99 | 0.35 | +nan | 132 |
| 20261221/19 | 4 | 0 | 1.19 | 0.00 | 1.19 | 0.56 | +nan | 132 |
| 20261221/20 | 4 | 0 | 0.88 | 0.00 | 0.88 | 0.42 | +nan | 132 |
| 20261221/23 | 4 | 0 | 0.37 | 0.00 | 0.37 | 0.16 | +nan | 132 |
| 20261222/00 | 4 | 1 | 1.40 | -1.50 | -0.10 | -0.95 | -1.00 | 148 |
| 20261222/01 | 5 | 1 | 2.20 | -3.50 | -1.30 | -2.54 | -0.50 | 158 |
| 20261222/02 | 5 | 0 | 1.64 | 0.00 | 1.64 | 0.81 | +nan | 158 |
| 20261222/03 | 5 | 0 | 1.88 | 3.00 | 4.88 | 3.95 | +nan | 161 |
| 20261222/04 | 5 | 0 | 1.99 | -1.00 | 0.99 | -0.38 | +nan | 160 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.21 | -9.59 | -4.38 |
| US x Iran effective ceasefire continues through January 8, 2027? | 0.95 | -1.45 | -0.50 |
| Israel x Iran ceasefire continues through January 31, 2027? | 0.02 | 0.00 | 0.02 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.03 | 0.00 | 0.03 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.18 | 0.00 | 3.18 |
| Cuban regime falls by December 31, 2027? | 4.49 | -1.20 | 3.29 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.07 | 0.00 | 4.07 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 23.54 | -19.40 | 4.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.23 | 0.00 | 4.23 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.28 | 0.00 | 5.28 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.18 | 2.50 | 7.68 |