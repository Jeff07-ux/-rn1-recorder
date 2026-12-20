# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $20.51 (pessimistic $9.73, optimistic $27.05).
- **Fill PnL** (marked to mid): $2.46 on 22 fills, $380 traded.
- **Net:** $22.97, pessimistic $12.19. That is about $90 per day (pessimistic $48).
- **Hours with a positive net:** 6 of 7.

- **Open inventory now:** $103.81 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $19.30, pessimistic $8.52. Inventory at liquidation $100.14 against $103.81 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +4.59% (pessimistic +2.44%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $20.51 (pessimistic $9.73, optimistic $27.05).
- **Fill PnL** (marked to mid): $2.46 on 22 fills, $380 traded.
- **Net:** $22.97, pessimistic $12.19. That is about $90 per day (pessimistic $48).
- **Hours with a positive net:** 6 of 7.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Anthropic announces its own chip before 2028? | 1.50 | -3.50 | -2.00 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 0.42 | 0.00 | 0.42 |
| Will PPI YoY be 5.2% or less in December? | 0.48 | 0.00 | 0.48 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 0.48 | 0.00 | 0.48 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 0.73 | 0.00 | 0.73 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 0.92 | 0.00 | 0.92 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.13 | 0.00 | 1.13 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 0.73 | 0.00 | 0.73 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 0.92 | 0.00 | 0.92 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.13 | 0.00 | 1.13 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.58 | 0.00 | 1.58 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 2.01 | 0.76 | 2.77 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 0.73 | 2.30 | 3.03 |
| Will Spider-Man die in Avengers: Doomsday? | 9.14 | 9.92 | 19.06 |