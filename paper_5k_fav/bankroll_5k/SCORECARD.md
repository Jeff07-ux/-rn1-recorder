# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 298 (257.2 h of data).
- **Reward:** $1,923.46 (pessimistic $823.65, optimistic $2,593.14).
- **Fill PnL** (marked to mid): $-1,239.33 on 4,599 fills, $80,638 traded.
- **Net:** $684.13, pessimistic $-415.67. That is about $64 per day (pessimistic $-39).
- **Hours with a positive net:** 186 of 298.

- **Open inventory now:** $4,770.01 across 209 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $385.21, pessimistic $-714.59. Inventory at liquidation $4,471.09 against $4,770.01 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +13.68% (pessimistic -8.31%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $114.65 (pessimistic $41.73, optimistic $170.11).
- **Fill PnL** (marked to mid): $-252.09 on 484 fills, $12,216 traded.
- **Net:** $-137.44, pessimistic $-210.36. That is about $-160 per day (pessimistic $-244).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/02 | 15 | 4 | 0.46 | -15.40 | -14.94 | -15.22 | +1.00 | 4,667 |
| 20261231/03 | 14 | 2 | 0.73 | -2.32 | -1.59 | -2.07 | +3.92 | 4,664 |
| 20261231/04 | 17 | 9 | 2.74 | 2.90 | 5.65 | 3.95 | +0.54 | 4,780 |
| 20261231/05 | 12 | 1 | 0.41 | -10.44 | -10.04 | -10.27 | +1.00 | 4,742 |
| 20261231/05 | 14 | 3 | 0.75 | 3.17 | 3.92 | 3.42 | -0.48 | 4,754 |
| 20261231/06 | 15 | 4 | 3.47 | -2.32 | 1.14 | -1.02 | -0.47 | 4,770 |
| 20261231/07 | 16 | 3 | 1.63 | -0.18 | 1.44 | 0.48 | -0.89 | 4,743 |
| 20261231/08 | 16 | 3 | 2.39 | -0.73 | 1.66 | 0.11 | +0.75 | 4,807 |
| 20261231/09 | 18 | 8 | 2.20 | 12.55 | 14.75 | 13.39 | -1.17 | 4,823 |
| 20261231/10 | 17 | 8 | 3.02 | 2.24 | 5.25 | 3.42 | -0.08 | 4,664 |
| 20261231/11 | 16 | 4 | 2.43 | -3.12 | -0.69 | -2.16 | -1.34 | 4,709 |
| 20261231/12 | 14 | 8 | 1.57 | -5.32 | -3.75 | -4.68 | -0.25 | 4,614 |
| 20261231/13 | 17 | 6 | 2.62 | -18.63 | -16.01 | -17.62 | -1.96 | 4,585 |
| 20261231/14 | 14 | 0 | 2.12 | -1.01 | 1.12 | -0.15 | +nan | 4,584 |
| 20261231/15 | 19 | 1 | 1.61 | -6.35 | -4.75 | -5.79 | +1.00 | 4,558 |
| 20261231/16 | 15 | 0 | 0.64 | -18.34 | -17.70 | -18.13 | +nan | 4,539 |
| 20261231/16 | 17 | 0 | 0.63 | -0.54 | 0.08 | -0.31 | +nan | 4,539 |
| 20261231/17 | 18 | 1 | 2.38 | 14.30 | 16.68 | 15.24 | -1.50 | 4,590 |
| 20261231/18 | 19 | 9 | 3.37 | -5.11 | -1.74 | -3.49 | -1.48 | 4,610 |
| 20261231/19 | 16 | 13 | 1.78 | -10.16 | -8.38 | -9.45 | -2.18 | 4,607 |
| 20261231/20 | 20 | 17 | 4.59 | 10.08 | 14.67 | 11.75 | +0.01 | 4,674 |
| 20261231/21 | 17 | 5 | 2.61 | -42.51 | -39.90 | -41.31 | +0.92 | 4,684 |
| 20261231/21 | 16 | 1 | 0.26 | -1.96 | -1.70 | -1.87 | +2.00 | 4,690 |
| 20261231/22 | 18 | 18 | 2.69 | -39.86 | -37.17 | -38.91 | -1.29 | 4,647 |
| 20261231/23 | 19 | 39 | 8.93 | -38.19 | -29.26 | -34.95 | +1.91 | 4,585 |
| 20270101/00 | 18 | 24 | 7.20 | -32.13 | -24.93 | -29.38 | -0.76 | 4,657 |
| 20270101/01 | 18 | 7 | 3.76 | -2.49 | 1.27 | -1.19 | +0.15 | 4,625 |
| 20270101/02 | 20 | 18 | 2.80 | -51.01 | -48.21 | -50.07 | -1.05 | 4,572 |
| 20270101/03 | 19 | 4 | 1.66 | 2.15 | 3.81 | 2.71 | -2.02 | 4,574 |
| 20270101/09 | 19 | 0 | 0.39 | -17.07 | -16.68 | -16.94 | +nan | 4,557 |
| 20270101/10 | 19 | 2 | 3.49 | -1.75 | 1.74 | -0.44 | +0.17 | 4,551 |
| 20270101/11 | 18 | 6 | 3.11 | -8.71 | -5.61 | -7.92 | +0.70 | 4,580 |
| 20270101/12 | 19 | 2 | 2.45 | -1.24 | 1.21 | -0.38 | -0.88 | 4,647 |
| 20270101/13 | 19 | 7 | 5.25 | -5.07 | 0.17 | -3.25 | -2.88 | 4,640 |
| 20270101/14 | 20 | 6 | 4.74 | -1.75 | 2.99 | -0.05 | -1.77 | 4,609 |
| 20270101/15 | 17 | 9 | 1.59 | 3.85 | 5.44 | 4.47 | +0.38 | 4,618 |
| 20270101/15 | 20 | 8 | 4.92 | 6.94 | 11.86 | 8.78 | -0.84 | 4,725 |
| 20270101/16 | 21 | 24 | 9.66 | -6.55 | 3.11 | -3.01 | -0.37 | 4,546 |
| 20270101/17 | 18 | 9 | 4.10 | 2.00 | 6.10 | 3.51 | +0.53 | 4,548 |
| 20270101/18 | 22 | 25 | 7.79 | -1.36 | 6.43 | 1.60 | -0.01 | 4,559 |
| 20270101/19 | 21 | 20 | 6.42 | -1.87 | 4.55 | 0.41 | +0.19 | 4,550 |
| 20270101/20 | 21 | 22 | 4.22 | -1.83 | 2.39 | -0.34 | +0.17 | 4,580 |
| 20270101/20 | 22 | 18 | 2.33 | -7.37 | -5.04 | -6.55 | -0.22 | 4,580 |
| 20270101/21 | 22 | 97 | 9.59 | 49.21 | 58.79 | 52.93 | +0.07 | 4,600 |
| 20270101/22 | 23 | 103 | 7.23 | -128.19 | -120.96 | -125.50 | -0.89 | 4,489 |
| 20270101/23 | 17 | 16 | 6.51 | -18.27 | -11.76 | -15.80 | -1.76 | 4,652 |
| 20270102/00 | 12 | 5 | 2.57 | -2.26 | 0.31 | -1.36 | +0.83 | 4,654 |
| 20270102/01 | 14 | 13 | 3.95 | 10.88 | 14.82 | 12.36 | -0.68 | 4,770 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 88.72 | -235.34 | -146.63 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.70 | -68.87 | -67.17 |
| US x Iran effective ceasefire continues through January 8, 2027? | 6.16 | -73.16 | -67.00 |
| Will Magnus Carlsen win the 2026 FIDE World Rapid Open Championship? | 0.41 | -59.49 | -59.07 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.53 | -57.01 | -56.48 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.15 | -78.28 | -56.13 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.10 | -72.04 | -55.94 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 13.20 | -62.00 | -48.80 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.60 | 27.40 | 47.00 |
| Will Paul vs. Doumbe go the distance? | 9.62 | 40.49 | 50.10 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.34 | 20.12 | 50.45 |
| Will the highest temperature in London be 9°C on December 21? | 7.06 | 46.83 | 53.89 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 3.96 | 71.33 | 75.29 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will Doumbe win by KO/TKO/DQ? | 13.94 | 86.54 | 100.47 |