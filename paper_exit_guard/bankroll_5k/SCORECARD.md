# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_exitguard`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 10 (8.2 h of data).
- **Reward:** $317.33 (pessimistic $160.39, optimistic $399.62).
- **Fill PnL** (marked to mid): $-318.00 on 548 fills, $7,690 traded.
- **Net:** $-0.67, pessimistic $-157.61. That is about $-2 per day (pessimistic $-464).
- **Hours with a positive net:** 6 of 10.

- **Open inventory now:** $1,653.63 across 39 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = -0.01% (pessimistic -3.15%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 34 markets with about $3,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 10 (8.2 h of data).
- **Reward:** $317.33 (pessimistic $160.39, optimistic $399.62).
- **Fill PnL** (marked to mid): $-318.00 on 548 fills, $7,690 traded.
- **Net:** $-0.67, pessimistic $-157.61. That is about $-2 per day (pessimistic $-464).
- **Hours with a positive net:** 6 of 10.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 12.60 | -97.70 | -85.11 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 1.52 | -33.64 | -32.11 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 2.77 | -21.83 | -19.06 |
| Will the highest temperature in Hong Kong be 21°C on December 18? | 1.10 | -14.04 | -12.94 |
| Shipping targeted in Hormuz on December 18, 2026? | 7.12 | -14.45 | -7.33 |
| Will "Avengers: Doomsday" score at least 42 on the Rotten Tomatoes Tomatometer? | 4.32 | -11.44 | -7.12 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 7.58 | -14.47 | -6.89 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 4.22 | -10.80 | -6.57 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 2.09 | 4.14 | 6.23 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 10.42 | -3.32 | 7.10 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 375m and 385m? | 4.51 | 4.00 | 8.51 |
| Will Alice Huang be federally charged by March 31, 2027? | 6.71 | 4.26 | 10.97 |
| Will Loki die in Avengers: Doomsday? | 12.65 | -0.93 | 11.72 |
| Will "Avengers: Doomsday" score at least 43 on the Rotten Tomatoes Tomatometer? | 2.92 | 11.50 | 14.42 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 24.08 | -8.97 | 15.11 |
| Spread: 49ers (-9.5) | 20.05 | 0.00 | 20.05 |