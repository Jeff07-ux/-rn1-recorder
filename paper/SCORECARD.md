# Paper trading: rewards bot, all pooled markets (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 30 (26.3 h of data).
- **Reward:** $2,041.01 (pessimistic $943.68, optimistic $2,786.28).
- **Fill PnL** (marked to mid): $-633.00 on 3,095 fills, $55,131 traded.
- **Net:** $1,408.02, pessimistic $310.68. That is about $1,285 per day (pessimistic $284).
- **Hours with a positive net:** 21 of 30.

- **Open inventory now:** $18,004.74 across 367 tokens. Its marks are included in the fill PnL.
- **Resting bids:** about $47,600 (100 shares on both sides of every pooled market).

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $1,657.99 (pessimistic $764.87, optimistic $2,264.05).
- **Fill PnL** (marked to mid): $-318.41 on 2,529 fills, $44,847 traded.
- **Net:** $1,339.58, pessimistic $446.46. That is about $1,516 per day (pessimistic $505).
- **Hours with a positive net:** 17 of 24.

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
| 20261218/07 | 336 | 58 | 48.25 | 85.69 | 133.94 | 107.56 | -1.09 | 12,333 |
| 20261218/07 | 334 | 56 | 21.00 | -128.58 | -107.58 | -119.45 | -2.50 | 12,298 |
| 20261218/08 | 352 | 101 | 75.33 | -18.90 | 56.44 | 15.16 | -1.48 | 12,300 |
| 20261218/09 | 349 | 129 | 79.56 | -39.59 | 39.97 | -4.69 | -2.12 | 13,144 |
| 20261218/10 | 357 | 144 | 71.36 | 7.78 | 79.14 | 41.49 | -1.47 | 13,525 |
| 20261218/11 | 371 | 126 | 94.84 | -90.23 | 4.61 | -42.96 | -1.45 | 13,840 |
| 20261218/12 | 352 | 97 | 80.76 | -2.09 | 78.66 | 35.61 | -0.74 | 14,600 |
| 20261218/13 | 378 | 165 | 74.48 | -56.08 | 18.40 | -23.28 | -0.93 | 14,816 |
| 20261218/14 | 384 | 137 | 83.10 | -98.67 | -15.57 | -59.40 | -2.94 | 15,325 |
| 20261218/15 | 379 | 150 | 76.96 | 60.38 | 137.34 | 96.96 | -3.24 | 15,769 |
| 20261218/16 | 393 | 232 | 98.13 | -0.65 | 97.48 | 44.07 | -2.71 | 17,834 |
| 20261218/17 | 384 | 128 | 108.96 | 160.79 | 269.75 | 212.63 | -0.52 | 18,498 |
| 20261218/18 | 345 | 74 | 47.22 | -196.34 | -149.13 | -173.94 | -2.18 | 18,492 |
| 20261218/18 | 356 | 72 | 45.30 | 23.35 | 68.65 | 43.62 | -0.94 | 18,005 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| 49ers vs. Chargers | 4.15 | -120.65 | -116.51 |
| Will the Central Bank of Colombia increase the monetary policy interest rate by  | 0.00 | -90.98 | -90.98 |
| Will the highest temperature in Guangzhou be 13°C on December 19? | 5.17 | -75.05 | -69.88 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 9.57 | -77.74 | -68.16 |
| Will the highest temperature in Shanghai be 10°C on December 18? | 7.09 | -70.88 | -63.79 |
| Will the highest temperature in Paris be 11°C on December 18? | 2.78 | -66.38 | -63.60 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 10.07 | -68.54 | -58.48 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 7.84 | -62.67 | -54.83 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 8.40 | 78.91 | 87.31 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 85.63 | 8.55 | 94.18 |
| Spread: UConn (-1.5) | 8.44 | 87.83 | 96.28 |
| Will the highest temperature in Shenzhen be 17°C on December 19? | 1.65 | 99.09 | 100.75 |
| UConn vs. Florida Atlantic | 5.76 | 102.16 | 107.92 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 71.08 | 51.28 | 122.37 |
| Spread: 49ers (-9.5) | 23.98 | 117.47 | 141.45 |
| 49ers vs. Chargers: O/U 50.5 | 4.11 | 449.50 | 453.61 |