# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $3.67 (pessimistic $1.68, optimistic $5.28).
- **Fill PnL** (marked to mid): $-0.19 on 3 fills, $19 traded.
- **Net:** $3.49, pessimistic $1.49. That is about $84 per day (pessimistic $36).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $19.13 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $3.30, pessimistic $1.30. Inventory at liquidation $18.94 against $19.13 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +0.70% (pessimistic +0.30%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $3.67 (pessimistic $1.68, optimistic $5.28).
- **Fill PnL** (marked to mid): $-0.19 on 3 fills, $19 traded.
- **Net:** $3.49, pessimistic $1.49. That is about $84 per day (pessimistic $36).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 5 | 3 | 3.67 | -0.19 | 3.49 | 1.49 | +0.74 | 19 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will PPI YoY be 5.2% or less in December? | 0.48 | 0.00 | 0.48 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.55 | 0.00 | 0.55 |
| Will India’s Unemployment Rate increase in December? | 1.08 | -0.19 | 0.89 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 1.36 | 0.00 | 1.36 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will PPI YoY be 5.2% or less in December? | 0.48 | 0.00 | 0.48 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.55 | 0.00 | 0.55 |
| Will India’s Unemployment Rate increase in December? | 1.08 | -0.19 | 0.89 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 1.36 | 0.00 | 1.36 |