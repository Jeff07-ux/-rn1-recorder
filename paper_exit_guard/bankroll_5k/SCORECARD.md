# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_exitguard`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $95.13 (pessimistic $42.84, optimistic $129.53).
- **Fill PnL** (marked to mid): $-47.65 on 149 fills, $2,533 traded.
- **Net:** $47.48, pessimistic $-4.81. That is about $370 per day (pessimistic $-37).
- **Hours with a positive net:** 3 of 4.

- **Open inventory now:** $764.01 across 24 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.95% (pessimistic -0.10%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 38 markets with about $5,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $95.13 (pessimistic $42.84, optimistic $129.53).
- **Fill PnL** (marked to mid): $-47.65 on 149 fills, $2,533 traded.
- **Net:** $47.48, pessimistic $-4.81. That is about $370 per day (pessimistic $-37).
- **Hours with a positive net:** 3 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/00 | 30 | 33 | 25.19 | -8.38 | 16.81 | 2.11 | -0.50 | 631 |
| 20261218/01 | 36 | 28 | 23.40 | -11.09 | 12.31 | -0.48 | -1.71 | 778 |
| 20261218/02 | 33 | 6 | 8.34 | -18.55 | -10.22 | -14.66 | -2.55 | 880 |
| 20261218/02 | 38 | 82 | 38.21 | -9.63 | 28.58 | 8.22 | -0.95 | 764 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 4.41 | -15.50 | -11.09 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 2.72 | -9.61 | -6.88 |
| Will "Avengers: Doomsday" score at least 42 on the Rotten Tomatoes Tomatometer? | 1.65 | -6.96 | -5.31 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 0.45 | -5.38 | -4.93 |
| Will the highest temperature in Atlanta be between 48°F and 49°F on December 19? | 1.64 | -5.62 | -3.98 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 2.33 | -6.06 | -3.72 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 1.32 | -4.16 | -2.84 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 0.79 | -2.50 | -1.71 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be less than 355m? | 3.24 | 0.00 | 3.24 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 3.29 | 0.00 | 3.29 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 4.10 | -0.60 | 3.50 |
| Will "Zero A.D." gross at least $3M on its 2nd weekend? | 4.24 | -0.40 | 3.84 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 5.45 | -1.51 | 3.95 |
| Will Loki die in Avengers: Doomsday? | 3.98 | 2.85 | 6.83 |
| Spread: 49ers (-9.5) | 8.42 | 0.00 | 8.42 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 1.11 | 15.80 | 16.91 |