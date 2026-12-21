# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 22 (19.2 h of data).
- **Reward:** $326.63 (pessimistic $156.72, optimistic $403.59).
- **Fill PnL** (marked to mid): $-206.48 on 857 fills, $10,287 traded.
- **Net:** $120.15, pessimistic $-49.76. That is about $150 per day (pessimistic $-62).
- **Hours with a positive net:** 17 of 22.

- **Open inventory now:** $2,665.14 across 74 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-74.08, pessimistic $-243.99. Inventory at liquidation $2,470.91 against $2,665.14 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.40% (pessimistic -1.00%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 29 markets with about $3,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 22 (19.2 h of data).
- **Reward:** $326.63 (pessimistic $156.72, optimistic $403.59).
- **Fill PnL** (marked to mid): $-206.48 on 857 fills, $10,287 traded.
- **Net:** $120.15, pessimistic $-49.76. That is about $150 per day (pessimistic $-62).
- **Hours with a positive net:** 17 of 22.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 15 | 24 | 21.67 | 7.53 | 29.20 | 15.96 | -0.43 | 216 |
| 20261221/01 | 23 | 38 | 16.38 | -15.90 | 0.48 | -8.60 | +0.19 | 579 |
| 20261221/02 | 30 | 29 | 14.79 | -22.40 | -7.61 | -16.26 | -2.19 | 807 |
| 20261221/03 | 29 | 34 | 16.91 | 111.48 | 128.39 | 118.11 | -3.74 | 1,224 |
| 20261221/04 | 33 | 25 | 11.69 | 9.84 | 21.53 | 14.97 | -1.45 | 1,196 |
| 20261221/04 | 36 | 37 | 5.40 | 0.02 | 5.42 | 2.79 | -2.34 | 1,206 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 15.16 | -86.50 | -71.33 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.70 | -68.87 | -67.17 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 21.60 | -79.27 | -57.67 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.53 | -57.01 | -56.48 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 10.96 | -49.02 | -38.07 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.64 | -16.00 | -15.36 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.72 | -13.42 | -11.70 |
| Will the highest temperature in Helsinki be 5°C on December 21? | 6.23 | 19.80 | 26.03 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 14.31 | 13.47 | 27.78 |
| Will Donald Trump post 80-99 Truth Social posts from December 15 to December 22, | 7.69 | 21.02 | 28.71 |
| Will the highest temperature in Helsinki be 6°C on December 21? | 6.07 | 28.77 | 34.84 |
| Will the highest temperature in London be 9°C on December 21? | 5.73 | 35.32 | 41.05 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 3.20 | 44.49 | 47.70 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |