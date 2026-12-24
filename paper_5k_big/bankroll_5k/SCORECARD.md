# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 85 (73.3 h of data).
- **Reward:** $1,131.27 (pessimistic $514.86, optimistic $1,508.95).
- **Fill PnL** (marked to mid): $-473.26 on 2,462 fills, $34,824 traded.
- **Net:** $658.01, pessimistic $41.59. That is about $216 per day (pessimistic $14).
- **Hours with a positive net:** 54 of 85.

- **Open inventory now:** $3,754.00 across 148 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $347.52, pessimistic $-268.89. Inventory at liquidation $3,443.51 against $3,754.00 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +13.16% (pessimistic +0.83%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 38 markets with about $4,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $261.23 (pessimistic $116.52, optimistic $355.61).
- **Fill PnL** (marked to mid): $-231.70 on 467 fills, $6,215 traded.
- **Net:** $29.54, pessimistic $-115.18. That is about $35 per day (pessimistic $-136).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/11 | 23 | 38 | 12.29 | -29.12 | -16.83 | -23.08 | -0.21 | 3,620 |
| 20261222/12 | 30 | 20 | 16.35 | -14.42 | 1.93 | -6.55 | -0.60 | 3,646 |
| 20261222/13 | 30 | 50 | 15.25 | -44.94 | -29.69 | -37.68 | -1.38 | 3,710 |
| 20261222/14 | 33 | 38 | 14.76 | 47.72 | 62.48 | 54.61 | -0.68 | 3,592 |
| 20261222/15 | 26 | 11 | 10.63 | -29.03 | -18.40 | -23.93 | +1.73 | 3,623 |
| 20261222/15 | 32 | 12 | 7.26 | 21.02 | 28.28 | 24.09 | -3.42 | 3,720 |
| 20261222/16 | 35 | 44 | 17.59 | -13.34 | 4.25 | -6.07 | -1.45 | 3,693 |
| 20261222/17 | 36 | 22 | 19.75 | -32.97 | -13.21 | -23.51 | -0.96 | 3,589 |
| 20261222/18 | 37 | 30 | 16.23 | -54.01 | -37.78 | -47.24 | -3.68 | 3,615 |
| 20261222/19 | 35 | 37 | 15.20 | -62.19 | -46.99 | -55.45 | -3.11 | 3,578 |
| 20261222/20 | 34 | 13 | 14.99 | -5.17 | 9.82 | 1.34 | +0.08 | 3,536 |
| 20261222/20 | 35 | 1 | 0.35 | -0.89 | -0.54 | -0.73 | +1.25 | 3,533 |
| 20261222/21 | 37 | 36 | 15.47 | -10.43 | 5.03 | -3.21 | -1.43 | 3,622 |
| 20261222/22 | 33 | 40 | 20.29 | -10.50 | 9.79 | -2.81 | -1.18 | 3,651 |
| 20261222/23 | 36 | 39 | 18.33 | -4.36 | 13.97 | 3.92 | -0.80 | 3,563 |
| 20261223/00 | 42 | 23 | 18.37 | -14.72 | 3.66 | -6.35 | -0.40 | 3,434 |
| 20261223/01 | 27 | 14 | 11.49 | -26.27 | -14.78 | -21.73 | -1.52 | 3,630 |
| 20261223/02 | 31 | 9 | 7.38 | -9.28 | -1.90 | -6.01 | -1.47 | 3,684 |
| 20261223/03 | 27 | 0 | 4.26 | 16.56 | 20.82 | 18.43 | +nan | 3,700 |
| 20261223/04 | 31 | 26 | 13.13 | 44.31 | 57.44 | 49.49 | -1.83 | 3,786 |
| 20261223/05 | 24 | 18 | 12.22 | -44.23 | -32.01 | -39.28 | -0.26 | 3,897 |
| 20261223/06 | 27 | 35 | 16.01 | -22.97 | -6.96 | -16.03 | -1.63 | 3,720 |
| 20261223/07 | 34 | 42 | 11.65 | -11.27 | 0.38 | -6.35 | -0.58 | 3,854 |
| 20261223/08 | 34 | 31 | 13.62 | 20.41 | 34.03 | 26.30 | -0.31 | 3,734 |
| 20261223/09 | 27 | 4 | 1.83 | 0.16 | 1.98 | 0.95 | -1.05 | 3,685 |
| 20261223/09 | 32 | 14 | 11.46 | 3.62 | 15.07 | 8.46 | -0.07 | 3,718 |
| 20261223/10 | 32 | 21 | 10.53 | -38.38 | -27.85 | -33.96 | -9.22 | 3,557 |
| 20261223/11 | 38 | 40 | 12.09 | -11.76 | 0.33 | -6.55 | -0.42 | 3,726 |
| 20261223/12 | 31 | 19 | 11.86 | -3.14 | 8.72 | 2.01 | -2.26 | 3,762 |
| 20261223/13 | 37 | 29 | 12.40 | -19.95 | -7.55 | -14.40 | -7.41 | 3,936 |
| 20261223/14 | 34 | 28 | 6.98 | -48.35 | -41.37 | -45.29 | -1.69 | 4,089 |
| 20261223/14 | 36 | 26 | 4.63 | 7.29 | 11.92 | 9.48 | +0.42 | 3,904 |
| 20261223/15 | 38 | 40 | 12.40 | -51.42 | -39.01 | -45.72 | -2.12 | 3,904 |
| 20261223/16 | 37 | 45 | 13.29 | -1.54 | 11.75 | 4.63 | -3.53 | 3,772 |
| 20261223/17 | 39 | 13 | 13.01 | 31.71 | 44.72 | 38.25 | -1.52 | 3,748 |
| 20261223/18 | 43 | 4 | 12.34 | 15.45 | 27.80 | 21.32 | +1.73 | 3,742 |
| 20261223/19 | 39 | 22 | 14.33 | -1.71 | 12.62 | 4.55 | -0.51 | 3,779 |
| 20261223/19 | 28 | 1 | 0.57 | 0.67 | 1.24 | 0.93 | +4.00 | 3,785 |
| 20261223/20 | 40 | 17 | 13.59 | -35.43 | -21.84 | -29.37 | +0.06 | 3,730 |
| 20261223/21 | 42 | 53 | 20.72 | -23.88 | -3.16 | -14.75 | -1.91 | 3,654 |
| 20261223/22 | 45 | 22 | 14.17 | -29.86 | -15.69 | -23.53 | -2.08 | 3,614 |
| 20261223/23 | 35 | 4 | 14.46 | 25.04 | 39.50 | 31.63 | -6.11 | 3,572 |
| 20261224/00 | 33 | 15 | 15.38 | -30.04 | -14.66 | -22.65 | -1.01 | 3,580 |
| 20261224/01 | 30 | 12 | 5.96 | 3.57 | 9.53 | 6.11 | +0.88 | 3,760 |
| 20261224/01 | 34 | 8 | 8.37 | 21.82 | 30.19 | 25.47 | -3.24 | 3,603 |
| 20261224/02 | 34 | 10 | 10.43 | -39.40 | -28.97 | -34.97 | -2.35 | 3,692 |
| 20261224/03 | 37 | 2 | 11.11 | 6.29 | 17.40 | 10.98 | +0.86 | 3,706 |
| 20261224/04 | 38 | 18 | 9.31 | -12.45 | -3.14 | -8.77 | -0.83 | 3,754 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.16 | -130.71 | -116.55 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 56.84 | -113.79 | -56.95 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.22 | -47.13 | -35.91 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 18.88 | -51.64 | -32.76 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 31.17 | 20.12 | 51.29 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will Variational launch a token by December 31, 2026? | 10.36 | 56.52 | 66.88 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |