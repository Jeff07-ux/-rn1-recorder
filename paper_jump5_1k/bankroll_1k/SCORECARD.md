# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $4.79 (pessimistic $1.93, optimistic $6.88).
- **Fill PnL** (marked to mid): $-10.50 on 3 fills, $158 traded.
- **Net:** $-5.71, pessimistic $-8.57. That is about $-137 per day (pessimistic $-206).
- **Hours with a positive net:** 0 of 1.

- **Open inventory now:** $147.00 across 3 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -0.57% (pessimistic -0.86%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $4.79 (pessimistic $1.93, optimistic $6.88).
- **Fill PnL** (marked to mid): $-10.50 on 3 fills, $158 traded.
- **Net:** $-5.71, pessimistic $-8.57. That is about $-137 per day (pessimistic $-206).
- **Hours with a positive net:** 0 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/14 | 10 | 3 | 4.79 | -10.50 | -5.71 | -8.57 | -2.88 | 147 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 0.78 | -8.50 | -7.72 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.83 | -1.50 | -0.67 |
| Will the Ornn H200 Index be between $5.00 and $5.50 on December 31, 2026? | 0.05 | 0.00 | 0.05 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.64 | -0.50 | 0.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 0.28 | 0.00 | 0.28 |
| Teyonah Parris as Monica Rambeau? | 0.38 | 0.00 | 0.38 |
| Will Winston Peters be the next New Zealand Minister of Foreign Affairs? | 0.40 | 0.00 | 0.40 |
| Will the Ornn H200 Index be between $5.00 and $5.50 on December 31, 2026? | 0.05 | 0.00 | 0.05 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.64 | -0.50 | 0.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 0.28 | 0.00 | 0.28 |
| Teyonah Parris as Monica Rambeau? | 0.38 | 0.00 | 0.38 |
| Will Winston Peters be the next New Zealand Minister of Foreign Affairs? | 0.40 | 0.00 | 0.40 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.47 | 0.00 | 0.47 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.80 | 0.00 | 0.80 |