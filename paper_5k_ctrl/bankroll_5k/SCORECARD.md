# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 89 (76.4 h of data).
- **Reward:** $1,168.43 (pessimistic $535.73, optimistic $1,547.23).
- **Fill PnL** (marked to mid): $-396.57 on 2,449 fills, $37,187 traded.
- **Net:** $771.86, pessimistic $139.16. That is about $243 per day (pessimistic $44).
- **Hours with a positive net:** 59 of 89.

- **Open inventory now:** $3,878.41 across 141 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $465.17, pessimistic $-167.53. Inventory at liquidation $3,571.72 against $3,878.41 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +15.44% (pessimistic +2.78%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 34 markets with about $3,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $252.36 (pessimistic $113.36, optimistic $349.25).
- **Fill PnL** (marked to mid): $-243.69 on 411 fills, $6,305 traded.
- **Net:** $8.67, pessimistic $-130.33. That is about $10 per day (pessimistic $-154).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/11 | 22 | 39 | 11.81 | -15.04 | -3.23 | -9.33 | -0.23 | 3,653 |
| 20261222/12 | 29 | 27 | 14.59 | -56.07 | -41.48 | -49.00 | -3.48 | 3,797 |
| 20261222/13 | 28 | 32 | 13.71 | -15.01 | -1.29 | -8.54 | -0.97 | 3,753 |
| 20261222/14 | 31 | 36 | 13.17 | 1.94 | 15.11 | 7.87 | -1.56 | 3,670 |
| 20261222/15 | 26 | 10 | 9.30 | 2.44 | 11.74 | 6.85 | +1.76 | 3,679 |
| 20261222/15 | 30 | 10 | 6.96 | 1.60 | 8.56 | 4.52 | -5.44 | 3,810 |
| 20261222/16 | 32 | 33 | 15.74 | 23.32 | 39.06 | 30.04 | -1.24 | 3,842 |
| 20261222/17 | 35 | 30 | 17.35 | 10.27 | 27.62 | 18.39 | -1.10 | 3,698 |
| 20261222/18 | 34 | 25 | 15.85 | -28.47 | -12.62 | -21.75 | -3.95 | 3,594 |
| 20261222/19 | 34 | 40 | 16.76 | -64.41 | -47.65 | -56.93 | -3.81 | 3,517 |
| 20261222/20 | 34 | 15 | 15.56 | 1.44 | 17.01 | 8.43 | +0.21 | 3,414 |
| 20261222/20 | 34 | 1 | 0.28 | -10.78 | -10.50 | -10.65 | +1.25 | 3,402 |
| 20261222/21 | 38 | 45 | 16.55 | -11.26 | 5.29 | -3.68 | -0.88 | 3,688 |
| 20261222/22 | 32 | 39 | 17.49 | -14.48 | 3.01 | -7.06 | -1.10 | 3,796 |
| 20261222/23 | 34 | 39 | 17.53 | -4.95 | 12.58 | 3.63 | -0.98 | 3,514 |
| 20261223/00 | 40 | 15 | 15.37 | -12.25 | 3.12 | -5.41 | -0.70 | 3,561 |
| 20261223/01 | 26 | 14 | 10.47 | -19.98 | -9.51 | -15.83 | -1.15 | 3,587 |
| 20261223/02 | 31 | 8 | 6.85 | -14.63 | -7.78 | -11.79 | -1.42 | 3,504 |
| 20261223/03 | 27 | 1 | 3.93 | -7.46 | -3.53 | -5.69 | -2.75 | 3,550 |
| 20261223/04 | 33 | 32 | 13.02 | 0.12 | 13.14 | 5.63 | -1.40 | 3,801 |
| 20261223/05 | 23 | 23 | 12.89 | -27.41 | -14.51 | -22.16 | -0.52 | 3,918 |
| 20261223/06 | 25 | 41 | 15.97 | -46.62 | -30.65 | -39.85 | -2.22 | 3,931 |
| 20261223/07 | 31 | 60 | 13.23 | 39.00 | 52.23 | 44.88 | -0.61 | 3,898 |
| 20261223/08 | 33 | 27 | 12.50 | 60.29 | 72.79 | 65.49 | -0.61 | 3,881 |
| 20261223/09 | 26 | 1 | 1.94 | -3.91 | -1.97 | -3.03 | -0.40 | 3,918 |
| 20261223/09 | 30 | 14 | 10.08 | 9.62 | 19.70 | 13.84 | -0.33 | 3,996 |
| 20261223/10 | 27 | 16 | 8.49 | -46.22 | -37.73 | -42.77 | -9.08 | 4,058 |
| 20261223/11 | 32 | 17 | 10.33 | -9.50 | 0.82 | -4.90 | -0.69 | 4,054 |
| 20261223/12 | 29 | 12 | 10.09 | 1.52 | 11.61 | 5.96 | -2.33 | 4,051 |
| 20261223/13 | 35 | 15 | 11.19 | -20.27 | -9.08 | -15.32 | -10.60 | 4,131 |
| 20261223/14 | 32 | 18 | 7.30 | -48.33 | -41.02 | -45.28 | +0.35 | 4,224 |
| 20261223/14 | 34 | 27 | 5.20 | 34.64 | 39.84 | 37.00 | +0.42 | 4,065 |
| 20261223/15 | 35 | 46 | 11.64 | -66.14 | -54.51 | -60.97 | -2.87 | 3,945 |
| 20261223/16 | 35 | 77 | 12.87 | -28.23 | -15.35 | -22.63 | -2.89 | 3,846 |
| 20261223/17 | 34 | 7 | 13.99 | 9.91 | 23.90 | 16.93 | -1.93 | 3,784 |
| 20261223/18 | 38 | 3 | 13.94 | -7.67 | 6.27 | -1.33 | +2.18 | 3,757 |
| 20261223/19 | 34 | 15 | 11.97 | -0.45 | 11.51 | 4.52 | -0.79 | 3,752 |
| 20261223/19 | 26 | 1 | 0.74 | 0.94 | 1.68 | 1.31 | +4.00 | 3,758 |
| 20261223/20 | 38 | 12 | 14.23 | -23.53 | -9.30 | -17.15 | +0.04 | 3,704 |
| 20261223/21 | 38 | 35 | 16.60 | 6.25 | 22.85 | 14.07 | -0.65 | 3,754 |
| 20261223/22 | 41 | 24 | 14.16 | -26.97 | -12.81 | -20.76 | +0.14 | 3,748 |
| 20261223/23 | 32 | 12 | 11.68 | 25.32 | 37.00 | 30.58 | -2.45 | 3,836 |
| 20261224/00 | 30 | 13 | 15.09 | -33.72 | -18.63 | -26.32 | +0.99 | 3,742 |
| 20261224/01 | 28 | 8 | 5.83 | 3.06 | 8.89 | 5.61 | -0.29 | 3,824 |
| 20261224/01 | 32 | 10 | 8.57 | 10.99 | 19.57 | 14.75 | -3.21 | 3,691 |
| 20261224/02 | 33 | 12 | 12.03 | -24.69 | -12.66 | -19.10 | -1.29 | 3,871 |
| 20261224/03 | 35 | 1 | 12.25 | -3.46 | 8.80 | 1.81 | +1.00 | 3,851 |
| 20261224/04 | 34 | 15 | 12.14 | -2.86 | 9.28 | 2.84 | -0.88 | 3,878 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 61.54 | -144.59 | -83.05 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.98 | -95.13 | -79.16 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.81 | -69.58 | -67.77 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.53 | -72.04 | -50.52 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will the highest temperature in Madrid be 12°C on December 22? | 0.74 | -37.98 | -37.24 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 18.43 | -50.72 | -32.28 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.96 | 20.12 | 51.08 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will "Ultimate Christmas - Bing Crosby" be the Billboard 200 #1 album for the we | 10.12 | 48.84 | 58.97 |
| Will Spider-Man die in Avengers: Doomsday? | 12.20 | 51.28 | 63.48 |
| Will the highest temperature in London be 9°C on December 21? | 7.90 | 59.35 | 67.26 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.15 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.43 | 107.39 | 111.82 |