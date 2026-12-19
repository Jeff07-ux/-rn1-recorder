# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 16 (14.2 h of data).
- **Reward:** $283.63 (pessimistic $134.36, optimistic $410.06).
- **Fill PnL** (marked to mid): $-271.56 on 342 fills, $5,775 traded.
- **Net:** $12.06, pessimistic $-137.20. That is about $20 per day (pessimistic $-233).
- **Hours with a positive net:** 8 of 16.

- **Open inventory now:** $1,634.28 across 41 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.24% (pessimistic -2.74%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 46 markets with about $4,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 16 (14.2 h of data).
- **Reward:** $283.63 (pessimistic $134.36, optimistic $410.06).
- **Fill PnL** (marked to mid): $-271.56 on 342 fills, $5,775 traded.
- **Net:** $12.06, pessimistic $-137.20. That is about $20 per day (pessimistic $-233).
- **Hours with a positive net:** 8 of 16.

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
| 20261219/04 | 47 | 5 | 17.92 | -26.47 | -8.55 | -18.45 | -5.50 | 1,012 |
| 20261219/05 | 44 | 7 | 5.52 | -7.36 | -1.84 | -5.15 | -1.67 | 1,072 |
| 20261219/05 | 43 | 3 | 9.48 | -8.25 | 1.24 | -4.32 | -6.14 | 1,078 |
| 20261219/06 | 44 | 29 | 15.85 | -43.57 | -27.71 | -36.94 | -3.82 | 1,253 |
| 20261219/07 | 41 | 23 | 16.38 | -52.63 | -36.25 | -45.38 | -3.02 | 1,391 |
| 20261219/08 | 44 | 24 | 18.19 | 27.50 | 45.69 | 35.09 | -0.36 | 1,379 |
| 20261219/09 | 46 | 26 | 19.49 | -86.96 | -67.47 | -79.11 | -9.84 | 1,634 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 8.14 | -51.42 | -43.28 |
| Taylor Swift pregnant by June 30, 2027? | 5.41 | -32.73 | -27.32 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.72 | -22.50 | -21.78 |
| Will Spider-Man die in Avengers: Doomsday? | 25.69 | -41.38 | -15.69 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 5.91 | -21.11 | -15.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.82 | -11.29 | -9.47 |
| Will India’s Unemployment Rate decrease in December? | 1.02 | -9.45 | -8.43 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 2.11 | -9.56 | -7.45 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.96 | 0.00 | 4.96 |
| Will the average Ornn H100 rental price in February 2027 be above $2.60? | 7.43 | -1.09 | 6.34 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 3.59 | 3.00 | 6.59 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.7%? | 4.73 | 2.69 | 7.42 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.44 | 11.10 | 11.54 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 3.53 | 15.40 | 18.93 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 15.59 | 3.78 | 19.37 |
| Teyonah Parris as Monica Rambeau? | 8.56 | 20.16 | 28.73 |