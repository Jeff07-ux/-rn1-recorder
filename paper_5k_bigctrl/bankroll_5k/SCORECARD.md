# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 265 (228.9 h of data).
- **Reward:** $2,030.54 (pessimistic $881.31, optimistic $2,747.30).
- **Fill PnL** (marked to mid): $-1,135.47 on 4,446 fills, $74,019 traded.
- **Net:** $895.07, pessimistic $-254.16. That is about $94 per day (pessimistic $-27).
- **Hours with a positive net:** 158 of 265.

- **Open inventory now:** $4,636.28 across 201 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $505.21, pessimistic $-644.02. Inventory at liquidation $4,246.42 against $4,636.28 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +17.90% (pessimistic -5.08%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.7 h of data).
- **Reward:** $64.27 (pessimistic $23.03, optimistic $85.30).
- **Fill PnL** (marked to mid): $-79.93 on 171 fills, $4,518 traded.
- **Net:** $-15.66, pessimistic $-56.90. That is about $-17 per day (pessimistic $-63).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/20 | 14 | 14 | 2.33 | -5.04 | -2.71 | -4.14 | -2.64 | 4,568 |
| 20261229/21 | 14 | 1 | 1.32 | -3.13 | -1.81 | -2.67 | +1.50 | 4,546 |
| 20261229/22 | 15 | 0 | 1.60 | 0.56 | 2.16 | 1.14 | +nan | 4,546 |
| 20261229/23 | 16 | 5 | 0.99 | -9.09 | -8.10 | -8.74 | -2.91 | 4,671 |
| 20261229/23 | 15 | 2 | 1.14 | 5.95 | 7.08 | 6.35 | +0.75 | 4,619 |
| 20261230/00 | 17 | 2 | 2.62 | -2.90 | -0.29 | -1.89 | +0.87 | 4,624 |
| 20261230/01 | 17 | 5 | 1.82 | -2.81 | -0.98 | -2.09 | +0.28 | 4,603 |
| 20261230/02 | 18 | 1 | 1.54 | -5.62 | -4.07 | -5.13 | +0.00 | 4,632 |
| 20261230/03 | 20 | 2 | 2.44 | -11.35 | -8.91 | -10.36 | +0.00 | 4,619 |
| 20261230/04 | 21 | 1 | 2.04 | -2.17 | -0.13 | -1.40 | -0.50 | 4,649 |
| 20261230/04 | 20 | 0 | 0.04 | 0.00 | 0.04 | 0.01 | +nan | 4,649 |
| 20261230/05 | 22 | 12 | 1.90 | 23.73 | 25.63 | 24.39 | -1.04 | 4,667 |
| 20261230/06 | 23 | 3 | 1.66 | -13.29 | -11.63 | -12.70 | +1.07 | 4,658 |
| 20261230/07 | 22 | 9 | 1.64 | 2.41 | 4.05 | 3.15 | +1.44 | 4,688 |
| 20261230/08 | 22 | 5 | 2.80 | 11.46 | 14.26 | 12.60 | -0.41 | 4,687 |
| 20261230/09 | 19 | 0 | 0.84 | -2.17 | -1.33 | -1.92 | +nan | 4,685 |
| 20261230/10 | 18 | 0 | 0.34 | -0.32 | 0.02 | -0.21 | +nan | 4,684 |
| 20261230/10 | 21 | 0 | 0.40 | -3.40 | -3.00 | -3.31 | +nan | 4,681 |
| 20261230/11 | 22 | 3 | 1.40 | 4.44 | 5.83 | 5.02 | -1.45 | 4,617 |
| 20261230/12 | 20 | 2 | 1.58 | -2.11 | -0.53 | -1.52 | +0.18 | 4,538 |
| 20261230/13 | 18 | 1 | 1.01 | -0.94 | 0.07 | -0.60 | +1.00 | 4,562 |
| 20261230/14 | 23 | 0 | 2.15 | 0.51 | 2.66 | 1.38 | +nan | 4,563 |
| 20261230/15 | 14 | 2 | 2.08 | 21.33 | 23.41 | 22.25 | -0.39 | 4,559 |
| 20261230/15 | 14 | 0 | 0.76 | 2.46 | 3.22 | 2.73 | +nan | 4,561 |
| 20261230/16 | 14 | 2 | 2.39 | -7.44 | -5.05 | -6.55 | -0.23 | 4,617 |
| 20261230/17 | 10 | 7 | 1.47 | -5.81 | -4.34 | -5.09 | -2.17 | 4,707 |
| 20261230/18 | 10 | 4 | 0.66 | 1.05 | 1.71 | 1.27 | -0.27 | 4,691 |
| 20261230/19 | 12 | 0 | 1.01 | 11.71 | 12.72 | 12.10 | +nan | 4,703 |
| 20261230/20 | 10 | 9 | 0.81 | -6.55 | -5.74 | -6.22 | +0.11 | 4,781 |
| 20261230/21 | 13 | 2 | 0.15 | 9.56 | 9.71 | 9.60 | -0.75 | 4,734 |
| 20261231/00 | 16 | 2 | 1.24 | -2.04 | -0.80 | -1.56 | -0.25 | 4,730 |
| 20261231/01 | 16 | 3 | 1.11 | 40.41 | 41.52 | 40.80 | +0.54 | 4,758 |
| 20261231/02 | 18 | 8 | 1.24 | -12.55 | -11.31 | -12.09 | +0.68 | 4,662 |
| 20261231/03 | 16 | 9 | 3.97 | -17.03 | -13.06 | -16.51 | -2.21 | 4,671 |
| 20261231/04 | 18 | 9 | 5.33 | 3.64 | 8.96 | 5.58 | +1.32 | 4,720 |
| 20261231/05 | 16 | 24 | 4.66 | -5.18 | -0.52 | -3.37 | +0.49 | 4,672 |
| 20261231/05 | 17 | 12 | 6.76 | -6.48 | 0.28 | -3.77 | -0.23 | 4,754 |
| 20261231/06 | 18 | 12 | 6.26 | 2.09 | 8.35 | 4.63 | -0.32 | 4,770 |
| 20261231/07 | 17 | 12 | 4.30 | -27.73 | -23.43 | -26.04 | +0.67 | 4,753 |
| 20261231/08 | 18 | 14 | 4.14 | 1.50 | 5.64 | 2.94 | -0.47 | 4,742 |
| 20261231/09 | 21 | 12 | 4.50 | 1.71 | 6.21 | 3.36 | -0.90 | 4,833 |
| 20261231/10 | 20 | 3 | 2.63 | -6.90 | -4.27 | -5.95 | -0.91 | 4,758 |
| 20261231/11 | 19 | 1 | 2.95 | -3.05 | -0.10 | -2.04 | -2.00 | 4,719 |
| 20261231/12 | 18 | 14 | 2.81 | -4.95 | -2.15 | -3.90 | -0.15 | 4,736 |
| 20261231/13 | 20 | 9 | 2.03 | -20.85 | -18.82 | -20.16 | -1.86 | 4,677 |
| 20261231/14 | 16 | 1 | 1.35 | 0.10 | 1.45 | 0.46 | +12.50 | 4,674 |
| 20261231/15 | 21 | 2 | 1.73 | -6.88 | -5.15 | -6.36 | +4.48 | 4,655 |
| 20261231/16 | 18 | 0 | 0.79 | -18.24 | -17.46 | -18.05 | +nan | 4,636 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 88.93 | -224.57 | -135.64 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.07 | -130.71 | -116.64 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 29.45 | -70.37 | -40.92 |
| Will Variational launch a token by December 31, 2026? | 12.82 | -52.36 | -39.54 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 32.38 | 28.97 | 61.36 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Will 4 Jensen Huang affairs be reported by December 31? | 27.27 | 48.09 | 75.36 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 25.36 | 54.75 | 80.11 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |