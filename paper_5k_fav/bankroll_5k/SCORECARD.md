# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 54 (47.2 h of data).
- **Reward:** $700.77 (pessimistic $319.20, optimistic $919.39).
- **Fill PnL** (marked to mid): $-269.75 on 1,678 fills, $24,556 traded.
- **Net:** $431.03, pessimistic $49.45. That is about $219 per day (pessimistic $25).
- **Hours with a positive net:** 39 of 54.

- **Open inventory now:** $3,525.67 across 123 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $200.91, pessimistic $-180.67. Inventory at liquidation $3,295.55 against $3,525.67 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +8.62% (pessimistic +0.99%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 40 markets with about $4,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.5 h of data).
- **Reward:** $273.09 (pessimistic $118.87, optimistic $383.27).
- **Fill PnL** (marked to mid): $-56.17 on 593 fills, $11,190 traded.
- **Net:** $216.91, pessimistic $62.69. That is about $254 per day (pessimistic $73).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/05 | 38 | 65 | 21.39 | -0.08 | 21.31 | 9.51 | -0.03 | 1,562 |
| 20261221/06 | 32 | 64 | 16.82 | -28.19 | -11.37 | -19.64 | -2.63 | 2,036 |
| 20261221/07 | 30 | 77 | 17.53 | -11.73 | 5.80 | -3.34 | -1.97 | 1,953 |
| 20261221/08 | 28 | 43 | 13.41 | -68.79 | -55.38 | -62.76 | -1.94 | 2,135 |
| 20261221/09 | 28 | 25 | 18.12 | -13.30 | 4.82 | -2.75 | +0.09 | 2,283 |
| 20261221/10 | 21 | 2 | 1.09 | 11.68 | 12.77 | 12.20 | -1.00 | 2,300 |
| 20261221/10 | 38 | 35 | 21.97 | -15.30 | 6.66 | -2.84 | -1.51 | 2,401 |
| 20261221/11 | 23 | 21 | 12.54 | 21.91 | 34.45 | 27.91 | -2.19 | 2,443 |
| 20261221/12 | 30 | 39 | 15.70 | -4.25 | 11.45 | 4.82 | +0.17 | 2,326 |
| 20261221/13 | 31 | 80 | 14.66 | -8.44 | 6.22 | -1.37 | -0.68 | 2,578 |
| 20261221/14 | 31 | 43 | 20.39 | -9.37 | 11.02 | -0.15 | -0.25 | 2,705 |
| 20261221/15 | 24 | 15 | 11.71 | 9.00 | 20.72 | 14.20 | -1.79 | 2,653 |
| 20261221/15 | 28 | 18 | 10.34 | -250.01 | -239.67 | -243.97 | +0.42 | 2,631 |
| 20261221/16 | 31 | 48 | 14.99 | 16.08 | 31.07 | 22.59 | -5.84 | 2,547 |
| 20261221/17 | 30 | 40 | 18.85 | -30.53 | -11.68 | -20.55 | -1.67 | 2,523 |
| 20261221/18 | 29 | 55 | 10.28 | 84.25 | 94.53 | 89.40 | -0.65 | 2,665 |
| 20261221/19 | 29 | 110 | 13.80 | 66.81 | 80.61 | 73.86 | -1.31 | 2,876 |
| 20261221/20 | 28 | 39 | 17.45 | 1.17 | 18.62 | 10.02 | -1.22 | 2,808 |
| 20261221/23 | 19 | 6 | 6.63 | -25.40 | -18.77 | -22.90 | -1.62 | 2,751 |
| 20261222/00 | 27 | 26 | 14.15 | -32.05 | -17.89 | -26.28 | -2.53 | 2,882 |
| 20261222/01 | 26 | 14 | 13.78 | -13.62 | 0.16 | -7.68 | -1.47 | 2,957 |
| 20261222/02 | 22 | 14 | 12.17 | -7.48 | 4.69 | -2.00 | -0.49 | 3,012 |
| 20261222/03 | 25 | 12 | 16.64 | -15.95 | 0.68 | -10.34 | -1.04 | 2,968 |
| 20261222/04 | 23 | 7 | 6.45 | 19.43 | 25.88 | 21.83 | -2.29 | 3,223 |
| 20261222/04 | 26 | 9 | 3.76 | 32.11 | 35.87 | 33.73 | +0.19 | 3,228 |
| 20261222/05 | 28 | 69 | 13.15 | -60.80 | -47.65 | -54.92 | -4.21 | 3,384 |
| 20261222/06 | 28 | 33 | 20.83 | 4.62 | 25.45 | 13.14 | -0.42 | 3,330 |
| 20261222/07 | 22 | 8 | 10.69 | 27.66 | 38.35 | 32.03 | -2.16 | 3,365 |
| 20261222/08 | 23 | 19 | 12.01 | -13.36 | -1.35 | -9.27 | -1.22 | 3,332 |
| 20261222/09 | 23 | 18 | 8.06 | -4.23 | 3.83 | -1.22 | -1.12 | 3,457 |
| 20261222/10 | 19 | 4 | 2.45 | 2.23 | 4.68 | 3.27 | -0.06 | 3,474 |
| 20261222/10 | 25 | 39 | 11.48 | 15.52 | 27.00 | 20.39 | -1.35 | 3,634 |
| 20261222/11 | 23 | 34 | 10.61 | -7.14 | 3.46 | -2.14 | -0.57 | 3,621 |
| 20261222/12 | 30 | 18 | 14.11 | -27.09 | -12.98 | -20.54 | -0.54 | 3,736 |
| 20261222/13 | 28 | 51 | 13.85 | -2.10 | 11.75 | 4.53 | -1.02 | 3,767 |
| 20261222/14 | 32 | 32 | 13.39 | 7.21 | 20.60 | 13.42 | -1.58 | 3,659 |
| 20261222/15 | 27 | 11 | 9.02 | -5.47 | 3.55 | -1.26 | +1.83 | 3,649 |
| 20261222/15 | 32 | 13 | 5.76 | -2.90 | 2.86 | -0.45 | -5.03 | 3,786 |
| 20261222/16 | 35 | 28 | 12.64 | 50.79 | 63.43 | 56.08 | -2.00 | 3,750 |
| 20261222/17 | 36 | 20 | 17.21 | 25.67 | 42.87 | 33.93 | -1.03 | 3,610 |
| 20261222/18 | 34 | 17 | 13.40 | -16.63 | -3.23 | -11.14 | -2.62 | 3,432 |
| 20261222/19 | 35 | 40 | 14.20 | -35.75 | -21.54 | -29.46 | -4.13 | 3,303 |
| 20261222/20 | 34 | 10 | 13.88 | 5.91 | 19.79 | 11.80 | -0.07 | 3,406 |
| 20261222/20 | 32 | 0 | 0.28 | -7.91 | -7.63 | -7.78 | +nan | 3,398 |
| 20261222/21 | 37 | 39 | 12.76 | -23.45 | -10.69 | -17.62 | -1.08 | 3,659 |
| 20261222/22 | 31 | 32 | 12.12 | -10.42 | 1.70 | -5.39 | -0.69 | 3,693 |
| 20261222/23 | 34 | 32 | 13.35 | 5.79 | 19.14 | 11.78 | -0.89 | 3,586 |
| 20261223/00 | 40 | 17 | 14.10 | -16.44 | -2.34 | -10.20 | -0.57 | 3,526 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.70 | -68.87 | -67.17 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 33.23 | -91.75 | -58.52 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.53 | -57.01 | -56.48 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.15 | -78.28 | -56.13 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.10 | -72.04 | -55.94 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 11.73 | -56.49 | -44.76 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 10.96 | -49.02 | -38.07 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 5.45 | 32.46 | 37.91 |
| Will the highest temperature in London be 10°C on December 21? | 2.15 | 43.88 | 46.02 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.34 | 20.12 | 50.45 |
| Will the highest temperature in London be 9°C on December 21? | 7.06 | 46.83 | 53.89 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 3.96 | 71.33 | 75.29 |
| Will Variational launch a token by December 31, 2026? | 5.36 | 72.58 | 77.94 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |