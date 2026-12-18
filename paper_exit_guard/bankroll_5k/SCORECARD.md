# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_exitguard`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $413.04 (pessimistic $205.36, optimistic $514.34).
- **Fill PnL** (marked to mid): $-253.87 on 733 fills, $11,039 traded.
- **Net:** $159.16, pessimistic $-48.51. That is about $376 per day (pessimistic $-115).
- **Hours with a positive net:** 8 of 12.

- **Open inventory now:** $1,580.30 across 46 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.18% (pessimistic -0.97%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $4,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $413.04 (pessimistic $205.36, optimistic $514.34).
- **Fill PnL** (marked to mid): $-253.87 on 733 fills, $11,039 traded.
- **Net:** $159.16, pessimistic $-48.51. That is about $376 per day (pessimistic $-115).
- **Hours with a positive net:** 8 of 12.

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
| 20261218/06 | 37 | 50 | 38.34 | -122.73 | -84.39 | -104.81 | -2.84 | 1,194 |
| 20261218/07 | 36 | 32 | 23.96 | 10.23 | 34.18 | 22.31 | -1.72 | 1,603 |
| 20261218/07 | 34 | 55 | 13.48 | -13.18 | 0.29 | -6.57 | -1.13 | 1,654 |
| 20261218/08 | 38 | 88 | 41.99 | 16.48 | 58.47 | 35.47 | -1.84 | 1,481 |
| 20261218/09 | 37 | 97 | 53.71 | 47.64 | 101.35 | 73.63 | -2.16 | 1,580 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 16.27 | -93.36 | -77.08 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 2.67 | -28.23 | -25.56 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 2.77 | -21.83 | -19.06 |
| Will the highest temperature in Hong Kong be 21°C on December 18? | 1.10 | -14.04 | -12.94 |
| Shipping targeted in Hormuz on December 18, 2026? | 9.55 | -19.84 | -10.29 |
| Will "Avengers: Doomsday" score at least 42 on the Rotten Tomatoes Tomatometer? | 4.78 | -13.25 | -8.47 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 22.79 | -30.92 | -8.13 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 4.22 | -10.80 | -6.57 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 14.72 | -3.16 | 11.56 |
| Will Alice Huang be federally charged by March 31, 2027? | 8.42 | 6.94 | 15.36 |
| Spread: 49ers (-9.5) | 20.05 | 0.00 | 20.05 |
| Will Spider-Man die in Avengers: Doomsday? | 22.43 | -0.52 | 21.92 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 47.58 | -24.33 | 23.25 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 34.58 | -9.00 | 25.58 |
| Will Loki die in Avengers: Doomsday? | 25.05 | 7.28 | 32.33 |
| Will "Avengers: Doomsday" score at least 43 on the Rotten Tomatoes Tomatometer? | 5.32 | 27.43 | 32.75 |