# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 299 (257.3 h of data).
- **Reward:** $2,023.96 (pessimistic $874.89, optimistic $2,749.27).
- **Fill PnL** (marked to mid): $-1,050.51 on 4,509 fills, $78,407 traded.
- **Net:** $973.46, pessimistic $-175.61. That is about $91 per day (pessimistic $-16).
- **Hours with a positive net:** 180 of 299.

- **Open inventory now:** $4,747.22 across 205 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $637.48, pessimistic $-511.59. Inventory at liquidation $4,411.24 against $4,747.22 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +19.47% (pessimistic -3.51%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.8 h of data).
- **Reward:** $111.08 (pessimistic $40.73, optimistic $162.69).
- **Fill PnL** (marked to mid): $-196.71 on 369 fills, $9,219 traded.
- **Net:** $-85.63, pessimistic $-155.98. That is about $-104 per day (pessimistic $-189).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/00 | 17 | 2 | 1.64 | 1.73 | 3.37 | 2.27 | -0.25 | 4,730 |
| 20261231/01 | 16 | 6 | 1.07 | 34.98 | 36.04 | 35.34 | -2.23 | 4,735 |
| 20261231/02 | 18 | 4 | 1.38 | -20.13 | -18.75 | -19.58 | +0.09 | 4,750 |
| 20261231/03 | 15 | 10 | 1.61 | 0.13 | 1.74 | 0.72 | +0.47 | 4,745 |
| 20261231/04 | 17 | 8 | 5.86 | 9.69 | 15.54 | 11.88 | +0.48 | 4,715 |
| 20261231/05 | 15 | 17 | 2.86 | 4.97 | 7.83 | 6.04 | +0.40 | 4,793 |
| 20261231/05 | 16 | 8 | 4.10 | -3.16 | 0.94 | -1.62 | +1.02 | 4,852 |
| 20261231/06 | 18 | 13 | 3.92 | 3.11 | 7.03 | 4.48 | -0.39 | 4,779 |
| 20261231/07 | 17 | 10 | 3.29 | -28.21 | -24.91 | -27.02 | +0.05 | 4,756 |
| 20261231/08 | 18 | 10 | 2.56 | -6.16 | -3.60 | -5.20 | -0.04 | 4,769 |
| 20261231/09 | 20 | 13 | 3.36 | 10.40 | 13.76 | 11.56 | -0.52 | 4,781 |
| 20261231/10 | 19 | 5 | 1.08 | -2.71 | -1.64 | -2.32 | -0.13 | 4,749 |
| 20261231/11 | 18 | 0 | 1.52 | -0.46 | 1.07 | 0.04 | +nan | 4,749 |
| 20261231/12 | 18 | 6 | 1.77 | -9.98 | -8.21 | -9.42 | +0.17 | 4,734 |
| 20261231/13 | 19 | 8 | 2.20 | -18.81 | -16.61 | -18.06 | +0.17 | 4,759 |
| 20261231/14 | 16 | 0 | 1.27 | 0.63 | 1.90 | 0.99 | +nan | 4,760 |
| 20261231/15 | 20 | 1 | 1.36 | -6.59 | -5.23 | -6.23 | +1.00 | 4,733 |
| 20261231/16 | 18 | 0 | 0.80 | -18.21 | -17.41 | -18.01 | +nan | 4,714 |
| 20261231/16 | 19 | 1 | 1.17 | -1.74 | -0.57 | -1.37 | +0.50 | 4,733 |
| 20261231/17 | 21 | 3 | 1.95 | 17.87 | 19.82 | 18.58 | +1.16 | 4,730 |
| 20261231/18 | 21 | 7 | 2.68 | -14.66 | -11.98 | -13.49 | -0.62 | 4,739 |
| 20261231/19 | 18 | 9 | 1.82 | 0.21 | 2.03 | 0.89 | +0.05 | 4,731 |
| 20261231/20 | 20 | 7 | 3.59 | 33.14 | 36.73 | 34.52 | +2.19 | 4,776 |
| 20261231/21 | 18 | 2 | 2.31 | -36.30 | -34.00 | -35.28 | +2.00 | 4,750 |
| 20261231/21 | 17 | 1 | 0.31 | -0.68 | -0.37 | -0.56 | +2.00 | 4,759 |
| 20261231/22 | 20 | 4 | 2.21 | 14.84 | 17.06 | 15.62 | +1.04 | 4,827 |
| 20261231/23 | 21 | 42 | 7.66 | -48.77 | -41.11 | -46.18 | +1.31 | 4,794 |
| 20270101/00 | 20 | 16 | 5.52 | -4.57 | 0.95 | -2.46 | -0.29 | 4,777 |
| 20270101/01 | 19 | 7 | 2.25 | 6.15 | 8.39 | 6.92 | +0.21 | 4,748 |
| 20270101/02 | 22 | 15 | 1.31 | -45.28 | -43.97 | -44.81 | -1.26 | 4,699 |
| 20270101/03 | 20 | 3 | 1.10 | 0.88 | 1.98 | 1.29 | -2.50 | 4,700 |
| 20270101/09 | 19 | 1 | 0.28 | -23.38 | -23.10 | -23.28 | -0.50 | 4,668 |
| 20270101/10 | 19 | 13 | 4.06 | 2.89 | 6.94 | 4.24 | -0.09 | 4,742 |
| 20270101/11 | 18 | 4 | 2.25 | -10.86 | -8.61 | -10.14 | +0.82 | 4,756 |
| 20270101/12 | 20 | 2 | 1.02 | -4.70 | -3.69 | -4.38 | +1.12 | 4,663 |
| 20270101/13 | 22 | 5 | 3.51 | -11.31 | -7.81 | -10.04 | -2.75 | 4,681 |
| 20270101/14 | 21 | 10 | 4.11 | -9.49 | -5.38 | -8.05 | -0.42 | 4,722 |
| 20270101/15 | 17 | 1 | 0.77 | 3.08 | 3.85 | 3.35 | +0.75 | 4,651 |
| 20270101/15 | 20 | 5 | 3.54 | 4.72 | 8.26 | 6.07 | +0.31 | 4,644 |
| 20270101/16 | 22 | 23 | 11.33 | -6.75 | 4.58 | -2.54 | +0.22 | 4,671 |
| 20270101/17 | 18 | 17 | 7.31 | 16.16 | 23.47 | 18.79 | +0.76 | 4,641 |
| 20270101/18 | 20 | 34 | 12.00 | 7.26 | 19.26 | 12.03 | +0.06 | 4,629 |
| 20270101/19 | 19 | 17 | 5.31 | -9.04 | -3.73 | -7.08 | +0.50 | 4,684 |
| 20270101/20 | 19 | 16 | 3.72 | -3.75 | -0.03 | -2.46 | +0.95 | 4,757 |
| 20270101/20 | 20 | 16 | 2.26 | -8.54 | -6.28 | -7.75 | +0.38 | 4,606 |
| 20270101/21 | 20 | 52 | 11.15 | 25.86 | 37.02 | 30.31 | -1.61 | 4,624 |
| 20270101/22 | 20 | 49 | 9.32 | -72.20 | -62.88 | -69.00 | -1.03 | 4,702 |
| 20270101/23 | 15 | 16 | 8.79 | -19.22 | -10.43 | -15.87 | -2.01 | 4,747 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.07 | -117.05 | -101.98 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.74 | -69.58 | -67.84 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 97.78 | -165.02 | -67.25 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.29 | -74.98 | -53.69 |
| Will "Emily in Paris: Season 6" be the top US Netflix show this week? | 3.64 | -53.91 | -50.27 |
| Will the Ornn RTX 6000 Index be between $1.25 and $1.50 on December 31, 2026? | 13.50 | -60.83 | -47.33 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.38 | -49.54 | -46.16 |
| Will the highest temperature in London be 9°C on December 21? | 7.41 | 56.17 | 63.59 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.95 | 68.16 | 70.12 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 21.59 | 63.73 | 85.32 |
| Will Spider-Man die in Avengers: Doomsday? | 11.80 | 74.07 | 85.87 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.32 | 104.65 | 108.97 |
| Will Doumbe win by KO/TKO/DQ? | 14.98 | 122.36 | 137.34 |