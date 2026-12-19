# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 18 (15.2 h of data).
- **Reward:** $306.91 (pessimistic $143.97, optimistic $442.27).
- **Fill PnL** (marked to mid): $-276.48 on 395 fills, $6,612 traded.
- **Net:** $30.43, pessimistic $-132.51. That is about $48 per day (pessimistic $-209).
- **Hours with a positive net:** 10 of 18.

- **Open inventory now:** $2,005.94 across 48 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.61% (pessimistic -2.65%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 40 markets with about $4,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 18 (15.2 h of data).
- **Reward:** $306.91 (pessimistic $143.97, optimistic $442.27).
- **Fill PnL** (marked to mid): $-276.48 on 395 fills, $6,612 traded.
- **Net:** $30.43, pessimistic $-132.51. That is about $48 per day (pessimistic $-209).
- **Hours with a positive net:** 10 of 18.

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
| 20261219/10 | 44 | 31 | 16.90 | -11.31 | 5.59 | -4.54 | -3.36 | 2,004 |
| 20261219/10 | 40 | 22 | 6.38 | 6.39 | 12.77 | 9.23 | -3.53 | 2,006 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Taylor Swift pregnant by June 30, 2027? | 5.71 | -32.73 | -27.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.72 | -22.50 | -21.78 |
| Will Spider-Man die in Avengers: Doomsday? | 25.69 | -41.38 | -15.69 |
| Will "Big Walk" win Sit Back and Relax at the 2026 Steam Awards? | 1.08 | -16.30 | -15.22 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.24 | -21.11 | -14.87 |
| Will PPI YoY be 5.2% or less in December? | 2.41 | -16.10 | -13.69 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.67 | -14.39 | -12.72 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.82 | -11.29 | -9.47 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 5.68 | 0.43 | 6.10 |
| Will the average Ornn H100 rental price in February 2027 be above $2.60? | 7.63 | -1.09 | 6.54 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 3.59 | 3.00 | 6.59 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.7%? | 5.04 | 2.69 | 7.72 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.44 | 11.10 | 11.54 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 3.97 | 15.30 | 19.27 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 17.23 | 2.64 | 19.87 |
| Teyonah Parris as Monica Rambeau? | 9.34 | 21.95 | 31.30 |