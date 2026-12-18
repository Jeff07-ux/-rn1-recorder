# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_exitguard`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 22 (19.2 h of data).
- **Reward:** $793.18 (pessimistic $400.82, optimistic $982.62).
- **Fill PnL** (marked to mid): $-638.30 on 1,900 fills, $28,923 traded.
- **Net:** $154.88, pessimistic $-237.48. That is about $194 per day (pessimistic $-297).
- **Hours with a positive net:** 13 of 22.

- **Open inventory now:** $1,782.67 across 74 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.10% (pessimistic -4.75%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 42 markets with about $4,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 22 (19.2 h of data).
- **Reward:** $793.18 (pessimistic $400.82, optimistic $982.62).
- **Fill PnL** (marked to mid): $-638.30 on 1,900 fills, $28,923 traded.
- **Net:** $154.88, pessimistic $-237.48. That is about $194 per day (pessimistic $-297).
- **Hours with a positive net:** 13 of 22.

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
| 20261218/12 | 41 | 82 | 41.58 | -17.78 | 23.80 | 2.66 | -0.34 | 1,503 |
| 20261218/13 | 45 | 143 | 42.04 | -9.05 | 32.99 | 11.39 | -0.22 | 1,437 |
| 20261218/14 | 42 | 100 | 36.49 | -47.52 | -11.03 | -29.09 | -1.48 | 1,536 |
| 20261218/15 | 46 | 140 | 36.28 | -32.05 | 4.23 | -13.79 | -1.35 | 1,709 |
| 20261218/16 | 44 | 179 | 33.16 | -79.36 | -46.20 | -62.90 | -1.58 | 1,640 |
| 20261218/17 | 44 | 139 | 48.74 | 26.48 | 75.23 | 52.41 | -0.91 | 2,067 |
| 20261218/18 | 39 | 74 | 22.57 | -62.61 | -40.04 | -51.56 | -1.35 | 1,875 |
| 20261218/18 | 42 | 78 | 22.05 | -47.45 | -25.40 | -36.51 | -1.74 | 1,783 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 38.79 | -152.70 | -113.91 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 12.24 | -65.83 | -53.59 |
| Will the highest temperature in Paris be 11°C on December 18? | 2.10 | -55.02 | -52.91 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 8.80 | -56.90 | -48.10 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 5.12 | -30.74 | -25.61 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 4.75 | -26.37 | -21.61 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 2.77 | -21.83 | -19.06 |
| Will the highest temperature in Helsinki be 1°C on December 18? | 0.00 | -18.78 | -18.78 |
| Will Spider-Man die in Avengers: Doomsday? | 41.96 | -14.06 | 27.90 |
| Will the highest temperature in Miami be between 74-75°F on December 18? | 3.49 | 25.96 | 29.44 |
| Will the highest temperature in Helsinki be 2°C on December 18? | 7.08 | 29.67 | 36.75 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 8.37 | 29.70 | 38.07 |
| Will Loki die in Avengers: Doomsday? | 44.41 | 1.21 | 45.63 |
| Will the highest temperature in Shenzhen be 17°C on December 19? | 1.24 | 45.76 | 47.01 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 81.31 | -28.58 | 52.72 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 18.88 | 48.82 | 67.70 |