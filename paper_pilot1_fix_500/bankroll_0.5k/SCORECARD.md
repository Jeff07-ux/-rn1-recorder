# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 3 (2.1 h of data).
- **Reward:** $5.88 (pessimistic $2.58, optimistic $8.29).
- **Fill PnL** (marked to mid): $3.06 on 11 fills, $82 traded.
- **Net:** $8.94, pessimistic $5.64. That is about $102 per day (pessimistic $64).
- **Hours with a positive net:** 3 of 3.

- **Open inventory now:** $85.29 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1.92, pessimistic $-1.38. Inventory at liquidation $78.27 against $85.29 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +1.79% (pessimistic +1.13%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (2.1 h of data).
- **Reward:** $5.88 (pessimistic $2.58, optimistic $8.29).
- **Fill PnL** (marked to mid): $3.06 on 11 fills, $82 traded.
- **Net:** $8.94, pessimistic $5.64. That is about $102 per day (pessimistic $64).
- **Hours with a positive net:** 3 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 5 | 3 | 3.67 | -0.19 | 3.49 | 1.49 | +0.74 | 19 |
| 20261220/13 | 4 | 8 | 1.86 | 3.25 | 5.11 | 3.98 | -1.82 | 85 |
| 20261220/17 | 4 | 0 | 0.35 | 0.00 | 0.35 | 0.16 | +nan | 85 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 0.04 | 0.00 | 0.04 |
| Will Spider-Man die in Avengers: Doomsday? | 0.09 | 0.00 | 0.09 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 0.16 | 0.00 | 0.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will PPI YoY be 5.2% or less in December? | 0.48 | 0.00 | 0.48 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.97 | 0.00 | 0.97 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 2.01 | 0.76 | 2.77 |
| Will Spider-Man die in Avengers: Doomsday? | 0.09 | 0.00 | 0.09 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 0.16 | 0.00 | 0.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will PPI YoY be 5.2% or less in December? | 0.48 | 0.00 | 0.48 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.97 | 0.00 | 0.97 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 2.01 | 0.76 | 2.77 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 0.73 | 2.30 | 3.03 |