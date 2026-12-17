# Paper trading: rewards bot, all pooled markets (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $160.95 (pessimistic $80.38, optimistic $211.15).
- **Fill PnL** (marked to mid): $-197.68 on 287 fills, $4,915 traded.
- **Net:** $-36.73, pessimistic $-117.30. That is about $-440 per day (pessimistic $-1,406).
- **Hours with a positive net:** 1 of 2.

- **Open inventory now:** $2,452.59 across 65 tokens. Its marks are included in the fill PnL.
- **Resting bids:** about $42,400 (100 shares on both sides of every pooled market).

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $160.95 (pessimistic $80.38, optimistic $211.15).
- **Fill PnL** (marked to mid): $-197.68 on 287 fills, $4,915 traded.
- **Net:** $-36.73, pessimistic $-117.30. That is about $-440 per day (pessimistic $-1,406).
- **Hours with a positive net:** 1 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261217/17 | 338 | 101 | 78.21 | -68.84 | 9.37 | -29.46 | -0.44 | 1,113 |
| 20261217/18 | 311 | 186 | 82.73 | -128.84 | -46.10 | -87.84 | -2.23 | 2,453 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will 96+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 4.16 | -44.50 | -40.34 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 2.79 | -38.45 | -35.66 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 3.56 | -34.17 | -30.62 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 300m and 340m? | 4.67 | -33.80 | -29.13 |
| Will OpenAI be the best AI lab on the Vals Science Index at the end of December  | 1.45 | -16.50 | -15.05 |
| Will 93+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 0.09 | -10.45 | -10.36 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.58 | -10.00 | -9.42 |
| Will 90+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 3.34 | -11.48 | -8.14 |
| Will Loki die in Avengers: Doomsday? | 5.22 | 0.68 | 5.91 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 3.51 | 2.59 | 6.10 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 0.91 | 5.62 | 6.53 |
| Will the highest temperature in Dallas be between 56-57°F on December 17? | 0.92 | 8.18 | 9.10 |
| Will Professor X die in Avengers: Doomsday? | 0.57 | 9.10 | 9.67 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 3.20 | 7.87 | 11.07 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 4.44 | 9.12 | 13.56 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.50 | 18.68 | 21.18 |