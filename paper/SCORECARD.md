# Paper trading: rewards bot, all pooled markets (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $548.06 (pessimistic $252.18, optimistic $752.00).
- **Fill PnL** (marked to mid): $-418.55 on 799 fills, $16,108 traded.
- **Net:** $129.51, pessimistic $-166.36. That is about $384 per day (pessimistic $-494).
- **Hours with a positive net:** 6 of 9.

- **Open inventory now:** $7,099.53 across 143 tokens. Its marks are included in the fill PnL.
- **Resting bids:** about $48,500 (100 shares on both sides of every pooled market).

## Last 24 hours replayed
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $548.06 (pessimistic $252.18, optimistic $752.00).
- **Fill PnL** (marked to mid): $-418.55 on 799 fills, $16,108 traded.
- **Net:** $129.51, pessimistic $-166.36. That is about $384 per day (pessimistic $-494).
- **Hours with a positive net:** 6 of 9.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261217/17 | 338 | 101 | 78.21 | -68.84 | 9.37 | -29.46 | -0.44 | 1,113 |
| 20261217/18 | 311 | 186 | 82.73 | -128.84 | -46.10 | -87.84 | -2.23 | 2,453 |
| 20261217/19 | 310 | 100 | 72.24 | -91.95 | -19.72 | -59.63 | -1.31 | 3,389 |
| 20261217/20 | 313 | 78 | 60.40 | 44.08 | 104.48 | 71.89 | -1.10 | 3,734 |
| 20261217/20 | 311 | 15 | 12.80 | -3.63 | 9.17 | 2.07 | -4.57 | 3,911 |
| 20261217/21 | 375 | 86 | 76.64 | -65.40 | 11.24 | -32.80 | -2.18 | 4,554 |
| 20261217/22 | 350 | 83 | 51.77 | -52.82 | -1.05 | -29.19 | -1.33 | 5,839 |
| 20261217/23 | 347 | 75 | 54.44 | -3.30 | 51.14 | 20.72 | -2.94 | 6,367 |
| 20261218/00 | 345 | 75 | 58.83 | -47.84 | 10.99 | -22.12 | -1.10 | 7,100 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 9.80 | -51.08 | -41.28 |
| Will 96+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 4.16 | -44.50 | -40.34 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 1.52 | -32.57 | -31.04 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 12.44 | -42.54 | -30.10 |
| Will the average Ornn B200 rental price in March 2027 be above $8.00? | 0.17 | -30.00 | -29.83 |
| Will Spider-Man die in Avengers: Doomsday? | 2.90 | -31.12 | -28.23 |
| Will the highest temperature in Houston be between 64-65°F on December 17? | 1.29 | -23.23 | -21.93 |
| Will OpenAI be the best AI lab on the Vals Science Index at the end of December  | 1.45 | -16.50 | -15.05 |
| Will Donald Trump post 40-59 Truth Social posts from December 11 to December 18, | 5.26 | 7.34 | 12.59 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.62 | 10.00 | 15.62 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 7.02 | 8.78 | 15.80 |
| Will Alice Huang be federally charged by March 31, 2027? | 7.41 | 9.29 | 16.70 |
| Will the highest temperature in Atlanta be between 52-53°F on December 17? | 1.41 | 18.67 | 20.07 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 15.75 | 5.26 | 21.01 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.50 | 18.68 | 21.18 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.54 | 13.96 | 30.50 |