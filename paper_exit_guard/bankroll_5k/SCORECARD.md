# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_exitguard`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $241.55 (pessimistic $123.78, optimistic $304.63).
- **Fill PnL** (marked to mid): $-192.31 on 411 fills, $5,813 traded.
- **Net:** $49.24, pessimistic $-68.53. That is about $194 per day (pessimistic $-270).
- **Hours with a positive net:** 4 of 7.

- **Open inventory now:** $1,155.20 across 33 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.98% (pessimistic -1.37%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 39 markets with about $4,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $241.55 (pessimistic $123.78, optimistic $304.63).
- **Fill PnL** (marked to mid): $-192.31 on 411 fills, $5,813 traded.
- **Net:** $49.24, pessimistic $-68.53. That is about $194 per day (pessimistic $-270).
- **Hours with a positive net:** 4 of 7.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/00 | 30 | 33 | 25.19 | -8.38 | 16.81 | 2.11 | -0.50 | 631 |
| 20261218/01 | 36 | 28 | 23.40 | -11.09 | 12.31 | -0.48 | -1.71 | 778 |
| 20261218/02 | 33 | 6 | 8.34 | -18.55 | -10.22 | -14.66 | -2.55 | 880 |
| 20261218/02 | 38 | 82 | 38.21 | -9.63 | 28.58 | 8.22 | -0.95 | 764 |
| 20261218/03 | 34 | 63 | 61.97 | -71.78 | -9.82 | -33.67 | -0.66 | 1,171 |
| 20261218/04 | 30 | 155 | 42.74 | -96.13 | -53.39 | -73.55 | -2.15 | 966 |
| 20261218/05 | 39 | 44 | 41.71 | 23.25 | 64.97 | 43.51 | -0.26 | 1,155 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 8.90 | -66.06 | -57.16 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 2.77 | -21.83 | -19.06 |
| Will the highest temperature in Hong Kong be 21°C on December 18? | 1.10 | -14.04 | -12.94 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 1.32 | -14.22 | -12.90 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 3.49 | -11.71 | -8.22 |
| Will "Avengers: Doomsday" score at least 42 on the Rotten Tomatoes Tomatometer? | 4.32 | -11.44 | -7.12 |
| Shipping targeted in Hormuz on December 18, 2026? | 5.38 | -12.01 | -6.63 |
| Will the highest temperature in Atlanta be between 48°F and 49°F on December 19? | 2.81 | -6.11 | -3.30 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 8.30 | -1.18 | 7.11 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 8.70 | -1.36 | 7.34 |
| Will "Avengers: Doomsday" score at least 43 on the Rotten Tomatoes Tomatometer? | 0.89 | 6.50 | 7.39 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 16.49 | -5.16 | 11.33 |
| Will Spider-Man die in Avengers: Doomsday? | 14.53 | -2.61 | 11.92 |
| Will Loki die in Avengers: Doomsday? | 10.27 | 7.40 | 17.67 |
| Spread: 49ers (-9.5) | 20.05 | 0.00 | 20.05 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 29.51 | -7.44 | 22.07 |