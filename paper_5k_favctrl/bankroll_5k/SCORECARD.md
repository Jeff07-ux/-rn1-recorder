# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 22 (19.2 h of data).
- **Reward:** $348.64 (pessimistic $168.38, optimistic $430.81).
- **Fill PnL** (marked to mid): $-201.32 on 928 fills, $10,502 traded.
- **Net:** $147.32, pessimistic $-32.94. That is about $184 per day (pessimistic $-41).
- **Hours with a positive net:** 17 of 22.

- **Open inventory now:** $2,661.86 across 75 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-75.56, pessimistic $-255.82. Inventory at liquidation $2,438.98 against $2,661.86 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.95% (pessimistic -0.66%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 29 markets with about $3,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 22 (19.2 h of data).
- **Reward:** $348.64 (pessimistic $168.38, optimistic $430.81).
- **Fill PnL** (marked to mid): $-201.32 on 928 fills, $10,502 traded.
- **Net:** $147.32, pessimistic $-32.94. That is about $184 per day (pessimistic $-41).
- **Hours with a positive net:** 17 of 22.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 15 | 24 | 22.55 | 7.53 | 30.08 | 16.36 | -0.43 | 216 |
| 20261221/01 | 23 | 39 | 17.36 | -16.90 | 0.46 | -9.19 | +0.12 | 579 |
| 20261221/02 | 30 | 29 | 16.75 | -22.40 | -5.66 | -15.37 | -2.19 | 807 |
| 20261221/03 | 29 | 34 | 19.35 | 111.48 | 130.83 | 119.89 | -3.74 | 1,224 |
| 20261221/04 | 33 | 26 | 12.53 | 8.72 | 21.25 | 14.34 | -1.43 | 1,197 |
| 20261221/04 | 36 | 39 | 6.00 | 1.56 | 7.56 | 4.64 | -2.44 | 1,215 |
| 20261221/05 | 38 | 68 | 22.67 | -0.90 | 21.77 | 9.49 | -0.11 | 1,592 |
| 20261221/06 | 32 | 65 | 17.60 | -25.58 | -7.98 | -16.46 | -2.73 | 2,011 |
| 20261221/07 | 30 | 81 | 18.35 | -16.29 | 2.06 | -7.42 | -1.97 | 1,929 |
| 20261221/08 | 28 | 50 | 14.62 | -70.04 | -55.42 | -63.39 | -1.76 | 2,119 |
| 20261221/09 | 28 | 26 | 19.41 | -14.42 | 4.99 | -3.20 | +0.08 | 2,213 |
| 20261221/10 | 21 | 2 | 1.23 | 11.37 | 12.60 | 11.94 | -1.00 | 2,229 |
| 20261221/10 | 38 | 37 | 23.88 | -17.30 | 6.58 | -3.68 | -1.51 | 2,337 |
| 20261221/11 | 23 | 21 | 13.13 | 21.91 | 35.04 | 28.27 | -2.19 | 2,379 |
| 20261221/12 | 31 | 44 | 17.08 | -6.53 | 10.55 | 3.15 | +0.07 | 2,375 |
| 20261221/13 | 32 | 105 | 16.43 | -7.16 | 9.27 | 0.95 | -0.70 | 2,565 |
| 20261221/14 | 31 | 54 | 20.88 | -16.82 | 4.06 | -7.31 | -0.44 | 2,698 |
| 20261221/15 | 24 | 16 | 11.80 | 10.82 | 22.62 | 16.08 | -1.86 | 2,652 |
| 20261221/15 | 28 | 18 | 10.37 | -242.56 | -232.19 | -236.50 | +0.42 | 2,616 |
| 20261221/16 | 31 | 48 | 15.74 | 11.37 | 27.11 | 18.28 | -5.84 | 2,530 |
| 20261221/17 | 30 | 46 | 20.11 | -29.66 | -9.55 | -19.40 | -1.74 | 2,519 |
| 20261221/18 | 29 | 56 | 10.82 | 100.47 | 111.29 | 105.62 | -0.58 | 2,662 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 15.22 | -86.50 | -71.28 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.77 | -69.58 | -67.81 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 21.71 | -79.27 | -57.56 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 12.48 | -50.52 | -38.04 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.72 | -13.42 | -11.71 |
| Will the highest temperature in Helsinki be 5°C on December 21? | 6.31 | 19.80 | 26.11 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 14.68 | 13.47 | 28.15 |
| Will Donald Trump post 80-99 Truth Social posts from December 15 to December 22, | 7.71 | 21.02 | 28.73 |
| Will the highest temperature in Helsinki be 6°C on December 21? | 6.07 | 28.77 | 34.84 |
| Will the highest temperature in London be 9°C on December 21? | 6.41 | 45.57 | 51.98 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 3.60 | 61.72 | 65.32 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |