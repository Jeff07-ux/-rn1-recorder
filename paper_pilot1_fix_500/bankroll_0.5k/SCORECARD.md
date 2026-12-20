# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $23.70 (pessimistic $11.41, optimistic $31.29).
- **Fill PnL** (marked to mid): $-10.17 on 27 fills, $495 traded.
- **Net:** $13.53, pessimistic $1.24. That is about $46 per day (pessimistic $4).
- **Hours with a positive net:** 6 of 8.

- **Open inventory now:** $106.18 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $7.53, pessimistic $-4.76. Inventory at liquidation $100.18 against $106.18 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +2.71% (pessimistic +0.25%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 3 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $23.70 (pessimistic $11.41, optimistic $31.29).
- **Fill PnL** (marked to mid): $-10.17 on 27 fills, $495 traded.
- **Net:** $13.53, pessimistic $1.24. That is about $46 per day (pessimistic $4).
- **Hours with a positive net:** 6 of 8.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 5 | 3 | 3.67 | -0.19 | 3.49 | 1.49 | +0.74 | 19 |
| 20261220/13 | 4 | 8 | 1.86 | 3.25 | 5.11 | 3.98 | -1.82 | 85 |
| 20261220/17 | 4 | 0 | 0.35 | 0.00 | 0.35 | 0.16 | +nan | 85 |
| 20261220/18 | 4 | 4 | 3.43 | -3.91 | -0.49 | -1.89 | -1.78 | 2 |
| 20261220/19 | 4 | 1 | 2.39 | -2.19 | 0.20 | -1.21 | -2.00 | 34 |
| 20261220/20 | 4 | 5 | 4.47 | 5.40 | 9.87 | 7.45 | +0.50 | 57 |
| 20261220/21 | 4 | 1 | 4.35 | 0.10 | 4.45 | 2.20 | +0.50 | 104 |
| 20261220/22 | 3 | 5 | 3.19 | -12.63 | -9.44 | -10.95 | +1.08 | 106 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Anthropic announces its own chip before 2028? | 2.18 | -3.50 | -1.32 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 0.42 | 0.00 | 0.42 |
| Will PPI YoY be 5.2% or less in December? | 0.48 | 0.00 | 0.48 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 0.48 | 0.00 | 0.48 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 0.73 | 0.00 | 0.73 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.13 | 0.00 | 1.13 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 0.73 | 0.00 | 0.73 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.13 | 0.00 | 1.13 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.54 | 0.00 | 1.54 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.58 | 0.00 | 1.58 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 2.01 | 0.76 | 2.77 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 0.73 | 2.30 | 3.03 |
| Will Spider-Man die in Avengers: Doomsday? | 11.03 | -2.71 | 8.32 |