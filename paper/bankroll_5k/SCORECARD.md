# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $85.98 (pessimistic $45.31, optimistic $108.53).
- **Fill PnL** (marked to mid): $-94.91 on 166 fills, $2,893 traded.
- **Net:** $-8.93, pessimistic $-49.61. That is about $-107 per day (pessimistic $-595).
- **Hours with a positive net:** 1 of 2.

- **Open inventory now:** $1,023.52 across 21 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = -0.18% (pessimistic -0.99%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 32 markets with about $3,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $85.98 (pessimistic $45.31, optimistic $108.53).
- **Fill PnL** (marked to mid): $-94.91 on 166 fills, $2,893 traded.
- **Net:** $-8.93, pessimistic $-49.61. That is about $-107 per day (pessimistic $-595).
- **Hours with a positive net:** 1 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261217/17 | 33 | 72 | 42.07 | -34.34 | 7.73 | -10.83 | -0.65 | 741 |
| 20261217/18 | 32 | 94 | 43.91 | -60.57 | -16.66 | -38.77 | -1.76 | 1,024 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 2.79 | -38.45 | -35.66 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 300m and 340m? | 4.67 | -33.80 | -29.13 |
| Will OpenAI be the best AI lab on the Vals Science Index at the end of December  | 0.57 | -16.50 | -15.93 |
| Will 90+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 3.34 | -11.48 | -8.14 |
| Will the Bank of England increase the Bank Rate by 25 bps at the February meetin | 0.44 | -6.50 | -6.06 |
| Will "Dr. Seuss' The Grinch" be the top US Netflix movie this week? | 2.19 | -6.43 | -4.25 |
| Will 99+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 1.92 | -4.90 | -2.98 |
| Will 87+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 3.00 | -5.14 | -2.14 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be less than 355m? | 2.85 | 0.00 | 2.85 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 3.85 | 0.00 | 3.85 |
| Will Loki die in Avengers: Doomsday? | 5.22 | 0.68 | 5.91 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 3.51 | 2.59 | 6.10 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 0.91 | 5.62 | 6.53 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.61 | 7.20 | 8.81 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 4.44 | 9.12 | 13.56 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.50 | 18.68 | 21.18 |