# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 25 (21.3 h of data).
- **Reward:** $410.10 (pessimistic $189.15, optimistic $588.12).
- **Fill PnL** (marked to mid): $-333.40 on 504 fills, $8,664 traded.
- **Net:** $76.70, pessimistic $-144.26. That is about $86 per day (pessimistic $-162).
- **Hours with a positive net:** 14 of 25.

- **Open inventory now:** $2,498.65 across 57 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.53% (pessimistic -2.89%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 41 markets with about $4,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $386.65 (pessimistic $177.42, optimistic $553.77).
- **Fill PnL** (marked to mid): $-342.21 on 476 fills, $8,181 traded.
- **Net:** $44.44, pessimistic $-164.79. That is about $53 per day (pessimistic $-195).
- **Hours with a positive net:** 13 of 24.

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
| 20261219/11 | 41 | 27 | 24.68 | -34.52 | -9.85 | -23.84 | -2.84 | 2,205 |
| 20261219/12 | 40 | 29 | 23.35 | 1.21 | 24.55 | 11.83 | -4.11 | 2,366 |
| 20261219/13 | 36 | 21 | 13.51 | -17.98 | -4.46 | -12.04 | -4.16 | 2,284 |
| 20261219/14 | 36 | 4 | 11.06 | -0.67 | 10.39 | 3.90 | -2.01 | 2,451 |
| 20261219/15 | 37 | 10 | 15.62 | 1.59 | 17.21 | 8.36 | -1.00 | 2,416 |
| 20261219/16 | 37 | 2 | 2.47 | -4.92 | -2.45 | -3.89 | -3.30 | 2,421 |
| 20261219/16 | 41 | 16 | 12.51 | -1.63 | 10.88 | 3.93 | -3.30 | 2,499 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 29.82 | -60.17 | -30.34 |
| Taylor Swift pregnant by June 30, 2027? | 6.17 | -35.09 | -28.93 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.72 | -22.50 | -21.78 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 7.41 | -24.24 | -16.83 |
| Will "Big Walk" win Sit Back and Relax at the 2026 Steam Awards? | 1.08 | -16.30 | -15.22 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 3.36 | -14.39 | -11.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.82 | -11.29 | -9.47 |
| Will India’s Unemployment Rate decrease in December? | 1.02 | -9.45 | -8.43 |
| Will annual inflation in Argentina increase by between 30% and 32.9% in December | 7.07 | 0.04 | 7.12 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.7%? | 7.19 | 1.85 | 9.04 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 10.53 | -0.43 | 10.10 |
| Will the average Ornn H100 rental price in February 2027 be above $2.60? | 8.51 | 1.71 | 10.22 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.44 | 11.10 | 11.54 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 17.23 | 2.64 | 19.87 |
| Teyonah Parris as Monica Rambeau? | 12.60 | 8.52 | 21.12 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 5.93 | 26.20 | 32.13 |