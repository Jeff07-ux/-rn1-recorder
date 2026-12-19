# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $134.12 (pessimistic $67.22, optimistic $199.31).
- **Fill PnL** (marked to mid): $-15.61 on 171 fills, $2,937 traded.
- **Net:** $118.51, pessimistic $51.61. That is about $468 per day (pessimistic $204).
- **Hours with a positive net:** 5 of 7.

- **Open inventory now:** $755.20 across 21 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.37% (pessimistic +1.03%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 44 markets with about $4,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $134.12 (pessimistic $67.22, optimistic $199.31).
- **Fill PnL** (marked to mid): $-15.61 on 171 fills, $2,937 traded.
- **Net:** $118.51, pessimistic $51.61. That is about $468 per day (pessimistic $204).
- **Hours with a positive net:** 5 of 7.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/20 | 49 | 28 | 23.46 | 8.81 | 32.27 | 20.54 | -2.64 | 250 |
| 20261218/21 | 46 | 27 | 23.04 | -6.36 | 16.68 | 5.68 | -0.29 | 472 |
| 20261218/22 | 46 | 32 | 19.32 | 5.91 | 25.22 | 14.72 | -0.96 | 642 |
| 20261218/23 | 45 | 40 | 22.39 | 7.73 | 30.12 | 17.96 | -1.32 | 727 |
| 20261218/23 | 40 | 3 | 2.26 | -11.90 | -9.63 | -10.76 | -2.99 | 700 |
| 20261219/00 | 41 | 17 | 22.59 | 14.36 | 36.96 | 27.02 | -1.22 | 632 |
| 20261219/01 | 44 | 24 | 21.06 | -34.16 | -13.10 | -23.55 | -2.87 | 755 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.11 | -11.29 | -10.18 |
| Taylor Swift pregnant by June 30, 2027? | 1.88 | -11.57 | -9.69 |
| Will "Rockin' Around The Christmas Tree - Brenda Lee" be the #1 US song this wee | 0.41 | -7.50 | -7.09 |
| Will India’s Unemployment Rate increase in December? | 1.32 | -7.50 | -6.18 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 0.66 | -5.45 | -4.79 |
| Will "All I Want For Christmas Is You - Mariah Carey" be the #2 song this week? | 0.70 | -4.80 | -4.10 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.95 | -6.00 | -4.05 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 1.92 | -5.00 | -3.08 |
| Will Argentina's monthly inflation in December 2026 be between 1.7% and 1.9%? | 2.55 | 0.40 | 2.95 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.59 | 0.00 | 4.59 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 1.72 | 3.00 | 4.72 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 4.51 | 1.71 | 6.22 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 9.39 | 0.32 | 9.70 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.44 | 11.10 | 11.54 |
| Teyonah Parris as Monica Rambeau? | 2.49 | 18.92 | 21.41 |
| Will Spider-Man die in Avengers: Doomsday? | 10.18 | 22.17 | 32.35 |