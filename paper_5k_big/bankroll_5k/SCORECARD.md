# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 297 (256.2 h of data).
- **Reward:** $2,103.66 (pessimistic $904.13, optimistic $2,856.84).
- **Fill PnL** (marked to mid): $-684.05 on 4,943 fills, $85,078 traded.
- **Net:** $1,419.61, pessimistic $220.08. That is about $133 per day (pessimistic $21).
- **Hours with a positive net:** 194 of 297.

- **Open inventory now:** $4,413.54 across 211 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1,085.75, pessimistic $-113.78. Inventory at liquidation $4,079.68 against $4,413.54 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +28.39% (pessimistic +4.40%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $151.97 (pessimistic $55.96, optimistic $223.59).
- **Fill PnL** (marked to mid): $-92.14 on 494 fills, $12,329 traded.
- **Net:** $59.83, pessimistic $-36.18. That is about $69 per day (pessimistic $-42).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20270101/03 | 23 | 2 | 1.06 | -1.44 | -0.38 | -1.04 | -2.50 | 4,463 |
| 20270101/09 | 23 | 3 | 0.30 | -9.95 | -9.65 | -9.85 | -1.06 | 4,525 |
| 20270101/10 | 22 | 16 | 4.64 | -5.02 | -0.38 | -3.42 | -0.39 | 4,627 |
| 20270101/11 | 20 | 9 | 3.46 | 2.98 | 6.43 | 3.90 | -0.23 | 4,503 |
| 20270101/12 | 22 | 2 | 2.74 | 2.77 | 5.52 | 3.77 | +1.51 | 4,507 |
| 20270101/13 | 24 | 4 | 3.18 | -4.80 | -1.62 | -3.74 | -1.67 | 4,481 |
| 20270101/14 | 25 | 3 | 4.75 | -1.55 | 3.20 | 0.19 | +1.25 | 4,512 |
| 20270101/15 | 21 | 1 | 1.57 | 3.02 | 4.60 | 3.63 | +0.75 | 4,469 |
| 20270101/15 | 25 | 11 | 6.58 | 4.33 | 10.91 | 6.87 | -0.06 | 4,469 |
| 20270101/16 | 27 | 19 | 10.85 | -5.97 | 4.88 | -1.98 | -0.05 | 4,467 |
| 20270101/17 | 24 | 17 | 7.58 | 8.70 | 16.28 | 11.43 | +0.54 | 4,431 |
| 20270101/18 | 28 | 31 | 13.19 | 2.87 | 16.06 | 7.96 | +0.46 | 4,492 |
| 20270101/19 | 26 | 19 | 8.48 | -0.73 | 7.75 | 2.47 | -0.51 | 4,513 |
| 20270101/20 | 26 | 35 | 7.31 | 12.15 | 19.47 | 14.78 | +0.11 | 4,472 |
| 20270101/20 | 26 | 30 | 4.78 | -1.75 | 3.03 | 0.10 | +0.04 | 4,432 |
| 20270101/21 | 28 | 84 | 14.38 | 57.76 | 72.14 | 63.30 | +0.11 | 4,599 |
| 20270101/22 | 28 | 84 | 9.18 | -114.74 | -105.56 | -111.41 | -0.81 | 4,436 |
| 20270101/23 | 18 | 20 | 10.98 | -44.57 | -33.59 | -40.15 | -2.24 | 4,499 |
| 20270102/00 | 16 | 5 | 4.66 | 24.44 | 29.10 | 26.09 | +0.25 | 4,506 |
| 20270102/01 | 16 | 14 | 5.07 | 15.87 | 20.94 | 17.75 | -0.37 | 4,414 |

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
| US x Iran effective ceasefire continues through January 3, 2027? | 7.25 | -59.75 | -52.50 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 24.54 | 55.92 | 80.47 |
| Israel x Iran ceasefire continues through January 2, 2027? | 30.04 | 50.81 | 80.84 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |
| Will Paul vs. Doumbe go the distance? | 11.09 | 119.42 | 130.51 |
| Will Doumbe win by KO/TKO/DQ? | 17.25 | 183.84 | 201.09 |