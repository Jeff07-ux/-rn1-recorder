# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 16 (14.2 h of data).
- **Reward:** $489.23 (pessimistic $240.53, optimistic $639.39).
- **Fill PnL** (marked to mid): $-316.99 on 653 fills, $11,263 traded.
- **Net:** $172.25, pessimistic $-76.46. That is about $292 per day (pessimistic $-129).
- **Hours with a positive net:** 11 of 16.

- **Open inventory now:** $2,388.04 across 55 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.44% (pessimistic -1.53%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 34 markets with about $3,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 16 (14.2 h of data).
- **Reward:** $489.23 (pessimistic $240.53, optimistic $639.39).
- **Fill PnL** (marked to mid): $-316.99 on 653 fills, $11,263 traded.
- **Net:** $172.25, pessimistic $-76.46. That is about $292 per day (pessimistic $-129).
- **Hours with a positive net:** 11 of 16.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261217/17 | 33 | 72 | 42.07 | -34.34 | 7.73 | -10.83 | -0.65 | 741 |
| 20261217/18 | 32 | 94 | 43.91 | -60.57 | -16.66 | -38.77 | -1.76 | 1,024 |
| 20261217/19 | 30 | 29 | 31.62 | 9.75 | 41.37 | 23.94 | -1.58 | 1,116 |
| 20261217/20 | 37 | 23 | 32.05 | 16.99 | 49.04 | 31.78 | -0.36 | 959 |
| 20261217/20 | 37 | 7 | 7.79 | 0.48 | 8.27 | 4.00 | -2.49 | 975 |
| 20261217/21 | 44 | 52 | 44.03 | -38.14 | 5.89 | -18.24 | -3.16 | 1,822 |
| 20261217/22 | 30 | 50 | 25.70 | -35.25 | -9.55 | -23.47 | -2.54 | 1,940 |
| 20261217/23 | 35 | 23 | 24.51 | 19.69 | 44.20 | 30.86 | -1.86 | 1,931 |
| 20261218/00 | 30 | 31 | 24.77 | -5.93 | 18.84 | 4.74 | -0.55 | 2,313 |
| 20261218/01 | 35 | 22 | 24.95 | 5.79 | 30.75 | 17.72 | -1.85 | 2,266 |
| 20261218/02 | 30 | 5 | 6.51 | -21.86 | -15.35 | -18.84 | -3.27 | 2,118 |
| 20261218/02 | 42 | 24 | 26.44 | -13.14 | 13.30 | -0.47 | -1.51 | 2,058 |
| 20261218/03 | 36 | 49 | 51.52 | -22.82 | 28.69 | 9.36 | -0.53 | 2,266 |
| 20261218/04 | 35 | 80 | 35.41 | -83.53 | -48.12 | -65.37 | -2.40 | 2,445 |
| 20261218/05 | 40 | 36 | 32.80 | 53.27 | 86.07 | 67.63 | -0.21 | 2,486 |
| 20261218/06 | 34 | 56 | 35.17 | -107.38 | -72.22 | -90.48 | -2.40 | 2,388 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 13.40 | -112.96 | -99.56 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 21.10 | -62.14 | -41.04 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 2.67 | -23.77 | -21.11 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 2.43 | -21.30 | -18.87 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 1.40 | -19.71 | -18.31 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 1.60 | -18.06 | -16.47 |
| Will OpenAI be the best AI lab on the Vals Science Index at the end of December  | 0.57 | -16.50 | -15.93 |
| Will Alice Huang be federally charged by December 31, 2026? | 5.02 | -19.63 | -14.61 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 16.55 | 0.70 | 17.25 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be less than 355m? | 19.46 | 1.36 | 20.82 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 12.30 | 9.68 | 21.98 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.87 | 21.66 | 24.52 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 300m and 340m? | 9.97 | 16.66 | 26.63 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 21.65 | 12.10 | 33.75 |
| Will Loki die in Avengers: Doomsday? | 21.87 | 15.89 | 37.75 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 51.71 | -0.42 | 51.28 |