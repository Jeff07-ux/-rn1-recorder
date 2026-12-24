# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 85 (73.3 h of data).
- **Reward:** $1,017.55 (pessimistic $458.47, optimistic $1,356.04).
- **Fill PnL** (marked to mid): $-562.15 on 2,260 fills, $33,212 traded.
- **Net:** $455.39, pessimistic $-103.69. That is about $149 per day (pessimistic $-34).
- **Hours with a positive net:** 51 of 85.

- **Open inventory now:** $3,764.49 across 139 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $199.62, pessimistic $-359.47. Inventory at liquidation $3,508.71 against $3,764.49 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +9.11% (pessimistic -2.07%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 36 markets with about $3,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $245.13 (pessimistic $109.46, optimistic $337.25).
- **Fill PnL** (marked to mid): $-198.06 on 402 fills, $6,093 traded.
- **Net:** $47.06, pessimistic $-88.61. That is about $56 per day (pessimistic $-105).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/10 | 25 | 39 | 11.48 | 15.52 | 27.00 | 20.39 | -1.35 | 3,634 |
| 20261222/11 | 23 | 34 | 10.61 | -7.14 | 3.46 | -2.14 | -0.57 | 3,621 |
| 20261222/12 | 30 | 18 | 14.11 | -27.09 | -12.98 | -20.54 | -0.54 | 3,736 |
| 20261222/13 | 28 | 51 | 13.85 | -2.10 | 11.75 | 4.53 | -1.02 | 3,767 |
| 20261222/14 | 32 | 32 | 13.39 | 7.21 | 20.60 | 13.42 | -1.58 | 3,659 |
| 20261222/15 | 27 | 11 | 9.02 | -5.47 | 3.55 | -1.26 | +1.83 | 3,649 |
| 20261222/15 | 32 | 13 | 5.76 | -2.90 | 2.86 | -0.45 | -5.03 | 3,786 |
| 20261222/16 | 35 | 28 | 12.64 | 50.79 | 63.43 | 56.08 | -2.00 | 3,750 |
| 20261222/17 | 36 | 20 | 17.21 | 25.67 | 42.87 | 33.93 | -1.03 | 3,610 |
| 20261222/18 | 34 | 17 | 13.40 | -16.63 | -3.23 | -11.14 | -2.62 | 3,432 |
| 20261222/19 | 35 | 40 | 14.20 | -35.75 | -21.54 | -29.46 | -4.13 | 3,303 |
| 20261222/20 | 34 | 10 | 13.88 | 5.91 | 19.79 | 11.80 | -0.07 | 3,406 |
| 20261222/20 | 32 | 0 | 0.28 | -7.91 | -7.63 | -7.78 | +nan | 3,398 |
| 20261222/21 | 37 | 39 | 12.76 | -23.45 | -10.69 | -17.62 | -1.08 | 3,659 |
| 20261222/22 | 31 | 32 | 12.12 | -10.42 | 1.70 | -5.39 | -0.69 | 3,693 |
| 20261222/23 | 34 | 32 | 13.35 | 5.79 | 19.14 | 11.78 | -0.89 | 3,586 |
| 20261223/00 | 40 | 17 | 14.10 | -16.44 | -2.34 | -10.20 | -0.57 | 3,526 |
| 20261223/01 | 27 | 9 | 8.49 | -9.00 | -0.52 | -5.76 | -0.84 | 3,444 |
| 20261223/02 | 33 | 8 | 4.97 | -8.47 | -3.50 | -6.40 | -1.44 | 3,443 |
| 20261223/03 | 29 | 0 | 3.54 | -10.46 | -6.92 | -8.90 | +nan | 3,433 |
| 20261223/04 | 33 | 17 | 12.57 | 2.60 | 15.18 | 7.75 | -0.39 | 3,660 |
| 20261223/05 | 25 | 39 | 13.66 | -38.43 | -24.77 | -32.74 | -2.03 | 3,645 |
| 20261223/06 | 27 | 64 | 16.94 | -7.89 | 9.05 | -0.74 | -1.87 | 3,730 |
| 20261223/07 | 33 | 43 | 11.49 | -22.71 | -11.22 | -17.74 | -0.25 | 3,620 |
| 20261223/08 | 33 | 22 | 11.33 | 40.53 | 51.86 | 45.38 | -0.69 | 3,656 |
| 20261223/09 | 28 | 4 | 2.00 | -5.20 | -3.20 | -4.31 | -1.05 | 3,702 |
| 20261223/09 | 30 | 15 | 10.09 | 10.50 | 20.59 | 14.64 | -0.20 | 3,684 |
| 20261223/10 | 31 | 23 | 9.33 | -28.76 | -19.43 | -24.96 | -8.08 | 3,669 |
| 20261223/11 | 37 | 26 | 10.44 | -27.11 | -16.67 | -22.86 | +0.92 | 3,673 |
| 20261223/12 | 33 | 18 | 11.59 | 13.30 | 24.89 | 17.96 | -2.51 | 3,637 |
| 20261223/13 | 37 | 31 | 13.10 | -23.96 | -10.87 | -17.97 | -7.39 | 3,836 |
| 20261223/14 | 34 | 12 | 8.25 | -12.91 | -4.66 | -9.08 | +0.80 | 3,885 |
| 20261223/14 | 36 | 26 | 5.49 | -25.32 | -19.83 | -22.80 | +0.23 | 3,734 |
| 20261223/15 | 38 | 41 | 12.77 | -28.33 | -15.56 | -22.56 | -3.84 | 3,608 |
| 20261223/16 | 38 | 41 | 12.54 | -28.22 | -15.68 | -22.60 | -2.29 | 3,605 |
| 20261223/17 | 40 | 9 | 13.21 | 11.39 | 24.59 | 18.04 | -1.76 | 3,543 |
| 20261223/18 | 43 | 7 | 14.01 | 14.51 | 28.52 | 21.04 | -2.94 | 3,611 |
| 20261223/19 | 36 | 18 | 13.52 | 6.47 | 19.99 | 12.28 | -0.21 | 3,688 |
| 20261223/19 | 27 | 0 | 0.67 | -0.31 | 0.36 | 0.03 | +nan | 3,687 |
| 20261223/20 | 39 | 14 | 12.72 | -35.36 | -22.65 | -29.44 | -2.09 | 3,730 |
| 20261223/21 | 39 | 21 | 16.20 | -5.30 | 10.90 | 1.67 | -1.80 | 3,671 |
| 20261223/22 | 40 | 21 | 12.66 | -48.26 | -35.61 | -42.87 | -0.89 | 3,588 |
| 20261223/23 | 33 | 10 | 11.26 | 30.83 | 42.08 | 36.00 | -3.07 | 3,607 |
| 20261224/00 | 32 | 14 | 13.31 | -29.26 | -15.96 | -22.51 | +1.06 | 3,544 |
| 20261224/01 | 30 | 11 | 5.01 | -8.63 | -3.61 | -6.21 | +0.95 | 3,699 |
| 20261224/01 | 35 | 4 | 5.65 | 10.65 | 16.29 | 13.00 | -5.13 | 3,572 |
| 20261224/02 | 33 | 13 | 11.01 | -18.36 | -7.35 | -13.37 | -1.05 | 3,792 |
| 20261224/03 | 36 | 1 | 8.99 | -10.94 | -1.95 | -7.09 | +1.00 | 3,764 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 60.21 | -190.00 | -129.79 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.70 | -68.87 | -67.17 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.53 | -57.01 | -56.48 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.15 | -78.28 | -56.13 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.10 | -72.04 | -55.94 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 13.20 | -62.00 | -48.80 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 36.67 | -84.33 | -47.66 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 20.70 | 19.92 | 40.62 |
| Will the highest temperature in London be 10°C on December 21? | 2.15 | 43.88 | 46.02 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.34 | 20.12 | 50.45 |
| Will the highest temperature in London be 9°C on December 21? | 7.06 | 46.83 | 53.89 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 3.96 | 71.33 | 75.29 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will Variational launch a token by December 31, 2026? | 10.29 | 74.45 | 84.74 |