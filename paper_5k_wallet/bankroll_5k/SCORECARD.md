# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 25 (21.3 h of data).
- **Reward:** $405.71 (pessimistic $199.84, optimistic $498.57).
- **Fill PnL** (marked to mid): $-119.89 on 924 fills, $11,791 traded.
- **Net:** $285.82, pessimistic $79.95. That is about $322 per day (pessimistic $90).
- **Hours with a positive net:** 22 of 25.

- **Open inventory now:** $2,715.86 across 74 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $95.70, pessimistic $-110.17. Inventory at liquidation $2,525.74 against $2,715.86 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +5.72% (pessimistic +1.60%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 28 markets with about $3,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $381.86 (pessimistic $191.36, optimistic $473.56).
- **Fill PnL** (marked to mid): $-122.16 on 895 fills, $10,310 traded.
- **Net:** $259.69, pessimistic $69.20. That is about $307 per day (pessimistic $82).
- **Hours with a positive net:** 21 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 29 | 23.86 | 2.27 | 26.13 | 10.75 | -1.07 | 383 |
| 20261220/23 | 12 | 8 | 15.36 | -1.60 | 13.76 | 8.52 | -3.81 | 417 |
| 20261220/23 | 18 | 12 | 34.02 | -5.02 | 29.00 | 15.42 | -4.76 | 565 |
| 20261221/00 | 14 | 23 | 21.47 | 52.08 | 73.56 | 60.41 | -0.47 | 593 |
| 20261221/01 | 21 | 29 | 15.20 | -1.60 | 13.60 | 4.98 | -0.12 | 1,001 |
| 20261221/02 | 26 | 22 | 14.95 | -8.98 | 5.97 | -2.75 | -2.47 | 1,128 |
| 20261221/03 | 28 | 26 | 18.90 | 41.53 | 60.43 | 49.81 | -2.74 | 1,496 |
| 20261221/04 | 32 | 26 | 11.91 | 0.08 | 11.99 | 5.39 | -1.43 | 1,342 |
| 20261221/04 | 35 | 39 | 5.65 | -3.45 | 2.20 | -0.55 | -2.44 | 1,424 |
| 20261221/05 | 36 | 68 | 21.44 | -9.40 | 12.04 | 0.43 | -0.11 | 1,719 |
| 20261221/06 | 31 | 65 | 17.00 | -14.54 | 2.46 | -5.58 | -2.73 | 2,078 |
| 20261221/07 | 29 | 78 | 17.36 | 31.33 | 48.69 | 39.73 | -2.00 | 2,020 |
| 20261221/08 | 27 | 43 | 13.72 | -61.05 | -47.33 | -54.88 | -1.85 | 2,247 |
| 20261221/09 | 28 | 25 | 19.01 | -3.26 | 15.75 | 7.69 | +0.06 | 2,331 |
| 20261221/10 | 20 | 2 | 1.16 | 12.55 | 13.71 | 13.10 | -1.00 | 2,348 |
| 20261221/10 | 37 | 40 | 25.43 | -15.25 | 10.18 | -1.25 | -0.96 | 2,445 |
| 20261221/11 | 22 | 21 | 12.85 | 29.15 | 42.01 | 35.38 | -2.19 | 2,495 |
| 20261221/12 | 28 | 42 | 15.74 | -4.42 | 11.32 | 4.65 | +0.12 | 2,491 |
| 20261221/13 | 30 | 103 | 16.15 | -7.01 | 9.13 | 0.96 | -0.69 | 2,703 |
| 20261221/14 | 29 | 52 | 19.70 | -18.13 | 1.57 | -9.19 | -0.58 | 2,815 |
| 20261221/15 | 21 | 16 | 10.12 | 9.80 | 19.92 | 14.49 | -1.86 | 2,768 |
| 20261221/15 | 28 | 18 | 10.42 | -187.23 | -176.81 | -181.15 | +0.42 | 2,788 |
| 20261221/16 | 30 | 47 | 14.75 | 8.45 | 23.20 | 14.84 | -5.86 | 2,696 |
| 20261221/17 | 30 | 44 | 17.57 | -47.67 | -30.10 | -38.73 | -1.77 | 2,627 |
| 20261221/18 | 28 | 46 | 11.98 | 81.48 | 93.46 | 87.46 | -0.27 | 2,716 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 20.35 | -91.47 | -71.12 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.74 | -69.58 | -67.84 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.38 | -49.54 | -46.16 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 23.80 | -52.22 | -28.42 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Jets vs. Cardinals | 0.00 | -11.87 | -11.87 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.71 | -13.42 | -11.71 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 16.65 | 9.84 | 26.49 |
| Will Donald Trump post 80-99 Truth Social posts from December 15 to December 22, | 7.71 | 21.02 | 28.73 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 15.76 | 13.47 | 29.23 |
| Will Spider-Man die in Avengers: Doomsday? | 11.70 | 39.11 | 50.81 |
| Will the highest temperature in London be 9°C on December 21? | 6.16 | 45.57 | 51.72 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.65 | 54.71 | 57.36 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 3.54 | 61.11 | 64.65 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |