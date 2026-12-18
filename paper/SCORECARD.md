# Paper trading: rewards bot, all pooled markets (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 16 (14.2 h of data).
- **Reward:** $1,035.76 (pessimistic $477.16, optimistic $1,406.12).
- **Fill PnL** (marked to mid): $-339.86 on 1,426 fills, $27,926 traded.
- **Net:** $695.90, pessimistic $137.31. That is about $1,178 per day (pessimistic $233).
- **Hours with a positive net:** 10 of 16.

- **Open inventory now:** $11,747.92 across 220 tokens. Its marks are included in the fill PnL.
- **Resting bids:** about $47,600 (100 shares on both sides of every pooled market).

## Last 24 hours replayed
- **Hours replayed:** 16 (14.2 h of data).
- **Reward:** $1,035.76 (pessimistic $477.16, optimistic $1,406.12).
- **Fill PnL** (marked to mid): $-339.86 on 1,426 fills, $27,926 traded.
- **Net:** $695.90, pessimistic $137.31. That is about $1,178 per day (pessimistic $233).
- **Hours with a positive net:** 10 of 16.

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
| 20261218/05 | 374 | 110 | 79.34 | 13.97 | 93.30 | 46.85 | -0.52 | 11,455 |
| 20261218/06 | 364 | 131 | 85.75 | -155.12 | -69.36 | -115.84 | -1.33 | 11,748 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 19.48 | -139.86 | -120.38 |
| 49ers vs. Chargers | 4.15 | -120.65 | -116.51 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 21.10 | -62.14 | -41.04 |
| Will 96+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 4.16 | -44.50 | -40.34 |
| Will Elon Musk post 320-339 tweets from December 11 to December 18, 2026? | 0.90 | -34.09 | -33.19 |
| Will Spider-Man die in Avengers: Doomsday? | 16.03 | -46.81 | -30.78 |
| Will the highest temperature in Shenzhen be 20°C on December 18? | 2.22 | -30.69 | -28.46 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.87 | -32.92 | -28.05 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.87 | 21.66 | 24.52 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 300m and 340m? | 9.97 | 16.66 | 26.63 |
| Will Professor X die in Avengers: Doomsday? | 6.97 | 20.46 | 27.43 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 23.43 | 8.58 | 32.00 |
| Will Loki die in Avengers: Doomsday? | 21.87 | 15.89 | 37.75 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 51.71 | -0.42 | 51.28 |
| Spread: 49ers (-9.5) | 23.98 | 117.47 | 141.45 |
| 49ers vs. Chargers: O/U 50.5 | 4.11 | 449.50 | 453.61 |