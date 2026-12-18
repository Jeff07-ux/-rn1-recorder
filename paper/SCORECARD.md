# Paper trading: rewards bot, all pooled markets (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $688.47 (pessimistic $314.03, optimistic $951.19).
- **Fill PnL** (marked to mid): $-482.52 on 942 fills, $20,842 traded.
- **Net:** $205.95, pessimistic $-168.49. That is about $486 per day (pessimistic $-398).
- **Hours with a positive net:** 8 of 12.

- **Open inventory now:** $9,030.71 across 165 tokens. Its marks are included in the fill PnL.
- **Resting bids:** about $48,200 (100 shares on both sides of every pooled market).

## Last 24 hours replayed
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $688.47 (pessimistic $314.03, optimistic $951.19).
- **Fill PnL** (marked to mid): $-482.52 on 942 fills, $20,842 traded.
- **Net:** $205.95, pessimistic $-168.49. That is about $486 per day (pessimistic $-398).
- **Hours with a positive net:** 8 of 12.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| 49ers vs. Chargers | 4.15 | -164.00 | -159.85 |
| Will Spider-Man die in Avengers: Doomsday? | 7.92 | -77.00 | -69.08 |
| Will 96+ senators vote to override Trump's veto of Epstein Files Transparency Ac | 4.16 | -44.50 | -40.34 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 11.51 | -50.68 | -39.17 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 15.66 | -48.30 | -32.64 |
| Will the average Ornn B200 rental price in March 2027 be above $8.00? | 0.33 | -30.00 | -29.67 |
| Will Anthropic's valuation hit (HIGH) $2.0T by December 31? | 2.13 | -30.02 | -27.89 |
| Will the highest temperature in Houston be between 64-65°F on December 17? | 1.29 | -23.23 | -21.93 |
| Cuban regime falls by June 30, 2027? | 3.20 | 14.05 | 17.25 |
| Will Alice Huang be federally charged by March 31, 2027? | 8.96 | 10.09 | 19.05 |
| Will the highest temperature in Atlanta be between 52-53°F on December 17? | 1.41 | 18.67 | 20.07 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 2.50 | 18.68 | 21.18 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 22.13 | 3.35 | 25.48 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 18.88 | 15.15 | 34.02 |
| 49ers vs. Chargers: O/U 50.5 | 3.58 | 65.00 | 68.58 |
| Spread: 49ers (-9.5) | 12.35 | 68.12 | 80.48 |