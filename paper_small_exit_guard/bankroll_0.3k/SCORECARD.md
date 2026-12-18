# Paper trading: rewards bot, bankroll $300 (forward test)

Strategy: `paper_rw_1back_jump_small_exitguard`. Size 5 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $60, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 20 (18.1 h of data).
- **Reward:** $124.29 (pessimistic $60.57, optimistic $151.35).
- **Fill PnL** (marked to mid): $-85.05 on 645 fills, $7,702 traded.
- **Net:** $39.24, pessimistic $-24.48. That is about $52 per day (pessimistic $-32).
- **Hours with a positive net:** 12 of 20.

- **Open inventory now:** $202.62 across 15 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $300, fixed (profits not reinvested). Net since start = +13.08% (pessimistic -8.16%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $285 of bids.

## Last 24 hours replayed
- **Hours replayed:** 20 (18.1 h of data).
- **Reward:** $124.29 (pessimistic $60.57, optimistic $151.35).
- **Fill PnL** (marked to mid): $-85.05 on 645 fills, $7,702 traded.
- **Net:** $39.24, pessimistic $-24.48. That is about $52 per day (pessimistic $-32).
- **Hours with a positive net:** 12 of 20.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/00 | 12 | 27 | 2.54 | 7.19 | 9.73 | 8.18 | +1.38 | 92 |
| 20261218/01 | 6 | 7 | 2.38 | 1.15 | 3.54 | 2.17 | -0.33 | 111 |
| 20261218/02 | 9 | 13 | 1.67 | -6.13 | -4.46 | -5.38 | -1.14 | 162 |
| 20261218/02 | 8 | 55 | 5.01 | 7.14 | 12.15 | 9.71 | -0.48 | 32 |
| 20261218/03 | 14 | 72 | 8.37 | -15.23 | -6.87 | -11.39 | -0.47 | 101 |
| 20261218/04 | 11 | 70 | 7.67 | -15.89 | -8.22 | -12.39 | -2.20 | 132 |
| 20261218/05 | 8 | 18 | 9.05 | -2.27 | 6.78 | 0.96 | -1.08 | 122 |
| 20261218/06 | 8 | 17 | 5.89 | -3.99 | 1.90 | -1.67 | -2.48 | 188 |
| 20261218/07 | 6 | 13 | 2.80 | -22.32 | -19.52 | -21.07 | -4.25 | 195 |
| 20261218/07 | 6 | 18 | 1.61 | 8.26 | 9.87 | 9.09 | -1.14 | 242 |
| 20261218/08 | 3 | 23 | 8.39 | 25.66 | 34.05 | 29.51 | -3.34 | 193 |
| 20261218/09 | 6 | 28 | 9.19 | -20.56 | -11.36 | -16.35 | -2.36 | 243 |
| 20261218/10 | 8 | 45 | 8.99 | -5.88 | 3.11 | -1.68 | -0.74 | 275 |
| 20261218/11 | 7 | 29 | 10.27 | 5.04 | 15.30 | 11.26 | -0.00 | 252 |
| 20261218/12 | 8 | 34 | 7.10 | -14.67 | -7.57 | -11.54 | -0.34 | 273 |
| 20261218/13 | 7 | 35 | 7.50 | 6.65 | 14.15 | 10.00 | -0.03 | 178 |
| 20261218/14 | 7 | 49 | 7.54 | -14.06 | -6.53 | -10.54 | -1.38 | 157 |
| 20261218/15 | 8 | 52 | 8.74 | -17.38 | -8.64 | -11.74 | -0.20 | 245 |
| 20261218/16 | 4 | 21 | 2.06 | -0.31 | 1.75 | 0.71 | -1.25 | 179 |
| 20261218/17 | 7 | 19 | 7.52 | -7.46 | 0.07 | -2.35 | -3.25 | 203 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will "Avengers: Doomsday" Opening Weekend Box Office be less than 355m? | 13.62 | -22.07 | -8.46 |
| Will "Avengers: Doomsday" score at least 43 on the Rotten Tomatoes Tomatometer? | 4.20 | -11.98 | -7.77 |
| Will the highest temperature in Helsinki be 1°C on December 18? | 0.00 | -6.18 | -6.18 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 0.43 | -5.55 | -5.13 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 2.01 | -6.94 | -4.93 |
| Will the highest temperature in Hong Kong be 21°C on December 18? | 0.58 | -4.56 | -3.99 |
| Will the highest temperature in Singapore be 32°C on December 18? | 0.20 | -0.94 | -0.74 |
| Shipping targeted in Hormuz on December 18, 2026? | 1.44 | -2.00 | -0.56 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.06 | 0.00 | 1.06 |
| Will "Zero A.D." gross at least $3M on its 2nd weekend? | 1.82 | -0.40 | 1.42 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 4.68 | -1.85 | 2.82 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 1.86 | 2.59 | 4.45 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 6.05 | -0.86 | 5.19 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 7.68 | 1.84 | 9.52 |
| Will Spider-Man die in Avengers: Doomsday? | 30.48 | -17.85 | 12.63 |
| Will Loki die in Avengers: Doomsday? | 39.39 | -4.90 | 34.49 |