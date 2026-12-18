# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_exitguard`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $279.90 (pessimistic $141.70, optimistic $352.95).
- **Fill PnL** (marked to mid): $-315.04 on 461 fills, $6,392 traded.
- **Net:** $-35.14, pessimistic $-173.34. That is about $-119 per day (pessimistic $-587).
- **Hours with a positive net:** 4 of 8.

- **Open inventory now:** $1,193.72 across 36 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = -0.70% (pessimistic -3.47%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $3,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $279.90 (pessimistic $141.70, optimistic $352.95).
- **Fill PnL** (marked to mid): $-315.04 on 461 fills, $6,392 traded.
- **Net:** $-35.14, pessimistic $-173.34. That is about $-119 per day (pessimistic $-587).
- **Hours with a positive net:** 4 of 8.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 9.49 | -95.12 | -85.63 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 1.52 | -45.14 | -43.62 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 4.05 | -28.59 | -24.54 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 2.77 | -21.83 | -19.06 |
| Will the highest temperature in Hong Kong be 21°C on December 18? | 1.10 | -14.04 | -12.94 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 14.14 | -22.13 | -7.99 |
| Shipping targeted in Hormuz on December 18, 2026? | 5.97 | -13.13 | -7.16 |
| Will "Avengers: Doomsday" score at least 42 on the Rotten Tomatoes Tomatometer? | 4.32 | -11.44 | -7.12 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 2.09 | 4.14 | 6.23 |
| Will Alice Huang be federally charged by March 31, 2027? | 5.98 | 0.76 | 6.74 |
| Will "Avengers: Doomsday" score at least 43 on the Rotten Tomatoes Tomatometer? | 1.81 | 5.50 | 7.31 |
| Will the highest temperature in Chengdu be 8°C on December 18? | 0.55 | 7.67 | 8.23 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 21.14 | -9.94 | 11.20 |
| Will Spider-Man die in Avengers: Doomsday? | 17.04 | -1.16 | 15.88 |
| Will Loki die in Avengers: Doomsday? | 11.25 | 7.56 | 18.81 |
| Spread: 49ers (-9.5) | 20.05 | 0.00 | 20.05 |