# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $12.01 (pessimistic $5.62, optimistic $14.66).
- **Fill PnL** (marked to mid): $0.72 on 9 fills, $299 traded.
- **Net:** $12.73, pessimistic $6.34. That is about $100 per day (pessimistic $50).
- **Hours with a positive net:** 3 of 4.

- **Open inventory now:** $199.43 across 4 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +2.55% (pessimistic +1.27%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $12.01 (pessimistic $5.62, optimistic $14.66).
- **Fill PnL** (marked to mid): $0.72 on 9 fills, $299 traded.
- **Net:** $12.73, pessimistic $6.34. That is about $100 per day (pessimistic $50).
- **Hours with a positive net:** 3 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/14 | 5 | 2 | 3.08 | -9.00 | -5.92 | -7.76 | -3.58 | 118 |
| 20261219/15 | 5 | 4 | 5.88 | 3.55 | 9.43 | 6.52 | +1.52 | 195 |
| 20261219/16 | 5 | 0 | 0.39 | 6.27 | 6.65 | 6.45 | +nan | 202 |
| 20261219/16 | 4 | 3 | 2.67 | -0.09 | 2.57 | 1.13 | -2.82 | 199 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 2.21 | -6.69 | -4.48 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 0.73 | -1.49 | -0.77 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.06 | 0.00 | 0.06 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 0.38 | 0.00 | 0.38 |
| Teyonah Parris as Monica Rambeau? | 0.38 | 0.00 | 0.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.47 | 0.00 | 0.47 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.27 | 0.00 | 2.27 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.06 | 0.00 | 0.06 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 0.38 | 0.00 | 0.38 |
| Teyonah Parris as Monica Rambeau? | 0.38 | 0.00 | 0.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.47 | 0.00 | 0.47 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.27 | 0.00 | 2.27 |
| Will Spider-Man die in Avengers: Doomsday? | 3.62 | -0.09 | 3.53 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.85 | 9.00 | 9.85 |