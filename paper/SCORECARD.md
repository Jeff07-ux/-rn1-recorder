# Paper trading: rewards bot, all pooled markets (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $383.02 (pessimistic $178.81, optimistic $522.23).
- **Fill PnL** (marked to mid): $-314.58 on 566 fills, $10,284 traded.
- **Net:** $68.44, pessimistic $-135.77. That is about $323 per day (pessimistic $-641).
- **Hours with a positive net:** 4 of 6.

- **Open inventory now:** $4,553.69 across 105 tokens. Its marks are included in the fill PnL.
- **Resting bids:** about $48,600 (100 shares on both sides of every pooled market).

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $383.02 (pessimistic $178.81, optimistic $522.23).
- **Fill PnL** (marked to mid): $-314.58 on 566 fills, $10,284 traded.
- **Net:** $68.44, pessimistic $-135.77. That is about $323 per day (pessimistic $-641).
- **Hours with a positive net:** 4 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261217/17 | 338 | 101 | 78.21 | -68.84 | 9.37 | -29.46 | -0.44 | 1,113 |
| 20261217/18 | 311 | 186 | 82.73 | -128.84 | -46.10 | -87.84 | -2.23 | 2,453 |
| 20261217/19 | 310 | 100 | 72.24 | -91.95 | -19.72 | -59.63 | -1.31 | 3,389 |
| 20261217/20 | 313 | 78 | 60.40 | 44.08 | 104.48 | 71.89 | -1.10 | 3,734 |
| 20261217/20 | 311 | 15 | 12.80 | -3.63 | 9.17 | 2.07 | -4.57 | 3,911 |
| 20261217/21 | 375 | 86 | 76.64 | -65.40 | 11.24 | -32.80 | -2.18 | 4,554 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will 96+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 4.16 | -44.50 | -40.34 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 0.99 | -39.24 | -38.25 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 4.59 | -33.63 | -29.04 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 8.24 | -34.77 | -26.53 |
| Will Spider-Man die in Avengers: Doomsday? | 1.76 | -27.14 | -25.38 |
| Will the highest temperature in Houston be between 64-65°F on December 17? | 1.29 | -23.23 | -21.93 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 1.81 | -20.72 | -18.91 |
| Will OpenAI be the best AI lab on the Vals Science Index at the end of December  | 1.45 | -16.50 | -15.05 |
| Will Loki die in Avengers: Doomsday? | 12.44 | -2.68 | 9.75 |
| Will Alice Huang be federally charged by March 31, 2027? | 5.23 | 6.88 | 12.11 |
| Will the highest temperature in Dallas be between 56-57°F on December 17? | 2.14 | 11.16 | 13.30 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 8.15 | 7.93 | 16.08 |
| Will Professor X die in Avengers: Doomsday? | 3.20 | 14.68 | 17.88 |
| Will the highest temperature in Atlanta be between 52-53°F on December 17? | 1.41 | 18.67 | 20.07 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.50 | 18.68 | 21.18 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 10.83 | 12.46 | 23.30 |