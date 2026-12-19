# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $8.96 (pessimistic $4.22, optimistic $10.71).
- **Fill PnL** (marked to mid): $-5.45 on 6 fills, $211 traded.
- **Net:** $3.50, pessimistic $-1.24. That is about $42 per day (pessimistic $-15).
- **Hours with a positive net:** 1 of 2.

- **Open inventory now:** $195.33 across 3 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +0.70% (pessimistic -0.25%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $8.96 (pessimistic $4.22, optimistic $10.71).
- **Fill PnL** (marked to mid): $-5.45 on 6 fills, $211 traded.
- **Net:** $3.50, pessimistic $-1.24. That is about $42 per day (pessimistic $-15).
- **Hours with a positive net:** 1 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/14 | 5 | 2 | 3.08 | -9.00 | -5.92 | -7.76 | -3.58 | 118 |
| 20261219/15 | 5 | 4 | 5.88 | 3.55 | 9.43 | 6.52 | +1.52 | 195 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.46 | -8.45 | -6.99 |
| Teyonah Parris as Monica Rambeau? | 0.38 | 0.00 | 0.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.47 | 0.00 | 0.47 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.27 | 0.00 | 2.27 |
| Will Spider-Man die in Avengers: Doomsday? | 2.51 | 0.09 | 2.61 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.83 | 2.90 | 3.73 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.46 | -8.45 | -6.99 |
| Teyonah Parris as Monica Rambeau? | 0.38 | 0.00 | 0.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.47 | 0.00 | 0.47 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.27 | 0.00 | 2.27 |
| Will Spider-Man die in Avengers: Doomsday? | 2.51 | 0.09 | 2.61 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.83 | 2.90 | 3.73 |