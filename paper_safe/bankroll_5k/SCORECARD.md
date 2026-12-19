# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $90.46 (pessimistic $43.95, optimistic $136.15).
- **Fill PnL** (marked to mid): $4.18 on 130 fills, $2,117 traded.
- **Net:** $94.65, pessimistic $48.13. That is about $558 per day (pessimistic $284).
- **Hours with a positive net:** 4 of 5.

- **Open inventory now:** $699.98 across 15 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.89% (pessimistic +0.96%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 40 markets with about $4,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $90.46 (pessimistic $43.95, optimistic $136.15).
- **Fill PnL** (marked to mid): $4.18 on 130 fills, $2,117 traded.
- **Net:** $94.65, pessimistic $48.13. That is about $558 per day (pessimistic $284).
- **Hours with a positive net:** 4 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/20 | 49 | 28 | 23.46 | 8.81 | 32.27 | 20.54 | -2.64 | 250 |
| 20261218/21 | 46 | 27 | 23.04 | -6.36 | 16.68 | 5.68 | -0.29 | 472 |
| 20261218/22 | 46 | 32 | 19.32 | 5.91 | 25.22 | 14.72 | -0.96 | 642 |
| 20261218/23 | 45 | 40 | 22.39 | 7.73 | 30.12 | 17.96 | -1.32 | 727 |
| 20261218/23 | 40 | 3 | 2.26 | -11.90 | -9.63 | -10.76 | -2.99 | 700 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 1.19 | -9.94 | -8.75 |
| Will "Rockin' Around The Christmas Tree - Brenda Lee" be the #1 US song this wee | 0.41 | -7.50 | -7.09 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 0.66 | -5.45 | -4.79 |
| Taylor Swift pregnant by June 30, 2027? | 0.96 | -5.66 | -4.70 |
| Will "All I Want For Christmas Is You - Mariah Carey" be the #2 song this week? | 0.70 | -4.80 | -4.10 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 0.66 | -4.35 | -3.70 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.47 | -8.05 | -1.58 |
| Brie Larson as Captain Marvel? | 1.43 | -1.46 | -0.02 |
| Will "The Hunting Wives: Season 2" be the #2 US Netflix show this week? | 2.11 | 0.00 | 2.11 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.11 | 0.00 | 2.11 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.12 | 0.00 | 4.12 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 5.82 | -0.75 | 5.06 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 3.12 | 2.32 | 5.45 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.44 | 11.10 | 11.54 |
| Teyonah Parris as Monica Rambeau? | 1.39 | 14.64 | 16.03 |
| Will Spider-Man die in Avengers: Doomsday? | 3.95 | 24.62 | 28.57 |