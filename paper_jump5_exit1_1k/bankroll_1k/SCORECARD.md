# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $8.83 (pessimistic $4.76, optimistic $10.22).
- **Fill PnL** (marked to mid): $0.33 on 3 fills, $13 traded.
- **Net:** $9.15, pessimistic $5.09. That is about $219 per day (pessimistic $122).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $7.28 across 2 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +0.92% (pessimistic +0.51%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $8.83 (pessimistic $4.76, optimistic $10.22).
- **Fill PnL** (marked to mid): $0.33 on 3 fills, $13 traded.
- **Net:** $9.15, pessimistic $5.09. That is about $219 per day (pessimistic $122).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 10 | 3 | 8.83 | 0.33 | 9.15 | 5.09 | +1.39 | 7 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will the Bank of Israel decrease the Bank of Israel Interest Rate by 25 bps at t | 0.10 | 0.00 | 0.10 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.19 | 0.00 | 0.19 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.24 | 0.00 | 0.24 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.36 | 0.00 | 0.36 |
| Will Tesla deliver between 500000 and 525000 vehicles in Q4 2026 | 0.66 | 0.00 | 0.66 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 0.73 | 0.05 | 0.79 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 0.99 | 0.00 | 0.99 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.19 | 0.00 | 0.19 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.24 | 0.00 | 0.24 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.36 | 0.00 | 0.36 |
| Will Tesla deliver between 500000 and 525000 vehicles in Q4 2026 | 0.66 | 0.00 | 0.66 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 0.73 | 0.05 | 0.79 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 0.99 | 0.00 | 0.99 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.31 | 0.00 | 2.31 |
| Will Spider-Man die in Avengers: Doomsday? | 3.17 | 0.27 | 3.44 |