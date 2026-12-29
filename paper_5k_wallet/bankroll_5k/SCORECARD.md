# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 222 (191.0 h of data).
- **Reward:** $1,817.62 (pessimistic $799.14, optimistic $2,455.08).
- **Fill PnL** (marked to mid): $-811.43 on 3,911 fills, $63,409 traded.
- **Net:** $1,006.18, pessimistic $-12.29. That is about $126 per day (pessimistic $-2).
- **Hours with a positive net:** 139 of 222.

- **Open inventory now:** $4,546.83 across 192 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $679.93, pessimistic $-338.54. Inventory at liquidation $4,220.58 against $4,546.83 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +20.12% (pessimistic -0.25%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $118.41 (pessimistic $44.16, optimistic $162.68).
- **Fill PnL** (marked to mid): $-93.05 on 150 fills, $2,753 traded.
- **Net:** $25.36, pessimistic $-48.89. That is about $30 per day (pessimistic $-57).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/15 | 27 | 15 | 6.63 | -27.65 | -21.02 | -25.07 | -0.28 | 4,153 |
| 20261227/16 | 30 | 11 | 7.46 | -3.59 | 3.88 | -0.47 | +0.35 | 4,143 |
| 20261227/17 | 28 | 28 | 14.25 | 32.13 | 46.38 | 38.90 | -0.43 | 4,149 |
| 20261227/18 | 29 | 51 | 8.71 | -67.99 | -59.28 | -64.30 | -0.53 | 4,219 |
| 20261227/19 | 22 | 51 | 3.64 | -13.03 | -9.39 | -11.47 | -3.86 | 4,401 |
| 20261227/20 | 24 | 33 | 4.11 | 4.78 | 8.90 | 6.25 | -1.43 | 4,391 |
| 20261227/20 | 22 | 2 | 1.01 | 1.41 | 2.42 | 1.79 | +0.72 | 4,368 |
| 20261227/21 | 22 | 23 | 6.98 | 43.22 | 50.20 | 46.23 | -2.05 | 4,303 |
| 20261227/22 | 25 | 20 | 4.91 | -6.67 | -1.77 | -4.61 | -0.78 | 4,326 |
| 20261227/23 | 24 | 17 | 4.64 | -0.59 | 4.06 | 1.18 | -0.63 | 4,275 |
| 20261228/00 | 22 | 13 | 3.09 | 3.62 | 6.71 | 4.61 | -0.63 | 4,454 |
| 20261228/01 | 26 | 13 | 4.82 | -2.15 | 2.67 | -0.24 | +0.78 | 4,494 |
| 20261228/02 | 22 | 7 | 1.05 | 5.60 | 6.65 | 5.97 | -0.98 | 4,418 |
| 20261228/08 | 18 | 32 | 6.81 | -45.13 | -38.31 | -42.38 | -1.36 | 4,388 |
| 20261228/09 | 19 | 19 | 6.40 | -13.62 | -7.22 | -10.62 | -0.70 | 4,526 |
| 20261228/10 | 20 | 14 | 3.96 | 6.68 | 10.64 | 8.10 | +0.09 | 4,395 |
| 20261228/11 | 24 | 12 | 10.06 | -15.73 | -5.66 | -11.97 | -1.46 | 4,480 |
| 20261228/12 | 25 | 10 | 7.24 | 23.05 | 30.29 | 25.97 | -0.51 | 4,395 |
| 20261228/13 | 25 | 6 | 2.87 | -11.22 | -8.35 | -10.09 | -2.45 | 4,337 |
| 20261228/13 | 24 | 7 | 1.08 | -1.05 | 0.03 | -0.58 | -0.26 | 4,356 |
| 20261228/14 | 27 | 9 | 2.78 | 5.31 | 8.08 | 6.53 | +0.44 | 4,442 |
| 20261228/15 | 26 | 12 | 2.93 | 23.34 | 26.28 | 24.54 | -2.23 | 4,436 |
| 20261228/16 | 24 | 9 | 2.43 | -28.92 | -26.49 | -27.92 | +0.17 | 4,470 |
| 20261228/17 | 28 | 4 | 4.95 | -1.48 | 3.47 | 0.38 | -1.03 | 4,291 |
| 20261228/18 | 28 | 11 | 7.12 | -11.42 | -4.30 | -9.86 | -4.90 | 4,267 |
| 20261228/19 | 26 | 0 | 1.10 | -2.83 | -1.73 | -2.36 | +nan | 4,264 |
| 20261228/19 | 27 | 13 | 7.95 | 6.37 | 14.32 | 9.91 | -0.89 | 4,351 |
| 20261228/20 | 26 | 15 | 8.64 | 4.19 | 12.84 | 7.75 | -0.78 | 4,438 |
| 20261228/21 | 23 | 9 | 6.72 | -46.12 | -39.40 | -43.50 | -10.69 | 4,364 |
| 20261228/22 | 18 | 7 | 8.34 | -8.02 | 0.31 | -4.44 | -3.26 | 4,429 |
| 20261228/23 | 16 | 5 | 7.89 | 0.35 | 8.23 | 3.57 | -2.00 | 4,447 |
| 20261229/00 | 16 | 7 | 4.04 | -0.23 | 3.81 | 1.20 | +0.53 | 4,508 |
| 20261229/00 | 15 | 3 | 2.45 | 1.38 | 3.83 | 2.37 | -2.77 | 4,529 |
| 20261229/01 | 13 | 9 | 4.08 | 5.96 | 10.04 | 7.55 | -3.87 | 4,513 |
| 20261229/02 | 13 | 2 | 1.84 | -0.72 | 1.12 | -0.03 | -1.50 | 4,518 |
| 20261229/03 | 16 | 2 | 4.42 | -1.77 | 2.65 | -0.16 | -0.00 | 4,502 |
| 20261229/04 | 15 | 19 | 16.38 | 6.90 | 23.28 | 13.19 | -0.06 | 4,597 |
| 20261229/05 | 14 | 10 | 9.96 | -13.13 | -3.16 | -9.43 | +0.14 | 4,698 |
| 20261229/05 | 14 | 0 | 0.31 | 0.09 | 0.40 | 0.22 | +nan | 4,698 |
| 20261229/06 | 17 | 3 | 5.78 | -8.59 | -2.80 | -6.88 | -7.74 | 4,720 |
| 20261229/07 | 16 | 8 | 8.10 | 4.87 | 12.97 | 7.65 | +0.51 | 4,640 |
| 20261229/08 | 15 | 0 | 2.66 | -6.10 | -3.44 | -5.09 | +nan | 4,634 |
| 20261229/09 | 16 | 1 | 1.90 | -4.95 | -3.05 | -4.31 | +1.00 | 4,582 |
| 20261229/10 | 17 | 1 | 2.77 | -0.51 | 2.26 | 0.36 | +6.50 | 4,596 |
| 20261229/11 | 15 | 3 | 1.02 | -2.94 | -1.92 | -2.70 | -0.20 | 4,632 |
| 20261229/18 | 12 | 8 | 1.67 | -5.22 | -3.55 | -4.59 | +0.77 | 4,595 |
| 20261229/19 | 13 | 2 | 1.38 | -7.67 | -6.29 | -7.17 | +0.04 | 4,531 |
| 20261229/20 | 15 | 12 | 1.88 | -2.93 | -1.05 | -2.16 | -4.83 | 4,547 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.07 | -117.05 | -101.98 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.74 | -69.58 | -67.84 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 97.78 | -165.02 | -67.25 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.29 | -74.98 | -53.69 |
| Will "Emily in Paris: Season 6" be the top US Netflix show this week? | 3.64 | -53.91 | -50.27 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.38 | -49.54 | -46.16 |
| Will "Avengers: Doomsday" gross at least $140M on its 2nd weekend? | 15.23 | -60.34 | -45.11 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.95 | 68.16 | 70.12 |
| Will 4 Jensen Huang affairs be reported by December 31? | 22.71 | 49.74 | 72.45 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 21.59 | 63.73 | 85.32 |
| Will Spider-Man die in Avengers: Doomsday? | 11.80 | 74.07 | 85.87 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.32 | 104.65 | 108.97 |
| Will Doumbe win by KO/TKO/DQ? | 14.98 | 122.36 | 137.34 |