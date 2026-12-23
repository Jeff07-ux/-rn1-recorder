# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 80 (68.3 h of data).
- **Reward:** $1,060.07 (pessimistic $486.18, optimistic $1,402.15).
- **Fill PnL** (marked to mid): $-350.50 on 2,319 fills, $34,804 traded.
- **Net:** $709.57, pessimistic $135.68. That is about $249 per day (pessimistic $48).
- **Hours with a positive net:** 53 of 80.

- **Open inventory now:** $3,703.61 across 138 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $449.23, pessimistic $-124.66. Inventory at liquidation $3,443.27 against $3,703.61 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +14.19% (pessimistic +2.71%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 38 markets with about $4,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $248.24 (pessimistic $108.02, optimistic $350.16).
- **Fill PnL** (marked to mid): $-226.55 on 502 fills, $7,846 traded.
- **Net:** $21.68, pessimistic $-118.54. That is about $26 per day (pessimistic $-142).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/04 | 20 | 6 | 6.21 | 33.90 | 40.10 | 36.04 | -2.32 | 3,192 |
| 20261222/04 | 24 | 11 | 4.04 | 29.73 | 33.76 | 31.48 | -0.14 | 3,202 |
| 20261222/05 | 28 | 75 | 15.44 | -42.48 | -27.03 | -35.60 | -3.82 | 3,350 |
| 20261222/06 | 28 | 38 | 22.35 | 49.74 | 72.09 | 59.02 | -0.82 | 3,491 |
| 20261222/07 | 22 | 8 | 11.07 | 41.64 | 52.71 | 46.17 | -2.16 | 3,525 |
| 20261222/08 | 22 | 17 | 12.72 | 10.20 | 22.92 | 14.62 | -1.66 | 3,484 |
| 20261222/09 | 20 | 18 | 7.68 | 1.03 | 8.70 | 3.90 | -1.12 | 3,554 |
| 20261222/10 | 19 | 4 | 2.34 | 0.72 | 3.06 | 1.70 | -0.06 | 3,569 |
| 20261222/10 | 23 | 44 | 11.19 | -4.24 | 6.95 | 0.53 | -1.32 | 3,732 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 54.81 | -143.91 | -89.10 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.98 | -95.13 | -79.16 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.81 | -69.58 | -67.77 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.53 | -72.04 | -50.52 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 31.02 | -70.88 | -39.86 |
| Will the highest temperature in Madrid be 12°C on December 22? | 0.74 | -37.98 | -37.24 |
| Will Variational launch a token by December 31, 2026? | 8.36 | 39.29 | 47.65 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.96 | 20.12 | 51.08 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will Spider-Man die in Avengers: Doomsday? | 12.20 | 51.28 | 63.48 |
| Will the highest temperature in London be 9°C on December 21? | 7.90 | 59.35 | 67.26 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.15 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.43 | 107.39 | 111.82 |