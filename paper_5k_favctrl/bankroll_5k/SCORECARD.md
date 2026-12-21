# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $188.41 (pessimistic $87.48, optimistic $221.98).
- **Fill PnL** (marked to mid): $-25.86 on 483 fills, $6,021 traded.
- **Net:** $162.54, pessimistic $61.61. That is about $382 per day (pessimistic $145).
- **Hours with a positive net:** 9 of 12.

- **Open inventory now:** $2,228.67 across 47 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $50.55, pessimistic $-50.38. Inventory at liquidation $2,116.68 against $2,228.67 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.25% (pessimistic +1.23%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $188.41 (pessimistic $87.48, optimistic $221.98).
- **Fill PnL** (marked to mid): $-25.86 on 483 fills, $6,021 traded.
- **Net:** $162.54, pessimistic $61.61. That is about $382 per day (pessimistic $145).
- **Hours with a positive net:** 9 of 12.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.92 | -40.30 | -28.38 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.60 | -20.72 | -17.12 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 3.59 | -16.00 | -12.41 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.50 | -16.27 | -8.77 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the highest temperature in Seoul (Incheon) be 3°C on December 21? | 3.27 | 7.55 | 10.83 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 2.92 | 10.00 | 12.92 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 6.17 | 9.29 | 15.46 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 3.37 | 14.27 | 17.64 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 9.48 | 23.53 | 33.01 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 12.20 | 21.67 | 33.87 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |