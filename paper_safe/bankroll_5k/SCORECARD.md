# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $113.06 (pessimistic $56.61, optimistic $168.11).
- **Fill PnL** (marked to mid): $18.55 on 147 fills, $2,416 traded.
- **Net:** $131.60, pessimistic $75.16. That is about $623 per day (pessimistic $356).
- **Hours with a positive net:** 5 of 6.

- **Open inventory now:** $631.58 across 17 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.63% (pessimistic +1.50%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 41 markets with about $4,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $113.06 (pessimistic $56.61, optimistic $168.11).
- **Fill PnL** (marked to mid): $18.55 on 147 fills, $2,416 traded.
- **Net:** $131.60, pessimistic $75.16. That is about $623 per day (pessimistic $356).
- **Hours with a positive net:** 5 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/20 | 49 | 28 | 23.46 | 8.81 | 32.27 | 20.54 | -2.64 | 250 |
| 20261218/21 | 46 | 27 | 23.04 | -6.36 | 16.68 | 5.68 | -0.29 | 472 |
| 20261218/22 | 46 | 32 | 19.32 | 5.91 | 25.22 | 14.72 | -0.96 | 642 |
| 20261218/23 | 45 | 40 | 22.39 | 7.73 | 30.12 | 17.96 | -1.32 | 727 |
| 20261218/23 | 40 | 3 | 2.26 | -11.90 | -9.63 | -10.76 | -2.99 | 700 |
| 20261219/00 | 41 | 17 | 22.59 | 14.36 | 36.96 | 27.02 | -1.22 | 632 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 1.39 | -9.94 | -8.55 |
| Will "Rockin' Around The Christmas Tree - Brenda Lee" be the #1 US song this wee | 0.41 | -7.50 | -7.09 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 0.66 | -5.45 | -4.79 |
| Will "All I Want For Christmas Is You - Mariah Carey" be the #2 song this week? | 0.70 | -4.80 | -4.10 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 1.25 | -3.20 | -1.95 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.22 | -8.26 | -1.05 |
| Taylor Swift pregnant by June 30, 2027? | 1.26 | -1.81 | -0.55 |
| Brie Larson as Captain Marvel? | 1.43 | -1.46 | -0.02 |
| Will 4 Jensen Huang affairs be reported by December 31? | 1.19 | 1.59 | 2.77 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 1.38 | 3.00 | 4.38 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.48 | 0.00 | 4.48 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 3.85 | 1.71 | 5.56 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 8.09 | 0.08 | 8.17 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.44 | 11.10 | 11.54 |
| Teyonah Parris as Monica Rambeau? | 2.19 | 20.47 | 22.66 |
| Will Spider-Man die in Avengers: Doomsday? | 6.97 | 22.84 | 29.81 |