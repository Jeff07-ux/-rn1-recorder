# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $65.81 (pessimistic $32.59, optimistic $100.68).
- **Fill PnL** (marked to mid): $8.35 on 87 fills, $1,504 traded.
- **Net:** $74.17, pessimistic $40.94. That is about $596 per day (pessimistic $329).
- **Hours with a positive net:** 3 of 3.

- **Open inventory now:** $642.37 across 12 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.48% (pessimistic +0.82%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 46 markets with about $4,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $65.81 (pessimistic $32.59, optimistic $100.68).
- **Fill PnL** (marked to mid): $8.35 on 87 fills, $1,504 traded.
- **Net:** $74.17, pessimistic $40.94. That is about $596 per day (pessimistic $329).
- **Hours with a positive net:** 3 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/20 | 49 | 28 | 23.46 | 8.81 | 32.27 | 20.54 | -2.64 | 250 |
| 20261218/21 | 46 | 27 | 23.04 | -6.36 | 16.68 | 5.68 | -0.29 | 472 |
| 20261218/22 | 46 | 32 | 19.32 | 5.91 | 25.22 | 14.72 | -0.96 | 642 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 4.40 | -15.00 | -10.60 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 0.92 | -9.94 | -9.02 |
| Will "Rockin' Around The Christmas Tree - Brenda Lee" be the #1 US song this wee | 0.41 | -7.50 | -7.09 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 0.66 | -4.35 | -3.70 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | 0.00 | 0.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | 0.00 | 0.14 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 1.53 | 0.29 | 1.82 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.02 | 0.00 | 3.02 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 3.51 | 0.00 | 3.51 |
| Teyonah Parris as Monica Rambeau? | 0.63 | 3.32 | 3.95 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 2.27 | 2.54 | 4.80 |
| Brie Larson as Captain Marvel? | 0.53 | 5.00 | 5.53 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.44 | 11.10 | 11.54 |
| Will Spider-Man die in Avengers: Doomsday? | 3.95 | 22.15 | 26.10 |