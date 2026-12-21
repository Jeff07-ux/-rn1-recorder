# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $117.20 (pessimistic $51.05, optimistic $133.91).
- **Fill PnL** (marked to mid): $89.10 on 259 fills, $3,628 traded.
- **Net:** $206.29, pessimistic $140.15. That is about $816 per day (pessimistic $554).
- **Hours with a positive net:** 6 of 7.

- **Open inventory now:** $1,592.19 across 33 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-3.10, pessimistic $-69.24. Inventory at liquidation $1,382.80 against $1,592.19 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +4.13% (pessimistic +2.80%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 38 markets with about $3,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $117.20 (pessimistic $51.05, optimistic $133.91).
- **Fill PnL** (marked to mid): $89.10 on 259 fills, $3,628 traded.
- **Net:** $206.29, pessimistic $140.15. That is about $816 per day (pessimistic $554).
- **Hours with a positive net:** 6 of 7.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.20 | -10.00 | -8.80 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 1.84 | -7.50 | -5.66 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 1.44 | -5.46 | -4.02 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 4.60 | -6.81 | -2.21 |
| Will the highest temperature in Busan be 8°C on December 21? | 3.97 | -6.13 | -2.16 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.19 | -1.89 | -1.69 |
| Spread: Rams (-4.5) | 7.09 | 0.00 | 7.09 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 7.63 | 0.00 | 7.63 |
| Will the highest temperature in Seoul (Incheon) be 3°C on December 21? | 1.41 | 7.34 | 8.75 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 3.29 | 5.79 | 9.08 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 4.23 | 17.48 | 21.72 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 4.79 | 33.53 | 38.32 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 8.55 | 33.83 | 42.38 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |