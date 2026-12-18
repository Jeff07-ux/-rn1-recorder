# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_exitguard`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $199.84 (pessimistic $103.53, optimistic $253.85).
- **Fill PnL** (marked to mid): $-215.56 on 367 fills, $5,292 traded.
- **Net:** $-15.72, pessimistic $-112.04. That is about $-74 per day (pessimistic $-529).
- **Hours with a positive net:** 3 of 6.

- **Open inventory now:** $965.54 across 29 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = -0.31% (pessimistic -2.24%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 30 markets with about $4,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $199.84 (pessimistic $103.53, optimistic $253.85).
- **Fill PnL** (marked to mid): $-215.56 on 367 fills, $5,292 traded.
- **Net:** $-15.72, pessimistic $-112.04. That is about $-74 per day (pessimistic $-529).
- **Hours with a positive net:** 3 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/00 | 30 | 33 | 25.19 | -8.38 | 16.81 | 2.11 | -0.50 | 631 |
| 20261218/01 | 36 | 28 | 23.40 | -11.09 | 12.31 | -0.48 | -1.71 | 778 |
| 20261218/02 | 33 | 6 | 8.34 | -18.55 | -10.22 | -14.66 | -2.55 | 880 |
| 20261218/02 | 38 | 82 | 38.21 | -9.63 | 28.58 | 8.22 | -0.95 | 764 |
| 20261218/03 | 34 | 63 | 61.97 | -71.78 | -9.82 | -33.67 | -0.66 | 1,171 |
| 20261218/04 | 30 | 155 | 42.74 | -96.13 | -53.39 | -73.55 | -2.15 | 966 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 7.16 | -64.83 | -57.67 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 1.10 | -24.88 | -23.78 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 1.38 | -18.53 | -17.15 |
| Will the highest temperature in Hong Kong be 21°C on December 18? | 1.10 | -14.04 | -12.94 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 3.34 | -13.09 | -9.75 |
| Will "Avengers: Doomsday" score at least 42 on the Rotten Tomatoes Tomatometer? | 3.50 | -11.06 | -7.56 |
| Shipping targeted in Hormuz on December 18, 2026? | 5.37 | -11.95 | -6.58 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 9.32 | -13.44 | -4.11 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 2.09 | 4.14 | 6.23 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.68 | -1.39 | 6.28 |
| Will Spider-Man die in Avengers: Doomsday? | 11.14 | -4.09 | 7.06 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 8.30 | -1.18 | 7.11 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 20.91 | -13.56 | 7.35 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 14.64 | -5.77 | 8.87 |
| Will Loki die in Avengers: Doomsday? | 8.81 | 5.91 | 14.72 |
| Spread: 49ers (-9.5) | 20.05 | 0.00 | 20.05 |