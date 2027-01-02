# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 299 (257.3 h of data).
- **Reward:** $1,989.56 (pessimistic $861.81, optimistic $2,666.33).
- **Fill PnL** (marked to mid): $-665.94 on 4,506 fills, $76,966 traded.
- **Net:** $1,323.62, pessimistic $195.87. That is about $123 per day (pessimistic $18).
- **Hours with a positive net:** 191 of 299.

- **Open inventory now:** $4,540.73 across 198 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1,008.41, pessimistic $-119.34. Inventory at liquidation $4,225.52 against $4,540.73 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +26.47% (pessimistic +3.92%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 17 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.8 h of data).
- **Reward:** $76.36 (pessimistic $27.58, optimistic $111.83).
- **Fill PnL** (marked to mid): $-107.93 on 257 fills, $6,195 traded.
- **Net:** $-31.57, pessimistic $-80.34. That is about $-38 per day (pessimistic $-97).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/00 | 15 | 0 | 0.83 | -8.55 | -7.72 | -8.24 | +nan | 4,782 |
| 20261231/01 | 14 | 4 | 0.46 | 30.74 | 31.20 | 30.90 | -1.10 | 4,772 |
| 20261231/02 | 16 | 4 | 0.94 | -11.07 | -10.13 | -10.71 | +1.05 | 4,764 |
| 20261231/03 | 14 | 10 | 0.95 | -7.20 | -6.24 | -6.84 | -1.54 | 4,808 |
| 20261231/04 | 15 | 3 | 1.25 | 10.23 | 11.48 | 10.65 | +1.40 | 4,792 |
| 20261231/05 | 14 | 2 | 0.48 | -4.25 | -3.77 | -4.07 | +0.98 | 4,858 |
| 20261231/05 | 13 | 2 | 0.29 | -5.14 | -4.85 | -5.04 | +1.54 | 4,835 |
| 20261231/06 | 15 | 9 | 2.21 | -3.66 | -1.45 | -2.84 | -0.42 | 4,795 |
| 20261231/07 | 15 | 11 | 2.03 | -10.60 | -8.57 | -9.79 | +0.48 | 4,792 |
| 20261231/08 | 16 | 10 | 1.89 | 7.33 | 9.23 | 8.01 | +0.15 | 4,811 |
| 20261231/09 | 18 | 7 | 1.61 | 21.96 | 23.57 | 22.59 | -0.40 | 4,865 |
| 20261231/10 | 16 | 7 | 0.87 | -16.53 | -15.66 | -16.18 | -0.05 | 4,795 |
| 20261231/11 | 15 | 1 | 1.29 | -2.43 | -1.14 | -1.96 | -2.00 | 4,847 |
| 20261231/12 | 15 | 6 | 1.28 | -4.36 | -3.07 | -3.87 | +0.12 | 4,776 |
| 20261231/13 | 16 | 4 | 1.34 | -15.82 | -14.48 | -15.32 | -0.86 | 4,765 |
| 20261231/14 | 13 | 0 | 0.55 | -1.94 | -1.39 | -1.77 | +nan | 4,763 |
| 20261231/15 | 17 | 1 | 0.71 | -8.26 | -7.54 | -8.03 | +1.00 | 4,765 |
| 20261231/16 | 15 | 0 | 0.42 | -17.46 | -17.04 | -17.33 | +nan | 4,748 |
| 20261231/16 | 16 | 2 | 0.78 | -0.63 | 0.15 | -0.35 | +0.84 | 4,777 |
| 20261231/17 | 18 | 5 | 1.91 | 19.38 | 21.29 | 20.17 | +0.21 | 4,761 |
| 20261231/18 | 18 | 6 | 1.62 | 1.10 | 2.72 | 1.85 | -1.45 | 4,741 |
| 20261231/19 | 15 | 4 | 1.65 | 2.03 | 3.69 | 2.62 | -2.57 | 4,746 |
| 20261231/20 | 18 | 6 | 3.00 | 36.29 | 39.29 | 37.38 | -0.51 | 4,770 |
| 20261231/21 | 17 | 4 | 1.88 | -44.27 | -42.39 | -43.39 | +0.06 | 4,730 |
| 20261231/21 | 16 | 1 | 0.26 | 0.27 | 0.53 | 0.38 | +2.00 | 4,740 |
| 20261231/22 | 19 | 11 | 3.88 | 11.87 | 15.75 | 13.23 | -1.56 | 4,785 |
| 20261231/23 | 20 | 25 | 8.50 | -40.61 | -32.11 | -37.62 | +1.50 | 4,741 |
| 20270101/00 | 19 | 21 | 4.19 | -6.77 | -2.57 | -5.16 | +0.28 | 4,711 |
| 20270101/01 | 18 | 3 | 2.10 | 2.08 | 4.18 | 2.81 | -1.07 | 4,728 |
| 20270101/02 | 21 | 2 | 1.64 | -29.56 | -27.92 | -28.94 | -0.03 | 4,716 |
| 20270101/03 | 18 | 0 | 0.70 | 0.09 | 0.79 | 0.36 | +nan | 4,716 |
| 20270101/09 | 17 | 1 | 0.10 | -20.95 | -20.85 | -20.91 | -0.50 | 4,687 |
| 20270101/10 | 18 | 16 | 4.14 | 10.18 | 14.32 | 11.63 | +0.32 | 4,679 |
| 20270101/11 | 17 | 3 | 2.23 | -4.80 | -2.57 | -4.20 | +0.80 | 4,670 |
| 20270101/12 | 18 | 1 | 1.04 | 0.94 | 1.98 | 1.29 | +0.75 | 4,671 |
| 20270101/13 | 20 | 4 | 4.49 | -8.90 | -4.41 | -7.16 | -2.80 | 4,697 |
| 20270101/14 | 21 | 10 | 3.89 | 0.57 | 4.46 | 2.08 | -1.11 | 4,724 |
| 20270101/15 | 16 | 1 | 0.72 | 2.37 | 3.09 | 2.63 | +0.75 | 4,724 |
| 20270101/15 | 19 | 3 | 2.05 | 4.91 | 6.96 | 5.64 | +0.50 | 4,713 |
| 20270101/16 | 20 | 9 | 3.12 | -2.75 | 0.37 | -1.56 | -1.41 | 4,694 |
| 20270101/17 | 18 | 10 | 1.73 | -9.70 | -7.97 | -9.06 | +1.07 | 4,686 |
| 20270101/18 | 19 | 19 | 6.61 | -6.69 | -0.08 | -4.16 | +0.02 | 4,688 |
| 20270101/19 | 17 | 9 | 2.75 | -5.02 | -2.27 | -4.05 | +0.66 | 4,683 |
| 20270101/20 | 18 | 15 | 4.29 | -13.85 | -9.56 | -12.39 | -0.17 | 4,809 |
| 20270101/20 | 18 | 12 | 1.75 | 0.46 | 2.21 | 1.03 | +0.60 | 4,686 |
| 20270101/21 | 19 | 57 | 8.28 | 16.14 | 24.42 | 19.22 | -0.42 | 4,718 |
| 20270101/22 | 20 | 17 | 3.90 | 2.84 | 6.74 | 4.07 | -0.53 | 4,620 |
| 20270101/23 | 17 | 7 | 4.00 | -11.04 | -7.05 | -9.50 | -3.89 | 4,541 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 82.44 | -183.76 | -101.32 |
| Will Variational launch a token by December 31, 2026? | 12.97 | -102.59 | -89.62 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.98 | -95.13 | -79.16 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.81 | -69.58 | -67.77 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.53 | -72.04 | -50.52 |
| Will "Avengers: Doomsday" gross at least $140M on its 2nd weekend? | 17.08 | -65.12 | -48.05 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will Spider-Man die in Avengers: Doomsday? | 12.20 | 51.28 | 63.48 |
| Will the highest temperature in London be 9°C on December 21? | 7.90 | 59.35 | 67.26 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.15 |
| Will "Ultimate Christmas - Bing Crosby" be the Billboard 200 #1 album for the we | 11.37 | 58.79 | 70.16 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.43 | 107.39 | 111.82 |
| Will Paul vs. Doumbe go the distance? | 8.97 | 103.48 | 112.45 |
| Will Doumbe win by KO/TKO/DQ? | 15.82 | 131.92 | 147.75 |