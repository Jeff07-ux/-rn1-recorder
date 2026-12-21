# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 11 (9.2 h of data).
- **Reward:** $165.47 (pessimistic $78.41, optimistic $200.08).
- **Fill PnL** (marked to mid): $-60.15 on 441 fills, $5,239 traded.
- **Net:** $105.32, pessimistic $18.26. That is about $274 per day (pessimistic $48).
- **Hours with a positive net:** 8 of 11.

- **Open inventory now:** $1,951.53 across 46 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-6.40, pessimistic $-93.46. Inventory at liquidation $1,839.81 against $1,951.53 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.11% (pessimistic +0.37%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 11 (9.2 h of data).
- **Reward:** $165.47 (pessimistic $78.41, optimistic $200.08).
- **Fill PnL** (marked to mid): $-60.15 on 441 fills, $5,239 traded.
- **Net:** $105.32, pessimistic $18.26. That is about $274 per day (pessimistic $48).
- **Hours with a positive net:** 8 of 11.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 23 | 40 | 17.40 | 8.06 | 25.46 | 15.79 | +0.11 | 441 |
| 20261221/02 | 30 | 22 | 15.94 | -14.02 | 1.91 | -7.37 | -2.93 | 661 |
| 20261221/03 | 27 | 33 | 18.99 | 66.19 | 85.18 | 74.53 | -4.08 | 1,027 |
| 20261221/04 | 33 | 23 | 12.21 | -16.31 | -4.10 | -10.80 | -1.69 | 989 |
| 20261221/04 | 38 | 39 | 6.20 | -4.79 | 1.41 | -1.64 | -2.44 | 1,166 |
| 20261221/05 | 38 | 66 | 22.67 | -3.29 | 19.38 | 7.17 | -0.20 | 1,414 |
| 20261221/06 | 32 | 59 | 17.29 | -24.16 | -6.87 | -15.21 | -1.57 | 1,759 |
| 20261221/07 | 32 | 81 | 19.09 | -6.47 | 12.62 | 2.57 | -1.97 | 1,687 |
| 20261221/08 | 28 | 50 | 14.62 | -64.75 | -50.13 | -58.10 | -1.76 | 1,839 |
| 20261221/09 | 29 | 26 | 19.84 | -11.12 | 8.71 | 0.24 | +0.08 | 1,936 |
| 20261221/10 | 21 | 2 | 1.23 | 10.52 | 11.75 | 11.09 | -1.00 | 1,952 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 10.66 | -38.01 | -27.36 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.60 | -20.72 | -17.12 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 3.59 | -16.00 | -12.41 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.50 | -16.27 | -8.77 |
| Will the highest temperature in Hong Kong be 15°C on December 21? | 3.28 | -7.63 | -4.35 |
| Will the highest temperature in Seoul (Incheon) be 3°C on December 21? | 3.27 | 7.55 | 10.83 |
| Will Spider-Man die in Avengers: Doomsday? | 3.04 | 9.50 | 12.54 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 2.92 | 10.00 | 12.92 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 5.78 | 9.31 | 15.09 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 3.37 | 14.27 | 17.64 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 7.93 | 20.29 | 28.22 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |