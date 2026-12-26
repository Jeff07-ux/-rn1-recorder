# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 239 (206.4 h of data).
- **Reward:** $2,713.43 (pessimistic $1,283.35, optimistic $3,508.55).
- **Fill PnL** (marked to mid): $-1,426.07 on 3,933 fills, $74,866 traded.
- **Net:** $1,287.36, pessimistic $-142.73. That is about $150 per day (pessimistic $-17).
- **Hours with a positive net:** 140 of 239.

- **Open inventory now:** $5,288.08 across 133 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $970.11, pessimistic $-459.98. Inventory at liquidation $4,970.83 against $5,288.08 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +25.75% (pessimistic -2.85%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $95.40 (pessimistic $44.46, optimistic $124.90).
- **Fill PnL** (marked to mid): $51.30 on 251 fills, $5,619 traded.
- **Net:** $146.70, pessimistic $95.76. That is about $166 per day (pessimistic $108).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/23 | 11 | 13 | 6.13 | -40.06 | -33.93 | -37.41 | -1.41 | 5,505 |
| 20261225/00 | 10 | 6 | 6.78 | 7.63 | 14.41 | 10.58 | -2.31 | 5,555 |
| 20261225/01 | 9 | 2 | 4.47 | -1.65 | 2.81 | 0.47 | +1.50 | 5,563 |
| 20261225/02 | 11 | 3 | 4.84 | -25.85 | -21.01 | -23.60 | -5.25 | 5,500 |
| 20261225/03 | 10 | 0 | 0.70 | -1.38 | -0.68 | -1.11 | +nan | 5,499 |
| 20261225/03 | 10 | 0 | 2.17 | -3.27 | -1.10 | -2.40 | +nan | 5,495 |
| 20261225/04 | 11 | 10 | 4.28 | 0.07 | 4.35 | 1.54 | -0.63 | 5,221 |
| 20261225/05 | 10 | 0 | 4.21 | -16.49 | -12.28 | -14.92 | +nan | 5,205 |
| 20261225/06 | 12 | 7 | 6.24 | -60.07 | -53.83 | -57.56 | -2.47 | 5,130 |
| 20261225/07 | 12 | 12 | 7.10 | 36.87 | 43.97 | 41.57 | -1.49 | 4,959 |
| 20261225/08 | 10 | 2 | 6.04 | -16.60 | -10.55 | -13.48 | +1.50 | 4,959 |
| 20261225/08 | 11 | 0 | 3.01 | 10.56 | 13.57 | 12.11 | +nan | 4,969 |
| 20261225/09 | 10 | 9 | 5.33 | -11.71 | -6.38 | -9.62 | -0.08 | 4,977 |
| 20261225/10 | 12 | 6 | 8.96 | 2.37 | 11.34 | 7.61 | -2.00 | 5,055 |
| 20261225/11 | 11 | 5 | 8.17 | -10.43 | -2.26 | -5.05 | +0.66 | 5,007 |
| 20261225/12 | 11 | 5 | 8.05 | 18.04 | 26.09 | 22.59 | -0.00 | 4,998 |
| 20261225/13 | 11 | 1 | 4.32 | 5.05 | 9.37 | 6.84 | +1.00 | 4,935 |
| 20261225/17 | 9 | 2 | 1.47 | 1.04 | 2.51 | 1.66 | +1.50 | 5,014 |
| 20261225/18 | 9 | 10 | 2.28 | 25.01 | 27.29 | 26.21 | +1.45 | 4,966 |
| 20261225/19 | 10 | 3 | 1.67 | -15.88 | -14.21 | -15.01 | -1.16 | 4,957 |
| 20261225/20 | 11 | 1 | 1.03 | -11.20 | -10.17 | -10.80 | +1.00 | 4,979 |
| 20261225/21 | 11 | 11 | 1.91 | -44.32 | -42.41 | -43.29 | -6.30 | 5,120 |
| 20261225/22 | 11 | 4 | 3.98 | -6.62 | -2.64 | -4.48 | -2.00 | 5,187 |
| 20261225/22 | 10 | 0 | 0.28 | 6.02 | 6.30 | 6.12 | +nan | 5,193 |
| 20261225/23 | 10 | 8 | 2.46 | 27.62 | 30.07 | 28.96 | +0.22 | 5,054 |
| 20261226/00 | 10 | 10 | 2.61 | 8.06 | 10.68 | 9.52 | -2.51 | 4,993 |
| 20261226/01 | 11 | 5 | 3.03 | 5.55 | 8.58 | 7.34 | -0.67 | 5,024 |
| 20261226/02 | 12 | 12 | 3.47 | -11.55 | -8.08 | -9.68 | +0.46 | 4,893 |
| 20261226/03 | 12 | 6 | 2.54 | 3.44 | 5.98 | 4.62 | +1.32 | 4,872 |
| 20261226/04 | 14 | 1 | 1.64 | -6.46 | -4.82 | -5.77 | -2.50 | 4,863 |
| 20261226/04 | 14 | 4 | 3.08 | -16.74 | -13.66 | -15.40 | -2.06 | 4,807 |
| 20261226/05 | 14 | 10 | 5.36 | 4.12 | 9.48 | 6.50 | +0.41 | 4,706 |
| 20261226/06 | 14 | 8 | 6.09 | 6.06 | 12.15 | 8.56 | +0.69 | 4,880 |
| 20261226/07 | 12 | 33 | 6.84 | 21.60 | 28.44 | 24.29 | -1.50 | 4,758 |
| 20261226/08 | 13 | 5 | 6.86 | -24.05 | -17.19 | -20.34 | -2.81 | 4,801 |
| 20261226/09 | 11 | 6 | 5.06 | -1.03 | 4.03 | 1.49 | -1.61 | 4,814 |
| 20261226/09 | 12 | 1 | 1.14 | 3.06 | 4.20 | 3.54 | +1.50 | 4,814 |
| 20261226/10 | 13 | 13 | 5.47 | 0.27 | 5.74 | 2.60 | -4.00 | 5,005 |
| 20261226/11 | 12 | 7 | 3.77 | -6.74 | -2.97 | -5.39 | +0.01 | 5,110 |
| 20261226/12 | 12 | 14 | 3.80 | -22.07 | -18.27 | -20.42 | -0.55 | 5,221 |
| 20261226/13 | 11 | 12 | 3.40 | 3.36 | 6.76 | 4.86 | -0.13 | 5,123 |
| 20261226/14 | 11 | 22 | 5.18 | 6.96 | 12.13 | 9.75 | +0.66 | 4,771 |
| 20261226/15 | 11 | 0 | 0.65 | 22.06 | 22.72 | 22.37 | +nan | 4,794 |
| 20261226/15 | 13 | 7 | 4.63 | 12.63 | 17.25 | 14.79 | -2.12 | 4,819 |
| 20261226/16 | 13 | 18 | 4.05 | -7.76 | -3.71 | -6.08 | -1.84 | 5,087 |
| 20261226/17 | 12 | 11 | 5.87 | 12.61 | 18.48 | 15.25 | +0.17 | 5,272 |
| 20261226/18 | 12 | 16 | 3.41 | -9.64 | -6.22 | -8.37 | -0.89 | 5,349 |
| 20261226/19 | 13 | 22 | 5.01 | 19.93 | 24.94 | 22.76 | +0.67 | 5,288 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 100.42 | -219.90 | -119.48 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 69.05 | -187.99 | -118.93 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 51.51 | -161.57 | -110.06 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 54.86 | -161.98 | -107.12 |
| Will "Avengers: Doomsday" score at least 40 on the Rotten Tomatoes Tomatometer? | 32.35 | -132.98 | -100.63 |
| Will the highest temperature in Tel Aviv be 21°C on December 21? | 2.96 | -102.65 | -99.70 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 108.13 | -179.53 | -71.40 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 24.93 | -89.50 | -64.57 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.93 | 90.87 | 95.80 |
| Will 4 Jensen Huang affairs be reported by December 31? | 32.56 | 65.96 | 98.52 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 173.61 | -74.74 | 98.87 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 21.34 | 92.49 | 113.83 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 6.00 | 123.29 | 129.30 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 112.18 | 71.18 | 183.36 |
| Will Spider-Man die in Avengers: Doomsday? | 100.12 | 86.81 | 186.94 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 239.23 | -11.30 | 227.94 |