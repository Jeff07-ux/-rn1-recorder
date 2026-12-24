# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 94 (81.2 h of data).
- **Reward:** $1,184.46 (pessimistic $537.84, optimistic $1,580.82).
- **Fill PnL** (marked to mid): $-564.81 on 2,507 fills, $37,010 traded.
- **Net:** $619.64, pessimistic $-26.97. That is about $183 per day (pessimistic $-8).
- **Hours with a positive net:** 60 of 94.

- **Open inventory now:** $4,089.71 across 151 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $242.89, pessimistic $-403.72. Inventory at liquidation $3,712.96 against $4,089.71 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +12.39% (pessimistic -0.54%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 38 markets with about $4,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $245.97 (pessimistic $108.86, optimistic $339.05).
- **Fill PnL** (marked to mid): $-167.66 on 387 fills, $7,057 traded.
- **Net:** $78.31, pessimistic $-58.80. That is about $89 per day (pessimistic $-67).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261224/05 | 34 | 28 | 8.92 | 12.29 | 21.21 | 15.94 | -2.12 | 3,853 |
| 20261224/06 | 36 | 10 | 8.37 | 2.40 | 10.77 | 6.04 | +0.52 | 3,912 |
| 20261224/10 | 27 | 0 | 0.34 | 23.51 | 23.85 | 23.67 | +nan | 3,936 |
| 20261224/11 | 34 | 13 | 9.62 | -14.18 | -4.56 | -9.97 | -3.21 | 3,850 |
| 20261224/12 | 36 | 12 | 9.10 | -17.48 | -8.38 | -13.36 | +0.46 | 3,800 |
| 20261224/13 | 34 | 19 | 5.57 | -1.64 | 3.94 | 0.45 | -0.42 | 3,842 |
| 20261224/14 | 34 | 12 | 6.86 | 13.04 | 19.90 | 16.06 | -2.09 | 3,849 |
| 20261224/15 | 38 | 17 | 7.35 | -48.56 | -41.20 | -45.55 | -2.96 | 4,090 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.47 | -100.23 | -84.76 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 66.63 | -145.94 | -79.31 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.77 | -69.58 | -67.81 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.26 | -78.28 | -56.02 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.16 | -72.04 | -55.88 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 12.48 | -50.52 | -38.04 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.71 | 20.12 | 50.83 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in London be 9°C on December 21? | 7.77 | 59.35 | 67.13 |
| Will 4 Jensen Huang affairs be reported by December 31? | 14.69 | 53.88 | 68.58 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.16 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.41 | 107.39 | 111.80 |