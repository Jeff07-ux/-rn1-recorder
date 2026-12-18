# Paper trading: rewards bot, all pooled markets (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 14 (12.2 h of data).
- **Reward:** $870.67 (pessimistic $405.00, optimistic $1,186.32).
- **Fill PnL** (marked to mid): $-198.71 on 1,185 fills, $23,950 traded.
- **Net:** $671.96, pessimistic $206.30. That is about $1,325 per day (pessimistic $407).
- **Hours with a positive net:** 9 of 14.

- **Open inventory now:** $10,584.79 across 187 tokens. Its marks are included in the fill PnL.
- **Resting bids:** about $50,400 (100 shares on both sides of every pooled market).

## Last 24 hours replayed
- **Hours replayed:** 14 (12.2 h of data).
- **Reward:** $870.67 (pessimistic $405.00, optimistic $1,186.32).
- **Fill PnL** (marked to mid): $-198.71 on 1,185 fills, $23,950 traded.
- **Net:** $671.96, pessimistic $206.30. That is about $1,325 per day (pessimistic $407).
- **Hours with a positive net:** 9 of 14.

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
| 20261218/01 | 331 | 72 | 63.12 | 134.03 | 197.15 | 162.78 | -3.73 | 7,790 |
| 20261218/02 | 284 | 15 | 17.12 | 19.62 | 36.75 | 27.07 | -1.54 | 7,904 |
| 20261218/02 | 342 | 56 | 60.17 | -217.63 | -157.46 | -191.97 | +0.11 | 9,031 |
| 20261218/03 | 396 | 83 | 95.00 | -517.02 | -422.01 | -467.71 | -1.11 | 9,280 |
| 20261218/04 | 375 | 160 | 87.19 | 800.83 | 888.02 | 842.49 | -1.50 | 10,585 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| 49ers vs. Chargers | 4.15 | -120.65 | -116.51 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 17.86 | -100.01 | -82.14 |
| Will Spider-Man die in Avengers: Doomsday? | 11.14 | -80.22 | -69.09 |
| Will 96+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 4.16 | -44.50 | -40.34 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.87 | -32.92 | -28.05 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 16.28 | -44.12 | -27.84 |
| Will the average Ornn B200 rental price in March 2027 be above $8.00? | 0.42 | -26.00 | -25.58 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 3.02 | -26.05 | -23.03 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.50 | 18.68 | 21.18 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 15.98 | 5.51 | 21.49 |
| Will Loki die in Avengers: Doomsday? | 20.91 | 7.37 | 28.28 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 300m and 340m? | 9.97 | 18.59 | 28.56 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 20.84 | 15.20 | 36.04 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 39.90 | 12.06 | 51.96 |
| Spread: 49ers (-9.5) | 23.98 | 117.47 | 141.45 |
| 49ers vs. Chargers: O/U 50.5 | 4.11 | 449.50 | 453.61 |