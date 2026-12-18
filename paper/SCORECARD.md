# Paper trading: rewards bot, all pooled markets (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $489.23 (pessimistic $226.47, optimistic $672.17).
- **Fill PnL** (marked to mid): $-370.71 on 724 fills, $14,398 traded.
- **Net:** $118.52, pessimistic $-144.24. That is about $401 per day (pessimistic $-489).
- **Hours with a positive net:** 5 of 8.

- **Open inventory now:** $6,366.89 across 129 tokens. Its marks are included in the fill PnL.
- **Resting bids:** about $49,600 (100 shares on both sides of every pooled market).

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $489.23 (pessimistic $226.47, optimistic $672.17).
- **Fill PnL** (marked to mid): $-370.71 on 724 fills, $14,398 traded.
- **Net:** $118.52, pessimistic $-144.24. That is about $401 per day (pessimistic $-489).
- **Hours with a positive net:** 5 of 8.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 7.54 | -53.51 | -45.97 |
| Will 96+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 4.16 | -44.50 | -40.34 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 1.21 | -32.57 | -31.36 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 10.82 | -39.57 | -28.75 |
| Will the highest temperature in Houston be between 64-65°F on December 17? | 1.29 | -23.23 | -21.93 |
| Will Spider-Man die in Avengers: Doomsday? | 1.93 | -20.14 | -18.21 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 2.81 | -19.80 | -16.99 |
| Will OpenAI be the best AI lab on the Vals Science Index at the end of December  | 1.45 | -16.50 | -15.05 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 7.20 | 3.51 | 10.71 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 28.40 | -14.73 | 13.68 |
| Will Alice Huang be federally charged by March 31, 2027? | 6.74 | 10.09 | 16.83 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 4.60 | 13.00 | 17.60 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 15.08 | 4.84 | 19.93 |
| Will the highest temperature in Atlanta be between 52-53°F on December 17? | 1.41 | 18.67 | 20.07 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.50 | 18.68 | 21.18 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 13.65 | 13.36 | 27.01 |