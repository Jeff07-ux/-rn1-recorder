# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 14 (12.2 h of data).
- **Reward:** $225.41 (pessimistic $107.45, optimistic $269.80).
- **Fill PnL** (marked to mid): $-21.26 on 541 fills, $6,625 traded.
- **Net:** $204.15, pessimistic $86.20. That is about $403 per day (pessimistic $170).
- **Hours with a positive net:** 11 of 14.

- **Open inventory now:** $2,378.99 across 54 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $74.72, pessimistic $-43.23. Inventory at liquidation $2,249.56 against $2,378.99 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +4.08% (pessimistic +1.72%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 14 (12.2 h of data).
- **Reward:** $225.41 (pessimistic $107.45, optimistic $269.80).
- **Fill PnL** (marked to mid): $-21.26 on 541 fills, $6,625 traded.
- **Net:** $204.15, pessimistic $86.20. That is about $403 per day (pessimistic $170).
- **Hours with a positive net:** 11 of 14.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 12.48 | -50.52 | -38.04 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 4.45 | -16.00 | -11.55 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.06 | -14.74 | -10.68 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.50 | -16.27 | -8.77 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the highest temperature in Seoul (Incheon) be 3°C on December 21? | 3.27 | 7.55 | 10.83 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 7.54 | 9.00 | 16.54 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 3.94 | 14.29 | 18.23 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 7.33 | 14.77 | 22.11 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 10.94 | 21.23 | 32.17 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 15.57 | 26.36 | 41.93 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |