# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $21.67 (pessimistic $9.74, optimistic $27.63).
- **Fill PnL** (marked to mid): $-11.48 on 32 fills, $518 traded.
- **Net:** $10.19, pessimistic $-1.74. That is about $60 per day (pessimistic $-10).
- **Hours with a positive net:** 4 of 5.

- **Open inventory now:** $95.44 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $2.03, pessimistic $-9.90. Inventory at liquidation $87.28 against $95.44 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +1.02% (pessimistic -0.17%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $21.67 (pessimistic $9.74, optimistic $27.63).
- **Fill PnL** (marked to mid): $-11.48 on 32 fills, $518 traded.
- **Net:** $10.19, pessimistic $-1.74. That is about $60 per day (pessimistic $-10).
- **Hours with a positive net:** 4 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 10 | 9 | 6.80 | -3.69 | 3.11 | -0.94 | -2.40 | 158 |
| 20261220/13 | 9 | 12 | 3.03 | 3.08 | 6.11 | 4.52 | +0.60 | 217 |
| 20261220/17 | 7 | 0 | 0.36 | 1.00 | 1.36 | 1.16 | +nan | 218 |
| 20261220/18 | 7 | 8 | 5.59 | -14.19 | -8.60 | -11.04 | -4.46 | 152 |
| 20261220/19 | 8 | 3 | 5.89 | 2.32 | 8.21 | 4.56 | -1.73 | 95 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.35 | -12.57 | -10.21 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.02 | 0.00 | 0.02 |
| Will JOLTS Job Openings be below 7.4M in November? | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.18 | 0.00 | 0.18 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.21 | 0.00 | 0.21 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.24 | 0.00 | 0.24 |
| Will Canada’s December 2026 unemployment rate be 6.4%? | 0.28 | 0.00 | 0.28 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.89 | 0.00 | 0.89 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.92 | 0.00 | 0.92 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 1.30 | 0.00 | 1.30 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 0.64 | 0.76 | 1.40 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.45 | 0.00 | 1.45 |
| Will Mexico GDP growth in Q4 2026 be between 2.0% and 2.5%? | 1.25 | 0.64 | 1.88 |
| Will Spider-Man die in Avengers: Doomsday? | 6.36 | 8.92 | 15.28 |