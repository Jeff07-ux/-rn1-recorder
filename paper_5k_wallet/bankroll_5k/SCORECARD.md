# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 64 (55.1 h of data).
- **Reward:** $891.78 (pessimistic $413.55, optimistic $1,170.33).
- **Fill PnL** (marked to mid): $-257.82 on 1,870 fills, $28,072 traded.
- **Net:** $633.96, pessimistic $155.73. That is about $276 per day (pessimistic $68).
- **Hours with a positive net:** 43 of 64.

- **Open inventory now:** $4,264.85 across 129 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $348.35, pessimistic $-129.88. Inventory at liquidation $3,979.24 against $4,264.85 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +12.68% (pessimistic +3.11%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 28 markets with about $3,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $293.28 (pessimistic $129.79, optimistic $420.85).
- **Fill PnL** (marked to mid): $-309.59 on 533 fills, $10,271 traded.
- **Net:** $-16.31, pessimistic $-179.80. That is about $-19 per day (pessimistic $-208).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/11 | 22 | 21 | 12.85 | 29.15 | 42.01 | 35.38 | -2.19 | 2,495 |
| 20261221/12 | 28 | 42 | 15.74 | -4.42 | 11.32 | 4.65 | +0.12 | 2,491 |
| 20261221/13 | 30 | 103 | 16.15 | -7.01 | 9.13 | 0.96 | -0.69 | 2,703 |
| 20261221/14 | 29 | 52 | 19.70 | -18.13 | 1.57 | -9.19 | -0.58 | 2,815 |
| 20261221/15 | 21 | 16 | 10.12 | 9.80 | 19.92 | 14.49 | -1.86 | 2,768 |
| 20261221/15 | 28 | 18 | 10.42 | -187.23 | -176.81 | -181.15 | +0.42 | 2,788 |
| 20261221/16 | 30 | 47 | 14.75 | 8.45 | 23.20 | 14.84 | -5.86 | 2,696 |
| 20261221/17 | 30 | 44 | 17.57 | -47.67 | -30.10 | -38.73 | -1.77 | 2,627 |
| 20261221/18 | 28 | 46 | 11.98 | 81.48 | 93.46 | 87.46 | -0.27 | 2,716 |
| 20261221/19 | 28 | 107 | 14.01 | 79.12 | 93.13 | 86.26 | -1.36 | 2,855 |
| 20261221/20 | 27 | 39 | 19.02 | -1.19 | 17.83 | 8.73 | -1.22 | 2,778 |
| 20261221/23 | 18 | 6 | 7.27 | -25.18 | -17.92 | -22.39 | -1.62 | 2,721 |
| 20261222/00 | 26 | 28 | 16.31 | -32.89 | -16.57 | -26.10 | -2.51 | 2,855 |
| 20261222/01 | 25 | 18 | 16.59 | -18.44 | -1.85 | -11.12 | -1.71 | 2,967 |
| 20261222/02 | 21 | 18 | 16.79 | -4.27 | 12.52 | 3.34 | -0.61 | 3,040 |
| 20261222/03 | 24 | 15 | 20.77 | -8.21 | 12.56 | 0.74 | -1.44 | 3,000 |
| 20261222/04 | 22 | 7 | 7.28 | 41.79 | 49.07 | 44.53 | -2.29 | 3,079 |
| 20261222/04 | 25 | 12 | 4.15 | 29.02 | 33.17 | 30.85 | -0.11 | 3,092 |
| 20261222/05 | 29 | 78 | 15.04 | -37.10 | -22.06 | -30.40 | -3.84 | 3,226 |
| 20261222/06 | 29 | 38 | 22.38 | 145.92 | 168.30 | 155.56 | +0.01 | 3,429 |
| 20261222/07 | 22 | 8 | 10.63 | 24.48 | 35.11 | 28.86 | -2.16 | 3,460 |
| 20261222/08 | 23 | 19 | 12.44 | -16.36 | -3.92 | -12.11 | -1.59 | 3,417 |
| 20261222/09 | 21 | 16 | 7.60 | -3.38 | 4.22 | -0.55 | -1.62 | 3,374 |
| 20261222/10 | 19 | 4 | 2.50 | -1.65 | 0.84 | -0.60 | -0.06 | 3,587 |
| 20261222/10 | 23 | 40 | 11.37 | 14.67 | 26.04 | 19.56 | -1.23 | 3,793 |
| 20261222/11 | 22 | 35 | 12.77 | -13.89 | -1.11 | -7.92 | -0.30 | 3,724 |
| 20261222/12 | 28 | 28 | 16.98 | -36.93 | -19.94 | -28.66 | -4.30 | 3,625 |
| 20261222/13 | 29 | 55 | 15.47 | -45.40 | -29.93 | -37.95 | -1.42 | 3,732 |
| 20261222/14 | 30 | 38 | 12.95 | 24.64 | 37.58 | 30.46 | -1.18 | 3,831 |
| 20261222/15 | 26 | 10 | 8.73 | -22.87 | -14.14 | -18.70 | +1.76 | 3,866 |
| 20261222/15 | 31 | 8 | 6.27 | 21.95 | 28.23 | 24.64 | -4.61 | 3,876 |
| 20261222/16 | 34 | 31 | 15.99 | -9.98 | 6.00 | -3.24 | -2.12 | 3,774 |
| 20261222/17 | 35 | 18 | 22.05 | -5.87 | 16.18 | 4.69 | -0.76 | 3,628 |
| 20261222/18 | 34 | 24 | 18.00 | -27.53 | -9.53 | -19.94 | -5.28 | 3,654 |
| 20261222/19 | 33 | 47 | 17.51 | -67.64 | -50.13 | -59.95 | -2.94 | 3,574 |
| 20261222/20 | 33 | 10 | 13.84 | 1.44 | 15.28 | 6.76 | +0.02 | 3,460 |
| 20261222/20 | 32 | 1 | 0.31 | -1.82 | -1.50 | -1.67 | +1.25 | 3,457 |
| 20261222/21 | 36 | 33 | 15.25 | -12.19 | 3.06 | -5.05 | -1.81 | 3,796 |
| 20261222/22 | 29 | 36 | 16.77 | -39.36 | -22.60 | -32.08 | -1.84 | 3,851 |
| 20261222/23 | 32 | 33 | 19.06 | 10.74 | 29.80 | 19.73 | -1.31 | 3,846 |
| 20261223/00 | 37 | 14 | 13.49 | -17.00 | -3.50 | -11.07 | -0.34 | 3,830 |
| 20261223/01 | 24 | 6 | 8.25 | -20.43 | -12.18 | -17.43 | -1.22 | 3,884 |
| 20261223/02 | 28 | 3 | 5.31 | 5.51 | 10.82 | 7.70 | -2.43 | 3,908 |
| 20261223/03 | 23 | 0 | 2.38 | -1.37 | 1.00 | -0.31 | +nan | 3,906 |
| 20261223/04 | 28 | 21 | 10.27 | 32.67 | 42.94 | 36.71 | -1.91 | 4,079 |
| 20261223/05 | 22 | 14 | 9.45 | -46.39 | -36.93 | -42.75 | -0.69 | 4,268 |
| 20261223/06 | 23 | 20 | 12.26 | -37.61 | -25.35 | -31.76 | -1.27 | 4,166 |
| 20261223/07 | 28 | 8 | 8.56 | -14.94 | -6.38 | -11.56 | -2.13 | 4,265 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.07 | -115.78 | -100.71 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.74 | -69.58 | -67.84 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.29 | -74.98 | -53.69 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.38 | -49.54 | -46.16 |
| Will the highest temperature in Madrid be 12°C on December 22? | 1.03 | -37.98 | -36.95 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 24.40 | -53.03 | -28.63 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 4.58 | -28.31 | -23.74 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.99 | 20.12 | 51.10 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.65 | 54.71 | 57.36 |
| Will the highest temperature in London be 9°C on December 21? | 7.41 | 56.17 | 63.59 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.95 | 68.16 | 70.12 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will Spider-Man die in Avengers: Doomsday? | 11.80 | 74.07 | 85.87 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.32 | 104.65 | 108.97 |