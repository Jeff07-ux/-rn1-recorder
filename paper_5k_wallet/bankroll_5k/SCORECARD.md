# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 264 (227.5 h of data).
- **Reward:** $1,891.97 (pessimistic $826.60, optimistic $2,558.85).
- **Fill PnL** (marked to mid): $-799.36 on 4,096 fills, $68,395 traded.
- **Net:** $1,092.61, pessimistic $27.24. That is about $115 per day (pessimistic $3).
- **Hours with a positive net:** 165 of 264.

- **Open inventory now:** $4,748.74 across 197 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $760.20, pessimistic $-305.17. Inventory at liquidation $4,416.33 against $4,748.74 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +21.85% (pessimistic +0.54%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $47.73 (pessimistic $17.70, optimistic $68.14).
- **Fill PnL** (marked to mid): $30.03 on 131 fills, $3,324 traded.
- **Net:** $77.76, pessimistic $47.73. That is about $88 per day (pessimistic $54).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/09 | 16 | 1 | 1.90 | -4.95 | -3.05 | -4.31 | +1.00 | 4,582 |
| 20261229/10 | 17 | 1 | 2.77 | -0.51 | 2.26 | 0.36 | +6.50 | 4,596 |
| 20261229/11 | 15 | 3 | 1.02 | -2.94 | -1.92 | -2.70 | -0.20 | 4,632 |
| 20261229/18 | 12 | 8 | 1.67 | -5.22 | -3.55 | -4.59 | +0.77 | 4,595 |
| 20261229/19 | 13 | 2 | 1.38 | -7.67 | -6.29 | -7.17 | +0.04 | 4,531 |
| 20261229/20 | 15 | 12 | 1.88 | -2.93 | -1.05 | -2.16 | -4.83 | 4,547 |
| 20261229/21 | 15 | 1 | 1.89 | -8.34 | -6.45 | -7.61 | +1.50 | 4,540 |
| 20261229/22 | 13 | 0 | 2.25 | -0.28 | 1.97 | 0.69 | +nan | 4,540 |
| 20261229/23 | 14 | 5 | 0.92 | -4.80 | -3.88 | -4.40 | -2.91 | 4,680 |
| 20261229/23 | 13 | 2 | 0.88 | 4.11 | 4.98 | 4.43 | +0.75 | 4,704 |
| 20261230/00 | 15 | 2 | 1.47 | 2.87 | 4.34 | 3.33 | +0.90 | 4,717 |
| 20261230/01 | 16 | 4 | 1.50 | 0.74 | 2.25 | 1.26 | +0.21 | 4,692 |
| 20261230/02 | 20 | 3 | 1.58 | -11.13 | -9.55 | -10.61 | -5.23 | 4,693 |
| 20261230/03 | 21 | 3 | 2.28 | 6.43 | 8.71 | 7.42 | -2.77 | 4,632 |
| 20261230/04 | 21 | 0 | 1.72 | 4.43 | 6.16 | 5.07 | +nan | 4,636 |
| 20261230/04 | 20 | 0 | 0.07 | -0.70 | -0.64 | -0.68 | +nan | 4,635 |
| 20261230/05 | 22 | 12 | 1.80 | 18.43 | 20.23 | 19.03 | -0.60 | 4,674 |
| 20261230/06 | 23 | 3 | 1.85 | -12.21 | -10.37 | -11.57 | +1.11 | 4,660 |
| 20261230/07 | 22 | 8 | 2.52 | 1.28 | 3.80 | 2.00 | +0.51 | 4,550 |
| 20261230/08 | 22 | 5 | 1.38 | -9.72 | -8.35 | -9.22 | -0.41 | 4,528 |
| 20261230/09 | 19 | 3 | 1.54 | -8.99 | -7.46 | -8.49 | -2.75 | 4,582 |
| 20261230/10 | 18 | 0 | 0.49 | -0.77 | -0.28 | -0.60 | +nan | 4,581 |
| 20261230/10 | 21 | 1 | 0.63 | -2.88 | -2.25 | -2.66 | -1.00 | 4,687 |
| 20261230/11 | 21 | 2 | 1.87 | 3.59 | 5.46 | 4.40 | +0.65 | 4,644 |
| 20261230/12 | 19 | 1 | 1.94 | -1.27 | 0.67 | -0.52 | +0.00 | 4,664 |
| 20261230/13 | 18 | 0 | 0.99 | 0.00 | 0.99 | 0.32 | +nan | 4,664 |
| 20261230/14 | 22 | 0 | 1.02 | -2.50 | -1.48 | -2.13 | +nan | 4,662 |
| 20261230/15 | 14 | 2 | 2.24 | 21.81 | 24.05 | 22.81 | -0.39 | 4,659 |
| 20261230/15 | 14 | 0 | 0.59 | 2.52 | 3.12 | 2.72 | +nan | 4,661 |
| 20261230/16 | 14 | 3 | 2.10 | -6.91 | -4.81 | -6.05 | -0.16 | 4,704 |
| 20261230/17 | 10 | 3 | 0.76 | 3.73 | 4.49 | 3.99 | +0.29 | 4,735 |
| 20261230/18 | 11 | 4 | 0.81 | 1.48 | 2.29 | 1.79 | -0.24 | 4,690 |
| 20261230/19 | 13 | 0 | 1.07 | 10.62 | 11.69 | 11.06 | +nan | 4,701 |
| 20261230/20 | 11 | 10 | 1.60 | -7.47 | -5.86 | -6.80 | -1.39 | 4,783 |
| 20261230/21 | 11 | 2 | 0.36 | 3.83 | 4.19 | 3.96 | -0.75 | 4,730 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.07 | -117.05 | -101.98 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.74 | -69.58 | -67.84 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 97.78 | -165.02 | -67.25 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.29 | -74.98 | -53.69 |
| Will "Emily in Paris: Season 6" be the top US Netflix show this week? | 3.64 | -53.91 | -50.27 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.38 | -49.54 | -46.16 |
| Will "Avengers: Doomsday" gross at least $140M on its 2nd weekend? | 15.23 | -60.34 | -45.11 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.95 | 68.16 | 70.12 |
| Will the Ornn RTX 6000 Index be between $1.25 and $1.50 on December 31, 2026? | 9.68 | 61.68 | 71.37 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 21.59 | 63.73 | 85.32 |
| Will Spider-Man die in Avengers: Doomsday? | 11.80 | 74.07 | 85.87 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.32 | 104.65 | 108.97 |
| Will Doumbe win by KO/TKO/DQ? | 14.98 | 122.36 | 137.34 |