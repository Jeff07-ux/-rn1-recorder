# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 283 (244.3 h of data).
- **Reward:** $2,799.75 (pessimistic $1,318.81, optimistic $3,624.61).
- **Fill PnL** (marked to mid): $-1,402.88 on 4,304 fills, $83,817 traded.
- **Net:** $1,396.87, pessimistic $-84.08. That is about $137 per day (pessimistic $-8).
- **Hours with a positive net:** 169 of 283.

- **Open inventory now:** $4,783.52 across 135 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1,049.26, pessimistic $-431.69. Inventory at liquidation $4,435.91 against $4,783.52 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +27.94% (pessimistic -1.68%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $51.53 (pessimistic $21.34, optimistic $68.46).
- **Fill PnL** (marked to mid): $-91.45 on 237 fills, $5,759 traded.
- **Net:** $-39.92, pessimistic $-70.11. That is about $-46 per day (pessimistic $-81).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/16 | 13 | 18 | 4.05 | -7.76 | -3.71 | -6.08 | -1.84 | 5,087 |
| 20261226/17 | 12 | 11 | 5.87 | 12.61 | 18.48 | 15.25 | +0.17 | 5,272 |
| 20261226/18 | 12 | 16 | 3.41 | -9.64 | -6.22 | -8.37 | -0.89 | 5,349 |
| 20261226/19 | 13 | 22 | 5.01 | 19.93 | 24.94 | 22.76 | +0.67 | 5,288 |
| 20261226/20 | 13 | 4 | 2.56 | -2.50 | 0.06 | -1.67 | +0.17 | 5,421 |
| 20261226/23 | 13 | 2 | 1.40 | 20.47 | 21.87 | 21.01 | -0.00 | 5,344 |
| 20261227/00 | 12 | 0 | 1.64 | 22.44 | 24.08 | 23.07 | +nan | 5,367 |
| 20261227/01 | 12 | 0 | 1.83 | 4.77 | 6.60 | 5.46 | +nan | 5,372 |
| 20261227/02 | 13 | 2 | 2.36 | 12.80 | 15.16 | 14.02 | +1.00 | 5,325 |
| 20261227/03 | 13 | 5 | 1.77 | -33.83 | -32.06 | -33.15 | -1.68 | 5,397 |
| 20261227/04 | 13 | 13 | 1.04 | -16.80 | -15.76 | -16.40 | -0.81 | 5,455 |
| 20261227/04 | 12 | 3 | 0.70 | 4.52 | 5.22 | 4.78 | -1.50 | 5,439 |
| 20261227/05 | 14 | 13 | 1.76 | 32.75 | 34.51 | 33.46 | -0.03 | 5,408 |
| 20261227/06 | 14 | 3 | 1.73 | -13.86 | -12.13 | -13.17 | -5.99 | 5,414 |
| 20261227/07 | 12 | 3 | 1.23 | 3.74 | 4.97 | 4.22 | -2.36 | 5,534 |
| 20261227/08 | 13 | 4 | 1.35 | 16.21 | 17.57 | 16.74 | -4.48 | 5,551 |
| 20261227/09 | 12 | 3 | 2.52 | -16.20 | -13.68 | -14.99 | -2.00 | 5,580 |
| 20261227/09 | 10 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 5,580 |
| 20261227/10 | 14 | 6 | 1.80 | 47.25 | 49.05 | 48.07 | -0.21 | 5,459 |
| 20261227/11 | 13 | 10 | 2.37 | -7.40 | -5.03 | -6.46 | +0.15 | 5,422 |
| 20261227/12 | 13 | 26 | 2.11 | -3.73 | -1.63 | -2.81 | +1.01 | 5,564 |
| 20261227/13 | 13 | 8 | 2.21 | 10.90 | 13.11 | 11.68 | -1.30 | 5,511 |
| 20261227/14 | 14 | 10 | 3.08 | 14.02 | 17.09 | 15.30 | +0.70 | 5,520 |
| 20261227/15 | 12 | 19 | 1.30 | 19.08 | 20.38 | 19.62 | -0.31 | 5,466 |
| 20261227/15 | 12 | 4 | 1.72 | -11.72 | -9.99 | -11.06 | -2.10 | 5,450 |
| 20261227/16 | 13 | 3 | 2.04 | 18.23 | 20.27 | 19.05 | +0.99 | 5,490 |
| 20261227/17 | 13 | 10 | 2.58 | 12.99 | 15.57 | 14.02 | +0.93 | 5,555 |
| 20261227/18 | 13 | 24 | 4.07 | -80.65 | -76.59 | -78.83 | -0.30 | 5,754 |
| 20261227/19 | 12 | 53 | 5.15 | -82.06 | -76.92 | -79.46 | -3.55 | 5,444 |
| 20261227/20 | 13 | 15 | 2.71 | 43.31 | 46.03 | 44.38 | -1.97 | 5,557 |
| 20261227/20 | 12 | 2 | 0.63 | 10.02 | 10.65 | 10.27 | +0.79 | 5,580 |
| 20261227/21 | 12 | 20 | 2.78 | 72.64 | 75.43 | 73.76 | -1.04 | 5,384 |
| 20261227/22 | 12 | 29 | 3.27 | -1.63 | 1.64 | -0.24 | -0.24 | 5,368 |
| 20261227/23 | 11 | 13 | 2.09 | 10.96 | 13.05 | 11.79 | -1.06 | 5,338 |
| 20261228/00 | 11 | 13 | 1.67 | 12.36 | 14.04 | 12.97 | -0.05 | 5,400 |
| 20261228/01 | 12 | 6 | 2.61 | -8.62 | -6.01 | -7.58 | +1.27 | 5,407 |
| 20261228/02 | 11 | 2 | 0.57 | 3.36 | 3.93 | 3.60 | +1.74 | 5,350 |
| 20261228/08 | 11 | 3 | 2.49 | -37.04 | -34.55 | -36.10 | +0.29 | 5,340 |
| 20261228/09 | 10 | 7 | 1.55 | -44.79 | -43.24 | -44.25 | -2.18 | 5,377 |
| 20261228/10 | 10 | 5 | 1.36 | -18.88 | -17.52 | -18.42 | -0.55 | 5,214 |
| 20261228/11 | 9 | 0 | 0.81 | -2.22 | -1.41 | -1.89 | +nan | 5,211 |
| 20261228/12 | 8 | 1 | 0.49 | 0.16 | 0.65 | 0.32 | +1.50 | 5,204 |
| 20261228/13 | 8 | 6 | 0.67 | 28.83 | 29.50 | 29.10 | -3.26 | 5,023 |
| 20261228/13 | 9 | 0 | 0.34 | -0.09 | 0.26 | 0.05 | +nan | 5,023 |
| 20261228/14 | 10 | 4 | 1.48 | 0.45 | 1.93 | 0.99 | -0.77 | 4,976 |
| 20261228/15 | 10 | 7 | 1.60 | 9.93 | 11.53 | 10.52 | +0.28 | 4,752 |
| 20261228/16 | 11 | 0 | 2.29 | 2.16 | 4.45 | 3.01 | +nan | 4,755 |
| 20261228/17 | 11 | 10 | 6.56 | -29.16 | -22.60 | -26.10 | -3.25 | 4,784 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 100.42 | -234.34 | -133.92 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 69.05 | -187.99 | -118.93 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 51.51 | -161.57 | -110.06 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 54.86 | -161.98 | -107.12 |
| Will "Avengers: Doomsday" score at least 40 on the Rotten Tomatoes Tomatometer? | 32.35 | -132.98 | -100.63 |
| Will the highest temperature in Tel Aviv be 21°C on December 21? | 2.96 | -102.65 | -99.70 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 24.93 | -89.50 | -64.57 |
| Will "Zero A.D." gross at least $4M on its 2nd weekend? | 17.48 | -75.61 | -58.13 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 173.61 | -74.74 | 98.87 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 21.34 | 92.49 | 113.83 |
| Will 4 Jensen Huang affairs be reported by December 31? | 36.20 | 81.60 | 117.81 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 37.38 | 84.97 | 122.35 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 6.00 | 123.29 | 129.30 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 112.18 | 71.18 | 183.36 |
| Will Spider-Man die in Avengers: Doomsday? | 100.12 | 86.81 | 186.94 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 239.23 | -11.30 | 227.94 |