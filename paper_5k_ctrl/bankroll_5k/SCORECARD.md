# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 265 (228.5 h of data).
- **Reward:** $1,899.34 (pessimistic $828.81, optimistic $2,536.14).
- **Fill PnL** (marked to mid): $-528.42 on 4,217 fills, $70,215 traded.
- **Net:** $1,370.91, pessimistic $300.38. That is about $144 per day (pessimistic $32).
- **Hours with a positive net:** 173 of 265.

- **Open inventory now:** $4,776.31 across 191 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1,027.82, pessimistic $-42.71. Inventory at liquidation $4,433.22 against $4,776.31 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +27.42% (pessimistic +6.01%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $25.17 (pessimistic $9.47, optimistic $37.78).
- **Fill PnL** (marked to mid): $21.45 on 96 fills, $2,418 traded.
- **Net:** $46.61, pessimistic $30.92. That is about $53 per day (pessimistic $35).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/10 | 15 | 3 | 2.96 | 4.92 | 7.88 | 5.93 | +4.82 | 4,679 |
| 20261229/11 | 13 | 1 | 0.85 | 1.75 | 2.60 | 1.92 | -0.00 | 4,652 |
| 20261229/18 | 9 | 7 | 2.02 | -11.02 | -9.00 | -10.10 | +0.35 | 4,629 |
| 20261229/19 | 9 | 3 | 1.28 | -8.90 | -7.63 | -8.45 | -1.31 | 4,728 |
| 20261229/20 | 11 | 11 | 2.05 | 0.08 | 2.13 | 0.81 | -5.08 | 4,744 |
| 20261229/21 | 12 | 2 | 1.67 | -1.74 | -0.06 | -1.06 | +1.40 | 4,727 |
| 20261229/22 | 12 | 0 | 1.02 | 1.91 | 2.93 | 2.28 | +nan | 4,729 |
| 20261229/23 | 12 | 3 | 0.68 | -7.72 | -7.04 | -7.51 | +0.00 | 4,741 |
| 20261229/23 | 10 | 2 | 0.96 | 4.08 | 5.05 | 4.44 | +0.75 | 4,736 |
| 20261230/00 | 11 | 2 | 2.32 | -0.31 | 2.01 | 0.50 | +0.77 | 4,736 |
| 20261230/01 | 11 | 3 | 1.08 | 0.68 | 1.76 | 1.03 | +0.03 | 4,660 |
| 20261230/02 | 15 | 0 | 1.16 | -9.56 | -8.40 | -9.20 | +nan | 4,651 |
| 20261230/03 | 17 | 1 | 2.04 | -0.55 | 1.49 | 0.30 | +1.00 | 4,609 |
| 20261230/04 | 17 | 1 | 1.92 | -0.10 | 1.82 | 0.64 | -0.50 | 4,635 |
| 20261230/04 | 16 | 0 | 0.04 | 0.00 | 0.04 | 0.01 | +nan | 4,635 |
| 20261230/05 | 18 | 12 | 1.85 | 25.24 | 27.09 | 25.87 | -1.04 | 4,655 |
| 20261230/06 | 19 | 3 | 1.71 | -11.10 | -9.40 | -10.48 | +1.11 | 4,644 |
| 20261230/07 | 18 | 9 | 1.31 | 3.10 | 4.40 | 3.67 | +1.07 | 4,712 |
| 20261230/08 | 17 | 5 | 0.56 | 7.40 | 7.96 | 7.59 | -0.41 | 4,741 |
| 20261230/09 | 15 | 0 | 0.77 | -1.07 | -0.30 | -0.84 | +nan | 4,740 |
| 20261230/10 | 14 | 0 | 0.27 | -0.42 | -0.15 | -0.34 | +nan | 4,739 |
| 20261230/10 | 16 | 0 | 0.30 | -0.06 | 0.25 | 0.03 | +nan | 4,739 |
| 20261230/11 | 17 | 2 | 1.23 | 1.19 | 2.41 | 1.71 | +0.65 | 4,695 |
| 20261230/12 | 15 | 6 | 1.45 | -0.96 | 0.49 | -0.49 | +0.51 | 4,648 |
| 20261230/13 | 14 | 0 | 0.87 | -1.00 | -0.13 | -0.69 | +nan | 4,647 |
| 20261230/14 | 18 | 0 | 0.99 | 0.37 | 1.36 | 0.73 | +nan | 4,647 |
| 20261230/15 | 11 | 2 | 1.29 | 19.86 | 21.15 | 20.38 | +1.22 | 4,667 |
| 20261230/15 | 12 | 0 | 0.44 | 0.00 | 0.44 | 0.14 | +nan | 4,667 |
| 20261230/16 | 12 | 2 | 2.44 | -6.02 | -3.58 | -5.08 | -0.07 | 4,711 |
| 20261230/17 | 8 | 3 | 0.63 | -0.58 | 0.05 | -0.37 | +0.29 | 4,820 |
| 20261230/18 | 8 | 4 | 0.43 | 0.31 | 0.74 | 0.46 | -0.24 | 4,774 |
| 20261230/19 | 10 | 0 | 0.56 | 12.50 | 13.06 | 12.73 | +nan | 4,786 |
| 20261230/20 | 9 | 7 | 0.76 | -1.79 | -1.02 | -1.46 | -0.07 | 4,786 |
| 20261230/21 | 11 | 2 | 0.37 | 1.31 | 1.68 | 1.48 | -0.75 | 4,791 |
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
| Will the highest temperature in London be 9°C on December 21? | 7.90 | 59.35 | 67.26 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.15 |
| Will "Ultimate Christmas - Bing Crosby" be the Billboard 200 #1 album for the we | 11.37 | 58.79 | 70.16 |
| Will the Ornn RTX 6000 Index be between $1.25 and $1.50 on December 31, 2026? | 10.46 | 60.04 | 70.50 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.43 | 107.39 | 111.82 |
| Will Paul vs. Doumbe go the distance? | 8.97 | 103.48 | 112.45 |
| Will Doumbe win by KO/TKO/DQ? | 15.82 | 131.92 | 147.75 |