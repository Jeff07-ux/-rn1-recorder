# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $142.58 (pessimistic $62.92, optimistic $165.24).
- **Fill PnL** (marked to mid): $50.58 on 393 fills, $5,161 traded.
- **Net:** $193.16, pessimistic $113.50. That is about $574 per day (pessimistic $338).
- **Hours with a positive net:** 7 of 9.

- **Open inventory now:** $1,953.39 across 38 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $32.00, pessimistic $-47.66. Inventory at liquidation $1,792.23 against $1,953.39 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.86% (pessimistic +2.27%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 30 markets with about $3,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $142.58 (pessimistic $62.92, optimistic $165.24).
- **Fill PnL** (marked to mid): $50.58 on 393 fills, $5,161 traded.
- **Net:** $193.16, pessimistic $113.50. That is about $574 per day (pessimistic $338).
- **Hours with a positive net:** 7 of 9.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.64 | -16.00 | -15.36 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 9.76 | -19.58 | -9.82 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.43 | -10.70 | -9.27 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 1.59 | -10.60 | -9.00 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.48 | -16.27 | -8.79 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 2.56 | -7.50 | -4.94 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 4.51 | 5.81 | 10.32 |
| Will the highest temperature in Beijing be 4°C on December 21? | 1.14 | 9.58 | 10.73 |
| Will the highest temperature in Seoul (Incheon) be 3°C on December 21? | 2.81 | 9.58 | 12.39 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 1.92 | 11.98 | 13.90 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 6.83 | 18.33 | 25.16 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 6.76 | 28.15 | 34.91 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.27 | 45.66 | 47.93 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |