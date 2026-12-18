# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $276.44 (pessimistic $131.31, optimistic $370.66).
- **Fill PnL** (marked to mid): $-127.32 on 381 fills, $7,576 traded.
- **Net:** $149.12, pessimistic $3.99. That is about $443 per day (pessimistic $12).
- **Hours with a positive net:** 7 of 9.

- **Open inventory now:** $2,312.72 across 41 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.98% (pessimistic +0.08%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 30 markets with about $3,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $276.44 (pessimistic $131.31, optimistic $370.66).
- **Fill PnL** (marked to mid): $-127.32 on 381 fills, $7,576 traded.
- **Net:** $149.12, pessimistic $3.99. That is about $443 per day (pessimistic $12).
- **Hours with a positive net:** 7 of 9.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 9.80 | -51.08 | -41.28 |
| Will OpenAI be the best AI lab on the Vals Science Index at the end of December  | 0.57 | -16.50 | -15.93 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 300m and 340m? | 9.05 | -23.19 | -14.14 |
| Will 90+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 3.34 | -11.48 | -8.14 |
| Will Alice Huang be federally charged by December 31, 2026? | 4.08 | -10.48 | -6.40 |
| Will the Bank of England increase the Bank Rate by 25 bps at the February meetin | 0.44 | -6.50 | -6.06 |
| Will "Zero A.D." gross at least $3M on its 2nd weekend? | 4.97 | -9.67 | -4.71 |
| Will Professor X die in Avengers: Doomsday? | 4.22 | -8.53 | -4.31 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 3.06 | 7.60 | 10.66 |
| Will Alice Huang be federally charged by March 31, 2027? | 5.67 | 5.00 | 10.67 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 7.36 | 3.51 | 10.87 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 0.55 | 14.06 | 14.60 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 7.02 | 8.78 | 15.80 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 15.75 | 5.26 | 21.01 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.50 | 18.68 | 21.18 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 14.77 | 20.37 | 35.14 |