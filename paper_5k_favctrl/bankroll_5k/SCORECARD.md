# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 292 (251.9 h of data).
- **Reward:** $1,997.80 (pessimistic $865.69, optimistic $2,709.70).
- **Fill PnL** (marked to mid): $-758.72 on 4,520 fills, $76,942 traded.
- **Net:** $1,239.07, pessimistic $106.96. That is about $118 per day (pessimistic $10).
- **Hours with a positive net:** 175 of 292.

- **Open inventory now:** $4,729.13 across 210 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $887.08, pessimistic $-245.03. Inventory at liquidation $4,377.14 against $4,729.13 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +24.78% (pessimistic +2.14%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $100.56 (pessimistic $35.39, optimistic $142.52).
- **Fill PnL** (marked to mid): $-110.35 on 236 fills, $5,527 traded.
- **Net:** $-9.79, pessimistic $-74.96. That is about $-11 per day (pessimistic $-88).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/18 | 10 | 4 | 0.77 | 2.16 | 2.93 | 2.44 | -0.27 | 4,758 |
| 20261230/19 | 12 | 2 | 0.86 | 12.53 | 13.39 | 12.84 | +2.00 | 4,749 |
| 20261230/20 | 11 | 8 | 0.73 | -6.74 | -6.01 | -6.45 | +0.04 | 4,879 |
| 20261230/21 | 14 | 2 | 0.35 | 9.38 | 9.73 | 9.54 | -0.75 | 4,844 |
| 20261231/00 | 16 | 0 | 0.76 | -15.30 | -14.53 | -15.03 | +nan | 4,828 |
| 20261231/01 | 17 | 6 | 0.88 | 37.54 | 38.42 | 37.87 | -0.79 | 4,768 |
| 20261231/02 | 19 | 4 | 1.04 | -10.57 | -9.53 | -10.16 | +1.35 | 4,699 |
| 20261231/03 | 17 | 6 | 0.79 | -1.18 | -0.39 | -0.86 | -2.78 | 4,652 |
| 20261231/04 | 19 | 1 | 1.68 | 0.21 | 1.88 | 0.77 | +0.50 | 4,637 |
| 20261231/05 | 17 | 0 | 0.51 | -3.87 | -3.36 | -3.68 | +nan | 4,633 |
| 20261231/05 | 17 | 8 | 1.69 | -6.15 | -4.46 | -5.46 | -4.02 | 4,698 |
| 20261231/06 | 19 | 6 | 2.74 | -4.68 | -1.94 | -3.48 | +0.40 | 4,631 |
| 20261231/07 | 18 | 6 | 3.10 | -11.05 | -7.95 | -9.92 | +0.41 | 4,643 |
| 20261231/08 | 19 | 8 | 2.94 | -7.89 | -4.95 | -6.87 | -0.42 | 4,658 |
| 20261231/09 | 22 | 7 | 2.64 | 4.07 | 6.71 | 5.09 | -1.15 | 4,595 |
| 20261231/10 | 20 | 12 | 4.03 | -2.62 | 1.41 | -1.21 | -0.55 | 4,668 |
| 20261231/11 | 19 | 1 | 1.57 | -3.32 | -1.75 | -2.83 | -0.50 | 4,659 |
| 20261231/12 | 19 | 7 | 2.58 | -6.85 | -4.26 | -5.96 | +0.90 | 4,699 |
| 20261231/13 | 19 | 6 | 2.36 | -17.27 | -14.91 | -16.49 | -0.30 | 4,651 |
| 20261231/14 | 16 | 0 | 1.11 | -0.76 | 0.35 | -0.46 | +nan | 4,650 |
| 20261231/15 | 21 | 1 | 1.69 | -6.94 | -5.26 | -6.47 | +1.00 | 4,653 |
| 20261231/16 | 18 | 0 | 0.86 | -18.25 | -17.39 | -18.02 | +nan | 4,635 |
| 20261231/16 | 20 | 1 | 1.08 | -1.15 | -0.07 | -0.81 | +0.50 | 4,655 |
| 20261231/17 | 22 | 6 | 2.81 | 17.98 | 20.79 | 19.03 | -0.02 | 4,679 |
| 20261231/18 | 22 | 7 | 3.11 | -1.52 | 1.59 | -0.30 | +0.55 | 4,669 |
| 20261231/19 | 18 | 5 | 4.25 | 0.68 | 4.93 | 2.16 | -0.76 | 4,686 |
| 20261231/20 | 21 | 12 | 5.32 | 31.74 | 37.05 | 33.60 | +1.66 | 4,719 |
| 20261231/21 | 19 | 6 | 5.68 | -39.55 | -33.87 | -37.32 | +0.65 | 4,715 |
| 20261231/21 | 19 | 2 | 1.07 | -1.06 | 0.01 | -0.67 | +0.37 | 4,718 |
| 20261231/22 | 21 | 10 | 5.28 | 8.21 | 13.49 | 10.02 | +0.84 | 4,836 |
| 20261231/23 | 22 | 39 | 19.68 | -23.61 | -3.93 | -16.72 | +1.63 | 4,804 |
| 20270101/00 | 20 | 16 | 4.52 | -2.03 | 2.50 | -0.42 | +0.35 | 4,759 |
| 20270101/01 | 20 | 8 | 3.75 | 4.03 | 7.79 | 5.19 | +0.50 | 4,765 |
| 20270101/02 | 22 | 17 | 3.90 | -46.06 | -42.16 | -44.88 | -0.94 | 4,730 |
| 20270101/03 | 19 | 3 | 1.90 | -0.04 | 1.86 | 0.62 | -2.50 | 4,730 |
| 20270101/09 | 18 | 1 | 0.27 | -10.06 | -9.79 | -9.96 | -0.00 | 4,704 |
| 20270101/10 | 18 | 12 | 4.14 | 0.86 | 5.00 | 2.29 | +0.05 | 4,692 |
| 20270101/11 | 18 | 4 | 3.24 | -6.07 | -2.83 | -5.26 | +0.43 | 4,699 |
| 20270101/12 | 19 | 3 | 1.63 | 3.70 | 5.33 | 4.25 | +1.04 | 4,714 |
| 20270101/13 | 20 | 4 | 1.98 | -10.75 | -8.77 | -10.11 | -1.55 | 4,705 |
| 20270101/14 | 21 | 6 | 4.38 | 0.17 | 4.55 | 1.71 | +0.82 | 4,726 |
| 20270101/15 | 17 | 1 | 1.60 | 0.72 | 2.32 | 1.33 | +0.75 | 4,732 |
| 20270101/15 | 21 | 7 | 3.06 | 9.98 | 13.04 | 11.12 | +0.07 | 4,701 |
| 20270101/16 | 22 | 11 | 3.53 | -3.00 | 0.54 | -1.63 | -1.44 | 4,692 |
| 20270101/17 | 20 | 5 | 3.03 | -13.28 | -10.25 | -12.16 | +1.10 | 4,716 |
| 20270101/18 | 21 | 20 | 7.11 | -5.72 | 1.38 | -3.08 | +0.01 | 4,599 |
| 20270101/19 | 21 | 22 | 5.18 | -1.51 | 3.67 | 0.39 | +0.24 | 4,762 |
| 20270101/20 | 21 | 15 | 2.95 | -6.19 | -3.24 | -5.12 | +0.26 | 4,729 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 84.29 | -215.36 | -131.07 |
| Will Variational launch a token by December 31, 2026? | 11.61 | -128.16 | -116.56 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.47 | -100.23 | -84.76 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.77 | -69.58 | -67.81 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.26 | -78.28 | -56.02 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.16 | -72.04 | -55.88 |
| Will the Ornn RTX 6000 Index be between $1.25 and $1.50 on December 31, 2026? | 14.00 | -60.84 | -46.84 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.16 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 24.82 | 46.97 | 71.79 |
| Will 4 Jensen Huang affairs be reported by December 31? | 25.52 | 47.34 | 72.87 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.41 | 107.39 | 111.80 |
| Will Frank Ocean release a new song in 2026? | 3.33 | 155.39 | 158.73 |
| Will Doumbe win by KO/TKO/DQ? | 16.17 | 151.61 | 167.78 |