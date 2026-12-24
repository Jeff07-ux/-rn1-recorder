# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 86 (74.3 h of data).
- **Reward:** $1,128.31 (pessimistic $513.95, optimistic $1,501.18).
- **Fill PnL** (marked to mid): $-534.19 on 2,396 fills, $34,652 traded.
- **Net:** $594.12, pessimistic $-20.24. That is about $192 per day (pessimistic $-7).
- **Hours with a positive net:** 55 of 86.

- **Open inventory now:** $3,805.52 across 147 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $296.60, pessimistic $-317.76. Inventory at liquidation $3,508.00 against $3,805.52 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +11.88% (pessimistic -0.40%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $260.48 (pessimistic $115.52, optimistic $358.57).
- **Fill PnL** (marked to mid): $-218.43 on 411 fills, $6,324 traded.
- **Net:** $42.05, pessimistic $-102.92. That is about $50 per day (pessimistic $-122).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/11 | 23 | 34 | 11.22 | -5.10 | 6.12 | 0.29 | -0.94 | 3,514 |
| 20261222/12 | 30 | 27 | 15.23 | -64.06 | -48.83 | -56.64 | -4.16 | 3,728 |
| 20261222/13 | 28 | 43 | 15.73 | -10.16 | 5.57 | -2.77 | -1.23 | 3,721 |
| 20261222/14 | 32 | 33 | 13.44 | 33.92 | 47.36 | 40.08 | -0.55 | 3,520 |
| 20261222/15 | 26 | 11 | 9.08 | -11.42 | -2.35 | -7.07 | +1.73 | 3,517 |
| 20261222/15 | 31 | 9 | 6.31 | 3.73 | 10.04 | 6.38 | -3.96 | 3,580 |
| 20261222/16 | 35 | 36 | 17.68 | 17.66 | 35.34 | 25.24 | -1.35 | 3,547 |
| 20261222/17 | 36 | 27 | 19.69 | -27.63 | -7.94 | -18.01 | -1.12 | 3,464 |
| 20261222/18 | 37 | 29 | 17.11 | -38.53 | -21.43 | -31.30 | -4.13 | 3,519 |
| 20261222/19 | 35 | 46 | 16.83 | -62.70 | -45.87 | -55.15 | -3.68 | 3,486 |
| 20261222/20 | 34 | 14 | 15.85 | 1.82 | 17.68 | 8.60 | +0.21 | 3,404 |
| 20261222/20 | 34 | 1 | 0.33 | -11.13 | -10.80 | -10.97 | +1.25 | 3,391 |
| 20261222/21 | 38 | 47 | 17.95 | -41.34 | -23.39 | -33.07 | -1.79 | 3,690 |
| 20261222/22 | 33 | 37 | 16.99 | -19.25 | -2.26 | -11.59 | -1.26 | 3,815 |
| 20261222/23 | 35 | 35 | 17.45 | -19.00 | -1.55 | -10.81 | -1.17 | 3,736 |
| 20261223/00 | 42 | 17 | 15.57 | -7.85 | 7.72 | -0.96 | -0.89 | 3,653 |
| 20261223/01 | 27 | 14 | 9.37 | -21.11 | -11.74 | -17.43 | -1.16 | 3,636 |
| 20261223/02 | 32 | 8 | 5.57 | -3.69 | 1.88 | -1.36 | -1.53 | 3,694 |
| 20261223/03 | 28 | 0 | 3.63 | -23.36 | -19.73 | -21.79 | +nan | 3,671 |
| 20261223/04 | 32 | 16 | 11.55 | 30.57 | 42.13 | 35.27 | -0.30 | 3,789 |
| 20261223/05 | 23 | 24 | 13.86 | -39.27 | -25.41 | -33.59 | -0.52 | 3,887 |
| 20261223/06 | 25 | 37 | 17.91 | -60.58 | -42.67 | -51.78 | -2.25 | 3,921 |
| 20261223/07 | 30 | 36 | 11.35 | -4.61 | 6.75 | 0.15 | -0.23 | 3,798 |
| 20261223/08 | 33 | 19 | 11.90 | 58.63 | 70.54 | 63.73 | -1.27 | 3,870 |
| 20261223/09 | 27 | 1 | 1.65 | -3.40 | -1.75 | -2.69 | -0.40 | 3,907 |
| 20261223/09 | 30 | 9 | 8.97 | 15.22 | 24.19 | 18.98 | -0.18 | 3,883 |
| 20261223/10 | 30 | 14 | 10.33 | -29.98 | -19.65 | -25.56 | -16.60 | 3,837 |
| 20261223/11 | 35 | 29 | 12.36 | -26.53 | -14.17 | -21.14 | -1.34 | 3,907 |
| 20261223/12 | 29 | 22 | 12.34 | 3.20 | 15.53 | 8.47 | -1.97 | 3,890 |
| 20261223/13 | 37 | 21 | 11.57 | -15.03 | -3.46 | -9.79 | -12.29 | 3,963 |
| 20261223/14 | 33 | 19 | 7.40 | -43.33 | -35.94 | -40.28 | +0.45 | 4,051 |
| 20261223/14 | 36 | 20 | 6.04 | 18.47 | 24.51 | 21.16 | +0.34 | 3,831 |
| 20261223/15 | 37 | 34 | 11.47 | -48.63 | -37.17 | -43.45 | -3.86 | 3,780 |
| 20261223/16 | 37 | 52 | 12.58 | 33.25 | 45.83 | 38.90 | -3.34 | 3,849 |
| 20261223/17 | 37 | 9 | 12.37 | -3.96 | 8.41 | 1.91 | -2.64 | 3,822 |
| 20261223/18 | 40 | 6 | 12.72 | -4.10 | 8.63 | 1.78 | +1.75 | 3,793 |
| 20261223/19 | 37 | 21 | 13.03 | 12.59 | 25.61 | 18.13 | -0.18 | 3,677 |
| 20261223/19 | 28 | 1 | 0.74 | 0.67 | 1.41 | 1.03 | +4.00 | 3,682 |
| 20261223/20 | 40 | 16 | 14.37 | -45.11 | -30.74 | -38.75 | +0.08 | 3,709 |
| 20261223/21 | 41 | 43 | 22.56 | 9.77 | 32.34 | 19.65 | -0.80 | 3,676 |
| 20261223/22 | 44 | 24 | 11.29 | -38.52 | -27.23 | -33.75 | -1.50 | 3,630 |
| 20261223/23 | 35 | 10 | 14.75 | 30.09 | 44.84 | 36.82 | -3.08 | 3,722 |
| 20261224/00 | 32 | 15 | 13.75 | -43.76 | -30.02 | -37.35 | +0.85 | 3,690 |
| 20261224/01 | 29 | 3 | 5.62 | 0.95 | 6.56 | 3.48 | +0.39 | 3,699 |
| 20261224/01 | 34 | 13 | 8.62 | -4.29 | 4.33 | -0.48 | -2.28 | 3,647 |
| 20261224/02 | 33 | 11 | 12.40 | -24.61 | -12.21 | -18.96 | -1.34 | 3,817 |
| 20261224/03 | 37 | 1 | 12.40 | -1.36 | 11.04 | 3.91 | +1.00 | 3,799 |
| 20261224/04 | 37 | 17 | 11.15 | -10.00 | 1.15 | -4.95 | -0.76 | 3,806 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.47 | -100.23 | -84.76 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.77 | -69.58 | -67.81 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 62.93 | -129.49 | -66.56 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.26 | -78.28 | -56.02 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.16 | -72.04 | -55.88 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 12.48 | -50.52 | -38.04 |
| Will "Ultimate Christmas - Bing Crosby" be the Billboard 200 #1 album for the we | 9.27 | 38.61 | 47.88 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.71 | 20.12 | 50.83 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in London be 9°C on December 21? | 7.77 | 59.35 | 67.13 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.16 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.41 | 107.39 | 111.80 |