# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 18 (15.2 h of data).
- **Reward:** $24.15 (pessimistic $9.32, optimistic $30.66).
- **Fill PnL** (marked to mid): $-9.70 on 12 fills, $336 traded.
- **Net:** $14.45, pessimistic $-0.38. That is about $23 per day (pessimistic $-1).
- **Hours with a positive net:** 13 of 18.

- **Open inventory now:** $152.91 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $9.42, pessimistic $-5.41. Inventory at liquidation $147.88 against $152.91 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +2.89% (pessimistic -0.08%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 18 (15.2 h of data).
- **Reward:** $24.15 (pessimistic $9.32, optimistic $30.66).
- **Fill PnL** (marked to mid): $-9.70 on 12 fills, $336 traded.
- **Net:** $14.45, pessimistic $-0.38. That is about $23 per day (pessimistic $-1).
- **Hours with a positive net:** 13 of 18.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 0 | 3.61 | 0.00 | 3.61 | 1.38 | +nan | 0 |
| 20261220/22 | 5 | 0 | 1.10 | 0.00 | 1.10 | 0.48 | +nan | 0 |
| 20261220/23 | 4 | 1 | 0.38 | 0.50 | 0.88 | 0.66 | +2.50 | 12 |
| 20261220/23 | 4 | 5 | 0.85 | -1.57 | -0.73 | -1.26 | -0.50 | 117 |
| 20261221/00 | 5 | 2 | 3.08 | -12.60 | -9.52 | -11.84 | -10.15 | 144 |
| 20261221/01 | 5 | 2 | 2.28 | 5.74 | 8.02 | 6.37 | -2.50 | 139 |
| 20261221/02 | 6 | 0 | 1.52 | 0.00 | 1.52 | 0.59 | +nan | 139 |
| 20261221/03 | 5 | 1 | 1.43 | 4.49 | 5.92 | 5.11 | +0.50 | 95 |
| 20261221/04 | 5 | 0 | 1.15 | 0.76 | 1.91 | 1.30 | +nan | 95 |
| 20261221/04 | 5 | 0 | 0.51 | -1.52 | -1.01 | -1.32 | +nan | 94 |
| 20261221/05 | 5 | 1 | 1.24 | 13.05 | 14.29 | 13.52 | +0.50 | 171 |
| 20261221/06 | 5 | 0 | 1.71 | -17.68 | -15.97 | -16.85 | +nan | 154 |
| 20261221/07 | 5 | 0 | 0.82 | 0.75 | 1.58 | 1.08 | +nan | 155 |
| 20261221/08 | 4 | 0 | 1.07 | 0.00 | 1.07 | 0.41 | +nan | 155 |
| 20261221/09 | 4 | 0 | 0.33 | 0.00 | 0.33 | 0.14 | +nan | 155 |
| 20261221/10 | 4 | 0 | 0.05 | 0.00 | 0.05 | 0.02 | +nan | 155 |
| 20261221/10 | 5 | 0 | 1.68 | -2.63 | -0.95 | -1.82 | +nan | 152 |
| 20261221/11 | 5 | 0 | 1.33 | 1.01 | 2.34 | 1.64 | +nan | 153 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.06 | -9.59 | -6.53 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.01 | 0.00 | 0.01 |
| Israel x Iran ceasefire continues through January 31, 2027? | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.04 | 0.00 | 0.04 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.09 | 0.00 | 0.09 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.06 | 0.00 | 1.06 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.11 | 0.40 | 1.51 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.69 | 0.00 | 1.69 |
| Cuban regime falls by December 31, 2027? | 2.01 | -0.31 | 1.70 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.93 | 0.00 | 1.93 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 2.50 | 0.00 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |