# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $129.78 (pessimistic $59.82, optimistic $155.79).
- **Fill PnL** (marked to mid): $5.20 on 363 fills, $4,417 traded.
- **Net:** $134.99, pessimistic $65.03. That is about $458 per day (pessimistic $221).
- **Hours with a positive net:** 6 of 8.

- **Open inventory now:** $1,686.64 across 37 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-30.42, pessimistic $-100.38. Inventory at liquidation $1,521.23 against $1,686.64 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.70% (pessimistic +1.30%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 32 markets with about $3,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $129.78 (pessimistic $59.82, optimistic $155.79).
- **Fill PnL** (marked to mid): $5.20 on 363 fills, $4,417 traded.
- **Net:** $134.99, pessimistic $65.03. That is about $458 per day (pessimistic $221).
- **Hours with a positive net:** 6 of 8.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 9.42 | -19.77 | -10.36 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.45 | -10.70 | -9.24 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.50 | -16.27 | -8.77 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 2.31 | -7.97 | -5.66 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 2.56 | -7.50 | -4.94 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 2.65 | -6.09 | -3.44 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 4.12 | 5.84 | 9.96 |
| Will the highest temperature in Beijing be 4°C on December 21? | 1.14 | 9.58 | 10.73 |
| Will the highest temperature in Seoul (Incheon) be 3°C on December 21? | 3.27 | 7.55 | 10.83 |
| Will Spider-Man die in Avengers: Doomsday? | 2.57 | 8.34 | 10.90 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 1.93 | 11.98 | 13.91 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 5.35 | 15.45 | 20.80 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.27 | 45.66 | 47.93 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |