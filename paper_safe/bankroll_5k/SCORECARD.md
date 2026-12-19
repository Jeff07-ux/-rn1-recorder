# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $159.76 (pessimistic $79.69, optimistic $233.48).
- **Fill PnL** (marked to mid): $-64.97 on 212 fills, $3,561 traded.
- **Net:** $94.80, pessimistic $14.72. That is about $322 per day (pessimistic $50).
- **Hours with a positive net:** 5 of 8.

- **Open inventory now:** $1,020.87 across 28 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.90% (pessimistic +0.29%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 47 markets with about $5,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $159.76 (pessimistic $79.69, optimistic $233.48).
- **Fill PnL** (marked to mid): $-64.97 on 212 fills, $3,561 traded.
- **Net:** $94.80, pessimistic $14.72. That is about $322 per day (pessimistic $50).
- **Hours with a positive net:** 5 of 8.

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
| 20261219/02 | 47 | 41 | 25.65 | -49.36 | -23.71 | -36.89 | -5.48 | 1,021 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.38 | -16.69 | -16.31 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.31 | -13.86 | -13.55 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.59 | -11.29 | -9.70 |
| Taylor Swift pregnant by June 30, 2027? | 2.12 | -11.53 | -9.41 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.77 | -9.50 | -7.73 |
| Will "Rockin' Around The Christmas Tree - Brenda Lee" be the #1 US song this wee | 0.41 | -7.50 | -7.09 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.49 | -6.00 | -5.51 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 0.66 | -5.45 | -4.79 |
| Brie Larson as Captain Marvel? | 1.69 | 2.69 | 4.38 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.59 | 0.00 | 4.59 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 2.07 | 3.00 | 5.07 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 4.99 | 1.71 | 6.70 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 10.04 | 0.14 | 10.18 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.44 | 11.10 | 11.54 |
| Teyonah Parris as Monica Rambeau? | 3.06 | 21.94 | 25.00 |
| Will Spider-Man die in Avengers: Doomsday? | 14.21 | 16.61 | 30.81 |