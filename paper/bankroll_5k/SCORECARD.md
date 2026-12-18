# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $251.67 (pessimistic $120.65, optimistic $338.67).
- **Fill PnL** (marked to mid): $-121.39 on 350 fills, $6,823 traded.
- **Net:** $130.28, pessimistic $-0.74. That is about $441 per day (pessimistic $-3).
- **Hours with a positive net:** 6 of 8.

- **Open inventory now:** $1,931.37 across 40 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.61% (pessimistic -0.01%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 35 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $251.67 (pessimistic $120.65, optimistic $338.67).
- **Fill PnL** (marked to mid): $-121.39 on 350 fills, $6,823 traded.
- **Net:** $130.28, pessimistic $-0.74. That is about $441 per day (pessimistic $-3).
- **Hours with a positive net:** 6 of 8.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 7.54 | -53.51 | -45.97 |
| Will OpenAI be the best AI lab on the Vals Science Index at the end of December  | 0.57 | -16.50 | -15.93 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 300m and 340m? | 8.80 | -22.12 | -13.32 |
| Will 90+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 3.34 | -11.48 | -8.14 |
| Will "Zero A.D." gross at least $3M on its 2nd weekend? | 3.14 | -9.92 | -6.78 |
| Will Alice Huang be federally charged by December 31, 2026? | 4.08 | -10.48 | -6.40 |
| Will the Bank of England increase the Bank Rate by 25 bps at the February meetin | 0.44 | -6.50 | -6.06 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be less than 400m? | 2.70 | -7.05 | -4.35 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 6.22 | 3.81 | 10.04 |
| Will Alice Huang be federally charged by March 31, 2027? | 5.00 | 5.50 | 10.50 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 7.20 | 3.51 | 10.71 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 7.26 | 4.97 | 12.23 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 28.40 | -14.73 | 13.68 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 15.08 | 4.84 | 19.93 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.50 | 18.68 | 21.18 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 11.88 | 15.55 | 27.43 |