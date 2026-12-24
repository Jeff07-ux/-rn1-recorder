# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 85 (73.3 h of data).
- **Reward:** $1,100.13 (pessimistic $500.33, optimistic $1,475.37).
- **Fill PnL** (marked to mid): $-518.26 on 2,387 fills, $34,870 traded.
- **Net:** $581.87, pessimistic $-17.93. That is about $191 per day (pessimistic $-6).
- **Hours with a positive net:** 52 of 85.

- **Open inventory now:** $4,005.81 across 142 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $258.86, pessimistic $-340.94. Inventory at liquidation $3,682.80 against $4,005.81 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +11.64% (pessimistic -0.36%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $252.48 (pessimistic $111.56, optimistic $344.70).
- **Fill PnL** (marked to mid): $-255.35 on 408 fills, $6,673 traded.
- **Net:** $-2.87, pessimistic $-143.79. That is about $-3 per day (pessimistic $-170).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/11 | 23 | 34 | 11.80 | -36.41 | -24.60 | -30.69 | -0.16 | 3,638 |
| 20261222/12 | 30 | 20 | 16.60 | -13.50 | 3.10 | -5.58 | -0.60 | 3,634 |
| 20261222/13 | 30 | 49 | 15.85 | -50.48 | -34.63 | -42.82 | -1.20 | 3,786 |
| 20261222/14 | 33 | 40 | 14.22 | 42.03 | 56.25 | 48.56 | -0.71 | 3,764 |
| 20261222/15 | 25 | 11 | 9.79 | -26.66 | -16.87 | -22.19 | +1.73 | 3,797 |
| 20261222/15 | 31 | 10 | 6.60 | 26.34 | 32.94 | 29.15 | -4.35 | 3,825 |
| 20261222/16 | 35 | 35 | 17.21 | -20.04 | -2.83 | -12.80 | -2.62 | 3,713 |
| 20261222/17 | 36 | 25 | 20.54 | -33.58 | -13.04 | -23.75 | -0.97 | 3,638 |
| 20261222/18 | 36 | 25 | 15.91 | -46.13 | -30.22 | -39.36 | -3.51 | 3,675 |
| 20261222/19 | 35 | 40 | 14.50 | -77.86 | -63.36 | -71.58 | -3.01 | 3,651 |
| 20261222/20 | 33 | 12 | 13.49 | -6.63 | 6.86 | -0.61 | +0.08 | 3,550 |
| 20261222/20 | 33 | 1 | 0.31 | -0.78 | -0.47 | -0.63 | +1.25 | 3,548 |
| 20261222/21 | 36 | 37 | 15.03 | -11.29 | 3.75 | -4.38 | -1.40 | 3,746 |
| 20261222/22 | 31 | 36 | 17.70 | -3.81 | 13.89 | 3.96 | -0.95 | 3,679 |
| 20261222/23 | 35 | 44 | 18.40 | -5.43 | 12.97 | 2.92 | -1.39 | 3,686 |
| 20261223/00 | 41 | 26 | 16.52 | -21.24 | -4.73 | -14.00 | -0.71 | 3,630 |
| 20261223/01 | 27 | 19 | 9.72 | -16.17 | -6.45 | -12.35 | -2.36 | 3,692 |
| 20261223/02 | 31 | 4 | 4.09 | -1.94 | 2.15 | -0.22 | -1.47 | 3,754 |
| 20261223/03 | 27 | 0 | 2.85 | 8.59 | 11.45 | 9.81 | +nan | 3,763 |
| 20261223/04 | 31 | 20 | 11.84 | 19.31 | 31.15 | 23.91 | -2.37 | 4,090 |
| 20261223/05 | 23 | 20 | 10.80 | -36.33 | -25.53 | -32.11 | -0.34 | 3,941 |
| 20261223/06 | 27 | 35 | 15.58 | -47.59 | -32.01 | -40.94 | -2.46 | 3,965 |
| 20261223/07 | 32 | 32 | 10.16 | -9.13 | 1.03 | -4.95 | -0.44 | 3,847 |
| 20261223/08 | 34 | 31 | 11.19 | 55.59 | 66.78 | 60.34 | -0.23 | 3,914 |
| 20261223/09 | 26 | 5 | 1.71 | 0.48 | 2.19 | 1.20 | -0.72 | 3,907 |
| 20261223/09 | 31 | 14 | 10.59 | 4.08 | 14.67 | 8.44 | -0.31 | 3,961 |
| 20261223/10 | 30 | 19 | 9.04 | -27.71 | -18.67 | -24.06 | -11.29 | 3,894 |
| 20261223/11 | 37 | 25 | 11.77 | -23.45 | -11.68 | -18.37 | -1.26 | 3,853 |
| 20261223/12 | 29 | 19 | 10.47 | -0.60 | 9.87 | 3.78 | -1.61 | 3,908 |
| 20261223/13 | 35 | 18 | 11.45 | -12.87 | -1.42 | -7.89 | -12.91 | 3,967 |
| 20261223/14 | 32 | 19 | 8.22 | -26.87 | -18.65 | -23.17 | +0.32 | 4,101 |
| 20261223/14 | 33 | 29 | 5.21 | 29.36 | 34.57 | 31.74 | -0.01 | 4,031 |
| 20261223/15 | 36 | 37 | 11.57 | -52.99 | -41.42 | -47.92 | -4.13 | 3,868 |
| 20261223/16 | 35 | 45 | 13.23 | -0.19 | 13.04 | 5.65 | -2.14 | 3,928 |
| 20261223/17 | 34 | 4 | 12.24 | 6.69 | 18.93 | 12.65 | -1.91 | 3,894 |
| 20261223/18 | 38 | 5 | 15.41 | -19.71 | -4.30 | -12.74 | +1.92 | 3,838 |
| 20261223/19 | 35 | 19 | 13.42 | 6.45 | 19.87 | 12.15 | -0.32 | 3,788 |
| 20261223/19 | 26 | 1 | 0.75 | 0.61 | 1.36 | 0.98 | +4.00 | 3,794 |
| 20261223/20 | 38 | 11 | 13.42 | -31.13 | -17.71 | -25.17 | +0.04 | 3,732 |
| 20261223/21 | 39 | 33 | 20.79 | 9.37 | 30.16 | 18.61 | -0.70 | 3,758 |
| 20261223/22 | 42 | 21 | 12.36 | -58.01 | -45.65 | -52.66 | -0.73 | 3,684 |
| 20261223/23 | 34 | 17 | 12.21 | 27.49 | 39.70 | 32.95 | -1.14 | 3,805 |
| 20261224/00 | 31 | 20 | 14.51 | -42.15 | -27.64 | -34.98 | +1.02 | 3,677 |
| 20261224/01 | 28 | 4 | 5.95 | 0.09 | 6.04 | 2.70 | +0.29 | 3,678 |
| 20261224/01 | 34 | 12 | 7.68 | -6.95 | 0.73 | -3.67 | -3.25 | 3,796 |
| 20261224/02 | 32 | 10 | 10.33 | -24.97 | -14.64 | -20.31 | -0.87 | 3,859 |
| 20261224/03 | 36 | 2 | 10.65 | -1.13 | 9.52 | 3.51 | +0.86 | 3,865 |
| 20261224/04 | 37 | 19 | 9.49 | -11.24 | -1.75 | -7.20 | -1.18 | 4,006 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.07 | -130.71 | -116.64 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 61.97 | -118.91 | -56.94 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.22 | -47.13 | -35.91 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 18.88 | -51.64 | -32.76 |
| Will "Ultimate Christmas - Bing Crosby" be the Billboard 200 #1 album for the we | 10.16 | 39.60 | 49.76 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 31.17 | 20.12 | 51.29 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |