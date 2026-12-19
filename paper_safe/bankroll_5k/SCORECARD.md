# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $180.80 (pessimistic $90.91, optimistic $261.84).
- **Fill PnL** (marked to mid): $-73.84 on 225 fills, $3,720 traded.
- **Net:** $106.95, pessimistic $17.07. That is about $318 per day (pessimistic $51).
- **Hours with a positive net:** 6 of 9.

- **Open inventory now:** $1,020.21 across 30 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.14% (pessimistic +0.34%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 43 markets with about $4,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $180.80 (pessimistic $90.91, optimistic $261.84).
- **Fill PnL** (marked to mid): $-73.84 on 225 fills, $3,720 traded.
- **Net:** $106.95, pessimistic $17.07. That is about $318 per day (pessimistic $51).
- **Hours with a positive net:** 6 of 9.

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
| 20261219/03 | 43 | 13 | 21.03 | -8.88 | 12.16 | 2.34 | -1.58 | 1,020 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.72 | -22.50 | -21.78 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.31 | -12.18 | -11.87 |
| Taylor Swift pregnant by June 30, 2027? | 2.51 | -12.93 | -10.42 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.10 | -11.49 | -10.39 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.82 | -11.29 | -9.47 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.00 | -9.50 | -7.50 |
| Will "Rockin' Around The Christmas Tree - Brenda Lee" be the #1 US song this wee | 0.41 | -7.50 | -7.09 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 0.66 | -5.45 | -4.79 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.59 | 0.00 | 4.59 |
| Will the average Ornn H100 rental price in February 2027 be above $2.60? | 4.42 | 0.78 | 5.20 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 2.40 | 3.00 | 5.40 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 5.53 | 1.10 | 6.62 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 10.45 | 1.03 | 11.48 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.44 | 11.10 | 11.54 |
| Teyonah Parris as Monica Rambeau? | 3.92 | 27.35 | 31.26 |
| Will Spider-Man die in Avengers: Doomsday? | 18.85 | 18.20 | 37.05 |