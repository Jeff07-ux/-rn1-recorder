# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 277 (239.6 h of data).
- **Reward:** $1,978.90 (pessimistic $857.86, optimistic $2,670.03).
- **Fill PnL** (marked to mid): $-628.41 on 4,534 fills, $74,538 traded.
- **Net:** $1,350.49, pessimistic $229.45. That is about $135 per day (pessimistic $23).
- **Hours with a positive net:** 180 of 277.

- **Open inventory now:** $4,464.84 across 200 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1,016.42, pessimistic $-104.62. Inventory at liquidation $4,130.77 against $4,464.84 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +27.01% (pessimistic +4.59%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 26 markets with about $2,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.6 h of data).
- **Reward:** $109.84 (pessimistic $42.49, optimistic $154.88).
- **Fill PnL** (marked to mid): $-86.08 on 279 fills, $6,439 traded.
- **Net:** $23.76, pessimistic $-43.58. That is about $26 per day (pessimistic $-48).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/12 | 20 | 14 | 2.76 | -4.18 | -1.41 | -3.09 | -0.77 | 4,684 |
| 20261231/13 | 21 | 12 | 2.58 | -25.07 | -22.49 | -24.11 | -1.84 | 4,577 |
| 20261231/14 | 19 | 1 | 2.11 | 1.02 | 3.13 | 1.77 | +0.50 | 4,588 |
| 20261231/15 | 24 | 2 | 1.87 | -10.72 | -8.85 | -10.08 | +0.81 | 4,581 |
| 20261231/16 | 20 | 2 | 0.98 | -16.20 | -15.23 | -15.88 | -0.50 | 4,539 |
| 20261231/16 | 23 | 4 | 1.65 | 0.30 | 1.95 | 0.98 | +0.17 | 4,620 |
| 20261231/17 | 24 | 13 | 2.84 | 25.18 | 28.02 | 26.30 | +0.43 | 4,588 |
| 20261231/18 | 23 | 20 | 4.08 | 1.39 | 5.46 | 3.15 | -0.09 | 4,700 |
| 20261231/19 | 19 | 14 | 3.18 | 7.63 | 10.81 | 8.74 | -2.02 | 4,601 |
| 20261231/20 | 24 | 15 | 6.83 | 35.84 | 42.66 | 38.21 | +1.32 | 4,707 |
| 20261231/21 | 21 | 22 | 8.25 | -51.23 | -42.98 | -47.91 | -0.16 | 4,764 |
| 20261231/21 | 21 | 2 | 1.07 | 6.78 | 7.85 | 7.16 | +0.37 | 4,776 |
| 20261231/22 | 22 | 13 | 7.15 | -15.06 | -7.91 | -12.55 | +1.17 | 4,706 |
| 20261231/23 | 23 | 40 | 13.88 | 6.51 | 20.39 | 11.39 | +1.47 | 4,615 |
| 20270101/00 | 22 | 25 | 6.11 | -16.67 | -10.57 | -14.37 | +0.28 | 4,614 |
| 20270101/01 | 22 | 7 | 3.79 | 1.95 | 5.74 | 3.24 | +0.39 | 4,536 |
| 20270101/02 | 26 | 13 | 3.42 | -28.28 | -24.86 | -27.07 | -1.24 | 4,465 |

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
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 24.54 | 55.92 | 80.47 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |
| Will Paul vs. Doumbe go the distance? | 11.09 | 119.42 | 130.51 |
| Will Doumbe win by KO/TKO/DQ? | 17.25 | 183.84 | 201.09 |