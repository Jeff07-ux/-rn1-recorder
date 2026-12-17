# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $201.46 (pessimistic $97.70, optimistic $269.43).
- **Fill PnL** (marked to mid): $-105.83 on 277 fills, $5,234 traded.
- **Net:** $95.63, pessimistic $-8.13. That is about $451 per day (pessimistic $-38).
- **Hours with a positive net:** 5 of 6.

- **Open inventory now:** $1,822.04 across 37 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.91% (pessimistic -0.16%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 44 markets with about $4,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $201.46 (pessimistic $97.70, optimistic $269.43).
- **Fill PnL** (marked to mid): $-105.83 on 277 fills, $5,234 traded.
- **Net:** $95.63, pessimistic $-8.13. That is about $451 per day (pessimistic $-38).
- **Hours with a positive net:** 5 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261217/17 | 33 | 72 | 42.07 | -34.34 | 7.73 | -10.83 | -0.65 | 741 |
| 20261217/18 | 32 | 94 | 43.91 | -60.57 | -16.66 | -38.77 | -1.76 | 1,024 |
| 20261217/19 | 30 | 29 | 31.62 | 9.75 | 41.37 | 23.94 | -1.58 | 1,116 |
| 20261217/20 | 37 | 23 | 32.05 | 16.99 | 49.04 | 31.78 | -0.36 | 959 |
| 20261217/20 | 37 | 7 | 7.79 | 0.48 | 8.27 | 4.00 | -2.49 | 975 |
| 20261217/21 | 44 | 52 | 44.03 | -38.14 | 5.89 | -18.24 | -3.16 | 1,822 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 4.59 | -33.63 | -29.04 |
| Will OpenAI be the best AI lab on the Vals Science Index at the end of December  | 0.57 | -16.50 | -15.93 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 4.68 | -14.35 | -9.68 |
| Will 90+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 3.34 | -11.48 | -8.14 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 0.97 | -8.80 | -7.83 |
| Will "Zero A.D." gross at least $3M on its 2nd weekend? | 1.08 | -7.79 | -6.71 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 300m and 340m? | 8.25 | -14.83 | -6.58 |
| Will Alice Huang be federally charged by December 31, 2026? | 4.08 | -10.48 | -6.40 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 6.27 | 0.99 | 7.26 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 1.89 | 5.59 | 7.47 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 23.35 | -15.04 | 8.31 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 5.82 | 3.81 | 9.63 |
| Will Loki die in Avengers: Doomsday? | 12.44 | -2.68 | 9.75 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.56 | 7.30 | 13.86 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.50 | 18.68 | 21.18 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 10.83 | 12.46 | 23.30 |