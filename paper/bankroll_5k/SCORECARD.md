# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 22 (19.2 h of data).
- **Reward:** $649.33 (pessimistic $320.22, optimistic $844.95).
- **Fill PnL** (marked to mid): $-235.76 on 889 fills, $16,030 traded.
- **Net:** $413.57, pessimistic $84.46. That is about $516 per day (pessimistic $105).
- **Hours with a positive net:** 15 of 22.

- **Open inventory now:** $3,124.00 across 62 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +8.27% (pessimistic +1.69%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 35 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 22 (19.2 h of data).
- **Reward:** $649.33 (pessimistic $320.22, optimistic $844.95).
- **Fill PnL** (marked to mid): $-235.76 on 889 fills, $16,030 traded.
- **Net:** $413.57, pessimistic $84.46. That is about $516 per day (pessimistic $105).
- **Hours with a positive net:** 15 of 22.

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
| 20261218/07 | 36 | 34 | 21.10 | 70.96 | 92.07 | 81.35 | -2.10 | 2,617 |
| 20261218/07 | 35 | 32 | 10.26 | -37.05 | -26.80 | -32.45 | -1.42 | 2,650 |
| 20261218/08 | 31 | 32 | 30.71 | -66.19 | -35.48 | -52.15 | -2.50 | 2,546 |
| 20261218/09 | 33 | 44 | 32.16 | 102.75 | 134.91 | 118.58 | -3.75 | 2,710 |
| 20261218/10 | 34 | 62 | 29.37 | 10.95 | 40.31 | 25.69 | -1.44 | 3,120 |
| 20261218/11 | 35 | 32 | 36.49 | -0.18 | 36.31 | 19.89 | -1.93 | 3,124 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 21.95 | -112.45 | -90.50 |
| Will the highest temperature in Paris be 11°C on December 18? | 0.32 | -46.44 | -46.12 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 30.16 | -56.61 | -26.45 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 2.67 | -23.77 | -21.11 |
| Will OpenAI be the best AI lab on the Vals Science Index at the end of December  | 0.57 | -16.50 | -15.93 |
| Will Alice Huang be federally charged by December 31, 2026? | 5.32 | -16.58 | -11.26 |
| Will the highest temperature in Hong Kong be 21°C on December 18? | 0.78 | -11.74 | -10.96 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 3.08 | -12.50 | -9.42 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 17.14 | 7.62 | 24.76 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 18.25 | 6.98 | 25.22 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 300m and 340m? | 9.97 | 23.30 | 33.27 |
| Will Spider-Man die in Avengers: Doomsday? | 28.47 | 4.97 | 33.44 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 5.61 | 35.14 | 40.76 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 25.53 | 27.50 | 53.03 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 58.52 | 13.61 | 72.14 |
| Will Loki die in Avengers: Doomsday? | 39.91 | 41.87 | 81.78 |