# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $3.08 (pessimistic $1.24, optimistic $4.35).
- **Fill PnL** (marked to mid): $-9.00 on 2 fills, $126 traded.
- **Net:** $-5.92, pessimistic $-7.76. That is about $-142 per day (pessimistic $-186).
- **Hours with a positive net:** 0 of 1.

- **Open inventory now:** $117.50 across 2 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -1.18% (pessimistic -1.55%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $3.08 (pessimistic $1.24, optimistic $4.35).
- **Fill PnL** (marked to mid): $-9.00 on 2 fills, $126 traded.
- **Net:** $-5.92, pessimistic $-7.76. That is about $-142 per day (pessimistic $-186).
- **Hours with a positive net:** 0 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/14 | 5 | 2 | 3.08 | -9.00 | -5.92 | -7.76 | -3.58 | 118 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 0.78 | -8.50 | -7.72 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.64 | -0.50 | 0.14 |
| Teyonah Parris as Monica Rambeau? | 0.38 | 0.00 | 0.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.47 | 0.00 | 0.47 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.80 | 0.00 | 0.80 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 0.78 | -8.50 | -7.72 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.64 | -0.50 | 0.14 |
| Teyonah Parris as Monica Rambeau? | 0.38 | 0.00 | 0.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.47 | 0.00 | 0.47 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.80 | 0.00 | 0.80 |