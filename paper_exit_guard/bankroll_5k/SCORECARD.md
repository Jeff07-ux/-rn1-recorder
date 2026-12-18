# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_exitguard`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $157.10 (pessimistic $80.95, optimistic $203.09).
- **Fill PnL** (marked to mid): $-119.43 on 212 fills, $3,210 traded.
- **Net:** $37.66, pessimistic $-38.48. That is about $221 per day (pessimistic $-226).
- **Hours with a positive net:** 3 of 5.

- **Open inventory now:** $1,171.17 across 30 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.75% (pessimistic -0.77%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 34 markets with about $4,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $157.10 (pessimistic $80.95, optimistic $203.09).
- **Fill PnL** (marked to mid): $-119.43 on 212 fills, $3,210 traded.
- **Net:** $37.66, pessimistic $-38.48. That is about $221 per day (pessimistic $-226).
- **Hours with a positive net:** 3 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/00 | 30 | 33 | 25.19 | -8.38 | 16.81 | 2.11 | -0.50 | 631 |
| 20261218/01 | 36 | 28 | 23.40 | -11.09 | 12.31 | -0.48 | -1.71 | 778 |
| 20261218/02 | 33 | 6 | 8.34 | -18.55 | -10.22 | -14.66 | -2.55 | 880 |
| 20261218/02 | 38 | 82 | 38.21 | -9.63 | 28.58 | 8.22 | -0.95 | 764 |
| 20261218/03 | 34 | 63 | 61.97 | -71.78 | -9.82 | -33.67 | -0.66 | 1,171 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 5.49 | -44.90 | -39.41 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 1.93 | -18.65 | -16.72 |
| Will the highest temperature in Hong Kong be 21°C on December 18? | 1.10 | -14.04 | -12.94 |
| Will "Avengers: Doomsday" score at least 42 on the Rotten Tomatoes Tomatometer? | 2.37 | -12.47 | -10.11 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 1.26 | -6.95 | -5.69 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 0.45 | -5.38 | -4.93 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 6.47 | -11.30 | -4.83 |
| Will the highest temperature in Atlanta be between 48°F and 49°F on December 19? | 2.10 | -5.62 | -3.52 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.61 | -1.39 | 5.22 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 10.26 | -4.65 | 5.61 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 8.30 | -0.53 | 7.77 |
| Will Spider-Man die in Avengers: Doomsday? | 7.86 | 0.64 | 8.51 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 12.00 | -0.03 | 11.97 |
| Will Loki die in Avengers: Doomsday? | 6.95 | 6.67 | 13.61 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 1.47 | 17.38 | 18.84 |
| Spread: 49ers (-9.5) | 19.34 | 0.00 | 19.34 |