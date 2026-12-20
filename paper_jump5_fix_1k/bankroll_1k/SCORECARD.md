# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $28.36 (pessimistic $12.68, optimistic $35.76).
- **Fill PnL** (marked to mid): $-31.64 on 38 fills, $699 traded.
- **Net:** $-3.28, pessimistic $-18.96. That is about $-15 per day (pessimistic $-89).
- **Hours with a positive net:** 4 of 6.

- **Open inventory now:** $256.50 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-30.21, pessimistic $-45.89. Inventory at liquidation $229.57 against $256.50 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -0.33% (pessimistic -1.90%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $28.36 (pessimistic $12.68, optimistic $35.76).
- **Fill PnL** (marked to mid): $-31.64 on 38 fills, $699 traded.
- **Net:** $-3.28, pessimistic $-18.96. That is about $-15 per day (pessimistic $-89).
- **Hours with a positive net:** 4 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 10 | 9 | 6.80 | -3.69 | 3.11 | -0.94 | -2.40 | 158 |
| 20261220/13 | 9 | 12 | 3.03 | 3.08 | 6.11 | 4.52 | +0.60 | 217 |
| 20261220/17 | 7 | 0 | 0.36 | 1.00 | 1.36 | 1.16 | +nan | 218 |
| 20261220/18 | 7 | 8 | 5.59 | -14.19 | -8.60 | -11.04 | -4.46 | 152 |
| 20261220/19 | 8 | 3 | 5.89 | 2.32 | 8.21 | 4.56 | -1.73 | 95 |
| 20261220/20 | 9 | 6 | 6.69 | -20.16 | -13.47 | -17.22 | -1.04 | 256 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.35 | -12.57 | -10.21 |
| Anthropic announces its own chip before 2028? | 0.65 | -6.00 | -5.35 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.00 | -3.56 | -2.56 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.02 | 0.00 | 0.02 |
| Will JOLTS Job Openings be below 7.4M in November? | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.18 | 0.00 | 0.18 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.21 | 0.00 | 0.21 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.92 | 0.00 | 0.92 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.16 | 0.00 | 1.16 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 1.30 | 0.00 | 1.30 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 0.64 | 0.76 | 1.40 |
| Will Mexico GDP growth in Q4 2026 be between 2.0% and 2.5%? | 1.25 | 0.64 | 1.88 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 2.06 | 0.00 | 2.06 |
| Will Spider-Man die in Avengers: Doomsday? | 8.85 | -1.68 | 7.17 |