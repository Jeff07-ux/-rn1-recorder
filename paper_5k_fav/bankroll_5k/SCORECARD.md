# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 14 (12.2 h of data).
- **Reward:** $209.71 (pessimistic $98.49, optimistic $250.59).
- **Fill PnL** (marked to mid): $-13.22 on 519 fills, $6,568 traded.
- **Net:** $196.49, pessimistic $85.27. That is about $388 per day (pessimistic $168).
- **Hours with a positive net:** 11 of 14.

- **Open inventory now:** $2,442.91 across 54 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $74.10, pessimistic $-37.12. Inventory at liquidation $2,320.52 against $2,442.91 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.93% (pessimistic +1.71%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 14 (12.2 h of data).
- **Reward:** $209.71 (pessimistic $98.49, optimistic $250.59).
- **Fill PnL** (marked to mid): $-13.22 on 519 fills, $6,568 traded.
- **Net:** $196.49, pessimistic $85.27. That is about $388 per day (pessimistic $168).
- **Hours with a positive net:** 11 of 14.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.53 | -57.01 | -56.48 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 10.96 | -49.02 | -38.07 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.64 | -16.00 | -15.36 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 4.45 | -16.00 | -11.55 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.03 | -14.74 | -10.71 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.48 | -16.27 | -8.79 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the highest temperature in Seoul (Incheon) be 3°C on December 21? | 2.81 | 9.58 | 12.39 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 6.40 | 9.00 | 15.40 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 3.87 | 13.07 | 16.93 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 7.33 | 14.77 | 22.11 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 10.88 | 21.23 | 32.12 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 15.46 | 26.36 | 41.82 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |