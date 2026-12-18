# Paper trading: rewards bot, bankroll $300 (forward test)

Strategy: `paper_rw_1back_jump_small_exitguard`. Size 5 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $60, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $64.58 (pessimistic $28.37, optimistic $77.68).
- **Fill PnL** (marked to mid): $-36.98 on 361 fills, $3,767 traded.
- **Net:** $27.59, pessimistic $-8.62. That is about $65 per day (pessimistic $-20).
- **Hours with a positive net:** 7 of 12.

- **Open inventory now:** $243.18 across 13 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $300, fixed (profits not reinvested). Net since start = +9.20% (pessimistic -2.87%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $290 of bids.

## Last 24 hours replayed
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $64.58 (pessimistic $28.37, optimistic $77.68).
- **Fill PnL** (marked to mid): $-36.98 on 361 fills, $3,767 traded.
- **Net:** $27.59, pessimistic $-8.62. That is about $65 per day (pessimistic $-20).
- **Hours with a positive net:** 7 of 12.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Tokyo be 17°C on December 18? | 2.01 | -6.94 | -4.93 |
| Will the highest temperature in Hong Kong be 21°C on December 18? | 0.58 | -4.56 | -3.99 |
| Shipping targeted in Hormuz on December 18, 2026? | 1.35 | -3.50 | -2.15 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 0.50 | -1.70 | -1.20 |
| Will the highest temperature in Singapore be 32°C on December 18? | 0.20 | -0.94 | -0.74 |
| Will "The Murder of JonBenét Ramsey: Limited Series" be the top US Netflix show  | 0.02 | 0.00 | 0.02 |
| Will "Avengers: Doomsday" score at least 39 on the Rotten Tomatoes Tomatometer? | 0.04 | 0.00 | 0.04 |
| Will "Avengers: Doomsday" score at least 42 on the Rotten Tomatoes Tomatometer? | 0.05 | 0.00 | 0.05 |
| Will the highest temperature in Wellington be 20°C on December 18? | 0.80 | 0.00 | 0.80 |
| Will "Avengers: Doomsday" score at least 43 on the Rotten Tomatoes Tomatometer? | 0.66 | 0.42 | 1.08 |
| Will "Zero A.D." gross at least $3M on its 2nd weekend? | 1.82 | -0.40 | 1.42 |
| Will Spider-Man die in Avengers: Doomsday? | 16.41 | -14.11 | 2.30 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 1.79 | 1.99 | 3.78 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 1.86 | 2.59 | 4.45 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be less than 355m? | 7.61 | -1.73 | 5.88 |
| Will Loki die in Avengers: Doomsday? | 21.93 | -4.70 | 17.22 |