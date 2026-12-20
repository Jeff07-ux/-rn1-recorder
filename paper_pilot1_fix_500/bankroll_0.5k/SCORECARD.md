# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $9.31 (pessimistic $4.60, optimistic $12.38).
- **Fill PnL** (marked to mid): $-0.85 on 15 fills, $176 traded.
- **Net:** $8.46, pessimistic $3.74. That is about $65 per day (pessimistic $29).
- **Hours with a positive net:** 3 of 4.

- **Open inventory now:** $1.59 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $8.40, pessimistic $3.68. Inventory at liquidation $1.53 against $1.59 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +1.69% (pessimistic +0.75%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $9.31 (pessimistic $4.60, optimistic $12.38).
- **Fill PnL** (marked to mid): $-0.85 on 15 fills, $176 traded.
- **Net:** $8.46, pessimistic $3.74. That is about $65 per day (pessimistic $29).
- **Hours with a positive net:** 3 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 5 | 3 | 3.67 | -0.19 | 3.49 | 1.49 | +0.74 | 19 |
| 20261220/13 | 4 | 8 | 1.86 | 3.25 | 5.11 | 3.98 | -1.82 | 85 |
| 20261220/17 | 4 | 0 | 0.35 | 0.00 | 0.35 | 0.16 | +nan | 85 |
| 20261220/18 | 4 | 4 | 3.43 | -3.91 | -0.49 | -1.89 | -1.78 | 2 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 0.16 | 0.00 | 0.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 0.24 | 0.00 | 0.24 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 0.29 | 0.00 | 0.29 |
| Will PPI YoY be 5.2% or less in December? | 0.48 | 0.00 | 0.48 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.24 | 0.00 | 1.24 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 2.01 | 0.76 | 2.77 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 0.24 | 0.00 | 0.24 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 0.29 | 0.00 | 0.29 |
| Will PPI YoY be 5.2% or less in December? | 0.48 | 0.00 | 0.48 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.24 | 0.00 | 1.24 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 2.01 | 0.76 | 2.77 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 0.73 | 2.30 | 3.03 |
| Will Spider-Man die in Avengers: Doomsday? | 2.77 | 3.11 | 5.88 |