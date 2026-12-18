# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_exitguard`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 14 (12.2 h of data).
- **Reward:** $510.27 (pessimistic $258.88, optimistic $635.02).
- **Fill PnL** (marked to mid): $-368.96 on 965 fills, $14,410 traded.
- **Net:** $141.32, pessimistic $-110.08. That is about $279 per day (pessimistic $-217).
- **Hours with a positive net:** 9 of 14.

- **Open inventory now:** $1,652.95 across 51 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.83% (pessimistic -2.20%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 41 markets with about $4,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 14 (12.2 h of data).
- **Reward:** $510.27 (pessimistic $258.88, optimistic $635.02).
- **Fill PnL** (marked to mid): $-368.96 on 965 fills, $14,410 traded.
- **Net:** $141.32, pessimistic $-110.08. That is about $279 per day (pessimistic $-217).
- **Hours with a positive net:** 9 of 14.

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
| 20261218/10 | 42 | 136 | 44.24 | -73.28 | -29.04 | -50.17 | -1.74 | 1,640 |
| 20261218/11 | 41 | 96 | 53.00 | -41.80 | 11.19 | -11.40 | -1.01 | 1,653 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 24.68 | -96.14 | -71.46 |
| Will the highest temperature in Paris be 11°C on December 18? | 0.64 | -49.93 | -49.29 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 4.11 | -26.58 | -22.47 |
| Will Vesna Spasojević Brkić be the next Prime Minister of Serbia? | 0.69 | -21.00 | -20.31 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 2.77 | -21.83 | -19.06 |
| Will the highest temperature in Hong Kong be 21°C on December 18? | 1.10 | -14.04 | -12.94 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 2.20 | -12.50 | -10.30 |
| Will "Avengers: Doomsday" score at least 42 on the Rotten Tomatoes Tomatometer? | 7.29 | -15.28 | -7.99 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.62 | -1.05 | 16.57 |
| Spread: 49ers (-9.5) | 20.05 | 0.00 | 20.05 |
| Will Spider-Man die in Avengers: Doomsday? | 28.40 | -7.33 | 21.07 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 52.13 | -28.20 | 23.93 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.98 | 19.57 | 24.55 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 51.21 | -25.55 | 25.66 |
| Will "Avengers: Doomsday" score at least 43 on the Rotten Tomatoes Tomatometer? | 8.76 | 20.38 | 29.14 |
| Will Loki die in Avengers: Doomsday? | 31.34 | 16.93 | 48.27 |