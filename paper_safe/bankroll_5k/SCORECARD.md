# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $23.46 (pessimistic $11.73, optimistic $34.34).
- **Fill PnL** (marked to mid): $8.81 on 28 fills, $483 traded.
- **Net:** $32.27, pessimistic $20.54. That is about $774 per day (pessimistic $492).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $249.65 across 6 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.65% (pessimistic +0.41%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 49 markets with about $5,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $23.46 (pessimistic $11.73, optimistic $34.34).
- **Fill PnL** (marked to mid): $8.81 on 28 fills, $483 traded.
- **Net:** $32.27, pessimistic $20.54. That is about $774 per day (pessimistic $492).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/20 | 49 | 28 | 23.46 | 8.81 | 32.27 | 20.54 | -2.64 | 250 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.66 | -2.45 | -1.79 |
| Taylor Swift pregnant by June 30, 2027? | 0.34 | -1.50 | -1.16 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 0.27 | -0.35 | -0.08 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 0.18 | 0.00 | 0.18 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.19 | 0.00 | 0.19 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.22 | 0.00 | 0.22 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.86 | 0.00 | 0.86 |
| Will the Bank of Israel decrease the Bank of Israel Interest Rate by 25 bps at t | 0.87 | 0.00 | 0.87 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 1.12 | 0.00 | 1.12 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 1.23 | 0.00 | 1.23 |
| Will Bill Clinton be named in newly released Epstein files by March 31, 2027? | 1.27 | 0.00 | 1.27 |
| Will Spider-Man die in Avengers: Doomsday? | 2.23 | 2.01 | 4.24 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.44 | 11.10 | 11.54 |