# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 262 (226.4 h of data).
- **Reward:** $1,783.53 (pessimistic $771.88, optimistic $2,386.76).
- **Fill PnL** (marked to mid): $-867.15 on 4,044 fills, $66,766 traded.
- **Net:** $916.37, pessimistic $-95.27. That is about $97 per day (pessimistic $-10).
- **Hours with a positive net:** 166 of 262.

- **Open inventory now:** $4,614.18 across 197 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $596.28, pessimistic $-415.36. Inventory at liquidation $4,294.09 against $4,614.18 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +18.33% (pessimistic -1.91%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $41.17 (pessimistic $15.74, optimistic $61.68).
- **Fill PnL** (marked to mid): $24.59 on 87 fills, $2,078 traded.
- **Net:** $65.76, pessimistic $40.32. That is about $74 per day (pessimistic $46).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/10 | 12 | 1 | 1.86 | -5.35 | -3.49 | -4.82 | +6.50 | 4,612 |
| 20261229/11 | 11 | 1 | 0.82 | 2.39 | 3.22 | 2.59 | -0.00 | 4,598 |
| 20261229/18 | 10 | 4 | 1.92 | -0.83 | 1.09 | 0.09 | +0.50 | 4,514 |
| 20261229/19 | 11 | 1 | 1.35 | -11.26 | -9.90 | -10.79 | -1.50 | 4,459 |
| 20261229/20 | 13 | 6 | 1.97 | 0.84 | 2.81 | 1.63 | -6.18 | 4,474 |
| 20261229/21 | 11 | 0 | 0.72 | -6.06 | -5.34 | -5.79 | +nan | 4,468 |
| 20261229/22 | 9 | 0 | 1.20 | 1.23 | 2.43 | 1.68 | +nan | 4,469 |
| 20261229/23 | 11 | 0 | 0.52 | -0.67 | -0.15 | -0.48 | +nan | 4,469 |
| 20261229/23 | 10 | 1 | 1.18 | 1.15 | 2.34 | 1.63 | +0.50 | 4,448 |
| 20261230/00 | 13 | 4 | 3.76 | 0.48 | 4.24 | 2.19 | +0.33 | 4,519 |
| 20261230/01 | 12 | 2 | 2.36 | -4.36 | -2.01 | -3.40 | -0.63 | 4,456 |
| 20261230/02 | 16 | 3 | 2.83 | -3.98 | -1.14 | -2.95 | -4.25 | 4,524 |
| 20261230/03 | 19 | 2 | 2.64 | -1.94 | 0.70 | -0.86 | +0.25 | 4,429 |
| 20261230/04 | 19 | 1 | 1.81 | 1.15 | 2.96 | 1.83 | -0.50 | 4,463 |
| 20261230/04 | 18 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 4,463 |
| 20261230/05 | 20 | 2 | 1.61 | 33.15 | 34.76 | 33.69 | -1.19 | 4,481 |
| 20261230/06 | 20 | 3 | 2.98 | -8.68 | -5.71 | -7.07 | +1.12 | 4,471 |
| 20261230/07 | 19 | 5 | 2.49 | 4.69 | 7.18 | 5.40 | +0.51 | 4,506 |
| 20261230/08 | 18 | 3 | 2.69 | -16.46 | -13.77 | -15.33 | +0.07 | 4,514 |
| 20261230/09 | 16 | 2 | 1.31 | -2.95 | -1.64 | -2.51 | -5.00 | 4,500 |
| 20261230/10 | 15 | 0 | 0.27 | 1.70 | 1.97 | 1.78 | +nan | 4,502 |
| 20261230/10 | 18 | 1 | 0.50 | -2.13 | -1.63 | -1.97 | -1.00 | 4,683 |
| 20261230/11 | 17 | 3 | 0.93 | 3.29 | 4.22 | 3.65 | +0.67 | 4,641 |
| 20261230/12 | 16 | 2 | 1.67 | -0.05 | 1.62 | 0.59 | +0.52 | 4,571 |
| 20261230/13 | 16 | 1 | 0.95 | 0.91 | 1.86 | 1.23 | +1.50 | 4,580 |
| 20261230/14 | 21 | 3 | 1.48 | -1.27 | 0.21 | -0.67 | -1.50 | 4,572 |
| 20261230/15 | 13 | 2 | 2.32 | 21.69 | 24.01 | 22.76 | -0.50 | 4,592 |
| 20261230/15 | 13 | 1 | 0.65 | -4.88 | -4.23 | -4.62 | -0.50 | 4,629 |
| 20261230/16 | 12 | 4 | 1.56 | -3.34 | -1.79 | -2.74 | -0.09 | 4,602 |
| 20261230/17 | 9 | 4 | 3.87 | -0.29 | 3.57 | 0.86 | -1.06 | 4,630 |
| 20261230/18 | 11 | 8 | 2.17 | -6.55 | -4.38 | -5.83 | -5.38 | 4,709 |
| 20261230/19 | 12 | 0 | 1.29 | -0.70 | 0.59 | -0.23 | +nan | 4,708 |
| 20261230/20 | 11 | 5 | 2.00 | -2.01 | -0.02 | -1.20 | +0.28 | 4,760 |
| 20261230/21 | 10 | 1 | 0.82 | 3.94 | 4.76 | 4.33 | -1.50 | 4,681 |
| 20261231/00 | 15 | 0 | 1.72 | -2.16 | -0.44 | -1.37 | +nan | 4,679 |
| 20261231/01 | 13 | 1 | 0.55 | 38.24 | 38.79 | 38.45 | +0.50 | 4,708 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 88.72 | -235.34 | -146.63 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.70 | -68.87 | -67.17 |
| Will Magnus Carlsen win the 2026 FIDE World Rapid Open Championship? | 0.41 | -59.49 | -59.07 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.53 | -57.01 | -56.48 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.15 | -78.28 | -56.13 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.10 | -72.04 | -55.94 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 13.20 | -62.00 | -48.80 |
| Will Trump veto the chip export bill? | 28.57 | -77.23 | -48.66 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.34 | 20.12 | 50.45 |
| Will the highest temperature in London be 9°C on December 21? | 7.06 | 46.83 | 53.89 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the Ornn RTX 6000 Index be between $1.25 and $1.50 on December 31, 2026? | 10.50 | 61.69 | 72.20 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 3.96 | 71.33 | 75.29 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will 4 Jensen Huang affairs be reported by December 31? | 26.90 | 56.79 | 83.68 |
| Will Doumbe win by KO/TKO/DQ? | 13.94 | 86.54 | 100.47 |