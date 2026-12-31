# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 260 (224.4 h of data).
- **Reward:** $1,906.35 (pessimistic $831.16, optimistic $2,570.18).
- **Fill PnL** (marked to mid): $-547.58 on 4,315 fills, $69,783 traded.
- **Net:** $1,358.77, pessimistic $283.58. That is about $145 per day (pessimistic $30).
- **Hours with a positive net:** 171 of 260.

- **Open inventory now:** $4,696.75 across 197 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1,012.34, pessimistic $-62.85. Inventory at liquidation $4,350.32 against $4,696.75 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +27.18% (pessimistic +5.67%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $73.40 (pessimistic $29.76, optimistic $102.88).
- **Fill PnL** (marked to mid): $35.95 on 113 fills, $3,063 traded.
- **Net:** $109.35, pessimistic $65.72. That is about $123 per day (pessimistic $74).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/09 | 12 | 2 | 1.50 | -2.40 | -0.90 | -1.99 | +1.09 | 4,781 |
| 20261229/10 | 14 | 0 | 2.09 | -2.21 | -0.12 | -1.68 | +nan | 4,779 |
| 20261229/11 | 12 | 0 | 0.77 | 4.48 | 5.25 | 4.64 | +nan | 4,783 |
| 20261229/18 | 9 | 7 | 1.12 | 16.64 | 17.76 | 17.00 | +0.35 | 4,758 |
| 20261229/19 | 8 | 1 | 1.03 | -11.65 | -10.62 | -11.33 | -1.50 | 4,702 |
| 20261229/20 | 11 | 6 | 1.40 | -2.51 | -1.11 | -2.02 | -0.47 | 4,699 |
| 20261229/21 | 11 | 2 | 1.04 | -2.26 | -1.23 | -1.89 | +1.40 | 4,681 |
| 20261229/22 | 11 | 0 | 1.42 | 0.90 | 2.32 | 1.43 | +nan | 4,682 |
| 20261229/23 | 12 | 3 | 0.94 | 5.04 | 5.98 | 5.42 | +0.00 | 4,776 |
| 20261229/23 | 9 | 1 | 0.80 | 1.68 | 2.48 | 2.04 | +0.50 | 4,691 |
| 20261230/00 | 11 | 4 | 1.52 | 2.71 | 4.23 | 3.38 | +0.33 | 4,764 |
| 20261230/01 | 11 | 5 | 1.40 | 12.98 | 14.38 | 13.47 | +0.28 | 4,743 |
| 20261230/02 | 14 | 0 | 1.15 | -9.28 | -8.14 | -8.90 | +nan | 4,734 |
| 20261230/03 | 17 | 5 | 2.73 | -1.67 | 1.06 | -0.45 | -1.38 | 4,716 |
| 20261230/04 | 16 | 2 | 1.85 | -7.53 | -5.68 | -6.81 | -0.50 | 4,770 |
| 20261230/04 | 15 | 0 | 0.05 | 0.00 | 0.05 | 0.02 | +nan | 4,770 |
| 20261230/05 | 17 | 10 | 1.42 | 35.03 | 36.44 | 35.54 | -1.10 | 4,799 |
| 20261230/06 | 18 | 4 | 1.68 | -10.78 | -9.10 | -10.15 | +0.92 | 4,839 |
| 20261230/07 | 17 | 11 | 1.69 | 14.48 | 16.17 | 15.21 | +1.40 | 4,719 |
| 20261230/08 | 17 | 3 | 1.33 | -20.55 | -19.22 | -20.08 | -0.37 | 4,697 |
| 20261230/09 | 15 | 0 | 1.17 | -7.28 | -6.11 | -6.93 | +nan | 4,690 |
| 20261230/10 | 14 | 0 | 0.43 | -8.15 | -7.73 | -8.02 | +nan | 4,682 |
| 20261230/10 | 17 | 0 | 0.59 | -0.39 | 0.19 | -0.24 | +nan | 4,681 |
| 20261230/11 | 18 | 2 | 1.04 | -11.82 | -10.78 | -11.43 | +0.65 | 4,664 |
| 20261230/12 | 16 | 4 | 1.38 | 0.26 | 1.64 | 0.75 | +0.41 | 4,547 |
| 20261230/13 | 14 | 0 | 1.56 | -4.87 | -3.30 | -4.27 | +nan | 4,542 |
| 20261230/14 | 19 | 1 | 2.42 | -0.17 | 2.26 | 0.84 | +0.50 | 4,508 |
| 20261230/15 | 12 | 3 | 2.45 | 26.11 | 28.56 | 27.19 | +0.54 | 4,520 |
| 20261230/15 | 13 | 0 | 1.00 | 4.28 | 5.28 | 4.62 | +nan | 4,524 |
| 20261230/16 | 13 | 2 | 4.86 | -4.70 | 0.16 | -2.51 | -0.23 | 4,539 |
| 20261230/17 | 10 | 2 | 1.46 | 1.33 | 2.80 | 1.89 | +1.68 | 4,643 |
| 20261230/18 | 10 | 5 | 3.56 | -1.25 | 2.31 | -0.45 | -0.14 | 4,618 |
| 20261230/19 | 11 | 0 | 1.28 | 11.92 | 13.20 | 12.43 | +nan | 4,630 |
| 20261230/20 | 10 | 7 | 2.41 | -1.14 | 1.27 | 0.01 | -0.03 | 4,612 |
| 20261230/21 | 11 | 2 | 0.73 | 4.14 | 4.87 | 4.48 | -0.75 | 4,619 |
| 20261231/00 | 16 | 0 | 0.93 | -0.37 | 0.56 | -0.05 | +nan | 4,619 |
| 20261231/01 | 14 | 2 | 1.28 | 31.23 | 32.51 | 31.72 | +0.17 | 4,529 |
| 20261231/02 | 17 | 3 | 1.30 | -13.42 | -12.12 | -12.94 | +1.06 | 4,519 |
| 20261231/03 | 15 | 8 | 1.71 | -24.53 | -22.82 | -23.81 | -2.11 | 4,595 |
| 20261231/04 | 17 | 8 | 4.11 | 23.61 | 27.71 | 25.20 | +0.54 | 4,568 |
| 20261231/05 | 16 | 6 | 3.66 | -11.25 | -7.59 | -9.92 | -1.06 | 4,619 |
| 20261231/05 | 16 | 4 | 8.37 | -2.00 | 6.37 | 2.32 | +1.50 | 4,610 |
| 20261231/06 | 18 | 7 | 7.44 | -1.15 | 6.29 | 1.83 | -0.98 | 4,600 |
| 20261231/07 | 17 | 11 | 8.59 | -5.87 | 2.73 | -2.22 | -0.69 | 4,536 |
| 20261231/08 | 18 | 12 | 3.42 | 7.45 | 10.87 | 8.64 | +0.12 | 4,563 |
| 20261231/09 | 21 | 17 | 3.78 | 13.42 | 17.21 | 14.91 | -0.52 | 4,701 |
| 20261231/10 | 20 | 6 | 2.93 | -16.25 | -13.32 | -15.12 | +0.04 | 4,656 |
| 20261231/11 | 21 | 3 | 2.76 | -0.86 | 1.90 | 0.18 | -1.93 | 4,697 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.16 | -130.71 | -116.55 |
| Will Variational launch a token by December 31, 2026? | 12.86 | -94.33 | -81.47 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 77.51 | -133.66 | -56.16 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 20.51 | -69.64 | -49.13 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Will the Ornn RTX 6000 Index be between $1.25 and $1.50 on December 31, 2026? | 10.52 | 60.83 | 71.35 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 24.54 | 55.92 | 80.47 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |
| Will Paul vs. Doumbe go the distance? | 11.09 | 119.42 | 130.51 |
| Will Doumbe win by KO/TKO/DQ? | 17.25 | 183.84 | 201.09 |