# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $37.67 (pessimistic $18.92, optimistic $50.51).
- **Fill PnL** (marked to mid): $51.85 on 73 fills, $1,528 traded.
- **Net:** $89.52, pessimistic $70.77. That is about $192 per day (pessimistic $152).
- **Hours with a positive net:** 9 of 13.

- **Open inventory now:** $241.57 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $82.05, pessimistic $63.30. Inventory at liquidation $234.10 against $241.57 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +17.90% (pessimistic +14.15%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 3 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $37.67 (pessimistic $18.92, optimistic $50.51).
- **Fill PnL** (marked to mid): $51.85 on 73 fills, $1,528 traded.
- **Net:** $89.52, pessimistic $70.77. That is about $192 per day (pessimistic $152).
- **Hours with a positive net:** 9 of 13.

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
| 20261220/23 | 4 | 1 | 1.19 | -3.86 | -2.67 | -3.28 | -1.50 | 104 |
| 20261220/23 | 5 | 5 | 5.91 | -12.36 | -6.45 | -8.43 | -6.21 | 193 |
| 20261221/00 | 4 | 12 | 3.40 | 60.12 | 63.52 | 61.58 | -0.34 | 117 |
| 20261221/01 | 4 | 22 | 2.59 | 3.63 | 6.22 | 4.85 | +0.39 | 204 |
| 20261221/02 | 3 | 6 | 0.89 | 14.49 | 15.37 | 14.82 | -0.33 | 242 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 5.06 | -5.04 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 0.42 | 0.00 | 0.42 |
| Will PPI YoY be 5.2% or less in December? | 0.48 | 0.00 | 0.48 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 0.48 | 0.00 | 0.48 |
| Anthropic announces its own chip before 2028? | 3.14 | -2.50 | 0.64 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 0.73 | 0.00 | 0.73 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 0.73 | 0.00 | 0.73 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.82 | 0.00 | 0.82 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 2.14 | 0.00 | 2.14 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 2.01 | 0.76 | 2.77 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 0.73 | 2.30 | 3.03 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 3.57 | 0.00 | 3.57 |
| Will Spider-Man die in Avengers: Doomsday? | 16.35 | 63.35 | 79.70 |