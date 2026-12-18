# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $385.86 (pessimistic $191.11, optimistic $513.59).
- **Fill PnL** (marked to mid): $-179.35 on 481 fills, $9,071 traded.
- **Net:** $206.50, pessimistic $11.76. That is about $444 per day (pessimistic $25).
- **Hours with a positive net:** 10 of 13.

- **Open inventory now:** $2,266.01 across 49 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +4.13% (pessimistic +0.24%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 36 markets with about $5,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $385.86 (pessimistic $191.11, optimistic $513.59).
- **Fill PnL** (marked to mid): $-179.35 on 481 fills, $9,071 traded.
- **Net:** $206.50, pessimistic $11.76. That is about $444 per day (pessimistic $25).
- **Hours with a positive net:** 10 of 13.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 10.88 | -51.42 | -40.54 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 13.77 | -52.10 | -38.33 |
| Will Spider-Man die in Avengers: Doomsday? | 9.60 | -26.05 | -16.45 |
| Will OpenAI be the best AI lab on the Vals Science Index at the end of December  | 0.57 | -16.50 | -15.93 |
| Will Alice Huang be federally charged by December 31, 2026? | 5.02 | -19.63 | -14.61 |
| Will the highest temperature in Hong Kong be 21°C on December 18? | 0.78 | -11.74 | -10.96 |
| Will 90+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 3.34 | -11.48 | -8.14 |
| Will the Bank of England increase the Bank Rate by 25 bps at the February meetin | 0.44 | -6.50 | -6.06 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be less than 355m? | 13.63 | 2.68 | 16.32 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 9.51 | 7.15 | 16.66 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 15.13 | 6.00 | 21.13 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.50 | 18.68 | 21.18 |
| Will Loki die in Avengers: Doomsday? | 20.20 | 1.73 | 21.93 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 32.32 | -8.35 | 23.96 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 31.05 | 11.44 | 42.49 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 18.17 | 24.67 | 42.83 |