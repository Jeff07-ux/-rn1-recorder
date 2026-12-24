# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 97 (83.3 h of data).
- **Reward:** $1,177.70 (pessimistic $537.92, optimistic $1,566.46).
- **Fill PnL** (marked to mid): $-511.19 on 2,315 fills, $35,801 traded.
- **Net:** $666.51, pessimistic $26.73. That is about $192 per day (pessimistic $8).
- **Hours with a positive net:** 64 of 97.

- **Open inventory now:** $4,134.94 across 144 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $320.24, pessimistic $-319.54. Inventory at liquidation $3,788.67 against $4,134.94 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +13.33% (pessimistic +0.53%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 33 markets with about $3,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $222.38 (pessimistic $97.65, optimistic $306.46).
- **Fill PnL** (marked to mid): $-189.02 on 349 fills, $6,476 traded.
- **Net:** $33.37, pessimistic $-91.36. That is about $38 per day (pessimistic $-104).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/18 | 34 | 24 | 18.00 | -27.53 | -9.53 | -19.94 | -5.28 | 3,654 |
| 20261222/19 | 33 | 47 | 17.51 | -67.64 | -50.13 | -59.95 | -2.94 | 3,574 |
| 20261222/20 | 33 | 10 | 13.84 | 1.44 | 15.28 | 6.76 | +0.02 | 3,460 |
| 20261222/20 | 32 | 1 | 0.31 | -1.82 | -1.50 | -1.67 | +1.25 | 3,457 |
| 20261222/21 | 36 | 33 | 15.25 | -12.19 | 3.06 | -5.05 | -1.81 | 3,796 |
| 20261222/22 | 29 | 36 | 16.77 | -39.36 | -22.60 | -32.08 | -1.84 | 3,851 |
| 20261222/23 | 32 | 33 | 19.06 | 10.74 | 29.80 | 19.73 | -1.31 | 3,846 |
| 20261223/00 | 37 | 14 | 13.49 | -17.00 | -3.50 | -11.07 | -0.34 | 3,830 |
| 20261223/01 | 24 | 6 | 8.25 | -20.43 | -12.18 | -17.43 | -1.22 | 3,884 |
| 20261223/02 | 28 | 3 | 5.31 | 5.51 | 10.82 | 7.70 | -2.43 | 3,908 |
| 20261223/03 | 23 | 0 | 2.38 | -1.37 | 1.00 | -0.31 | +nan | 3,906 |
| 20261223/04 | 28 | 21 | 10.27 | 32.67 | 42.94 | 36.71 | -1.91 | 4,079 |
| 20261223/05 | 22 | 14 | 9.45 | -46.39 | -36.93 | -42.75 | -0.69 | 4,268 |
| 20261223/06 | 23 | 20 | 12.26 | -37.61 | -25.35 | -31.76 | -1.27 | 4,166 |
| 20261223/07 | 28 | 8 | 8.56 | -14.94 | -6.38 | -11.56 | -2.13 | 4,265 |
| 20261223/08 | 30 | 14 | 9.93 | 29.63 | 39.55 | 33.53 | -1.49 | 4,215 |
| 20261223/09 | 23 | 4 | 1.48 | 2.52 | 4.00 | 3.12 | -1.05 | 4,169 |
| 20261223/09 | 29 | 5 | 8.17 | -4.83 | 3.34 | -1.41 | -0.60 | 4,242 |
| 20261223/10 | 27 | 15 | 7.34 | -36.76 | -29.42 | -33.82 | -9.29 | 4,089 |
| 20261223/11 | 31 | 13 | 8.30 | -1.50 | 6.80 | 1.95 | +0.68 | 4,093 |
| 20261223/12 | 26 | 7 | 8.37 | 6.04 | 14.41 | 9.52 | -1.56 | 4,138 |
| 20261223/13 | 31 | 7 | 8.57 | -12.26 | -3.69 | -8.48 | -23.50 | 4,153 |
| 20261223/14 | 29 | 18 | 6.56 | -50.60 | -44.04 | -47.71 | -1.11 | 4,229 |
| 20261223/14 | 31 | 13 | 4.82 | 3.42 | 8.24 | 5.66 | +0.17 | 4,052 |
| 20261223/15 | 32 | 29 | 10.87 | -52.64 | -41.77 | -47.83 | -1.89 | 3,999 |
| 20261223/16 | 32 | 29 | 11.17 | 5.51 | 16.67 | 10.43 | -2.14 | 4,004 |
| 20261223/17 | 32 | 8 | 11.54 | 2.71 | 14.25 | 8.04 | -1.87 | 3,954 |
| 20261223/18 | 35 | 7 | 11.90 | -1.45 | 10.45 | 4.01 | +1.77 | 3,970 |
| 20261223/19 | 35 | 18 | 11.91 | 0.81 | 12.73 | 5.82 | -0.87 | 3,980 |
| 20261223/19 | 25 | 1 | 0.48 | 0.67 | 1.15 | 0.88 | +4.00 | 3,986 |
| 20261223/20 | 36 | 13 | 9.31 | -27.98 | -18.67 | -23.98 | +0.46 | 3,933 |
| 20261223/21 | 36 | 29 | 16.73 | -1.13 | 15.60 | 6.14 | -1.19 | 3,867 |
| 20261223/22 | 40 | 21 | 12.29 | -42.25 | -29.97 | -37.02 | -0.44 | 3,816 |
| 20261223/23 | 29 | 17 | 12.40 | 33.53 | 45.93 | 39.21 | -2.09 | 3,846 |
| 20261224/00 | 29 | 15 | 14.26 | -42.09 | -27.83 | -35.26 | +0.84 | 3,806 |
| 20261224/01 | 27 | 8 | 5.86 | 6.80 | 12.66 | 9.39 | -0.30 | 3,903 |
| 20261224/01 | 31 | 11 | 7.30 | 6.78 | 14.08 | 9.82 | -3.71 | 3,803 |
| 20261224/02 | 29 | 14 | 9.28 | -35.56 | -26.28 | -31.70 | -1.18 | 4,076 |
| 20261224/03 | 32 | 1 | 8.41 | -9.13 | -0.72 | -5.67 | +1.00 | 4,050 |
| 20261224/04 | 32 | 17 | 10.18 | -9.21 | 0.97 | -4.37 | -0.81 | 4,097 |
| 20261224/05 | 31 | 27 | 10.50 | 19.36 | 29.86 | 24.01 | -1.09 | 4,129 |
| 20261224/06 | 31 | 8 | 7.78 | 10.26 | 18.04 | 13.56 | +0.77 | 4,193 |
| 20261224/10 | 26 | 0 | 0.20 | 7.03 | 7.23 | 7.10 | +nan | 4,200 |
| 20261224/11 | 32 | 10 | 8.48 | -21.34 | -12.86 | -17.59 | -3.95 | 4,091 |
| 20261224/12 | 32 | 18 | 9.27 | -17.70 | -8.43 | -13.77 | +0.24 | 4,026 |
| 20261224/13 | 30 | 15 | 6.53 | 7.46 | 13.99 | 10.12 | +0.22 | 4,125 |
| 20261224/14 | 32 | 17 | 7.48 | 12.86 | 20.35 | 16.16 | -2.55 | 4,125 |
| 20261224/15 | 33 | 16 | 8.24 | -42.29 | -34.06 | -38.86 | -3.99 | 4,135 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.07 | -117.05 | -101.98 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.74 | -69.58 | -67.84 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.29 | -74.98 | -53.69 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 75.58 | -129.22 | -53.64 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.38 | -49.54 | -46.16 |
| Will the highest temperature in Madrid be 12°C on December 22? | 1.03 | -37.98 | -36.95 |
| Will "Jingle Bell Rock - Bobby Helms" be the Billboard Hot 100 #2 song for the w | 11.28 | -46.42 | -35.14 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.65 | 54.71 | 57.36 |
| Will the highest temperature in London be 9°C on December 21? | 7.41 | 56.17 | 63.59 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.95 | 68.16 | 70.12 |
| Will 4 Jensen Huang affairs be reported by December 31? | 14.59 | 56.89 | 71.48 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will Spider-Man die in Avengers: Doomsday? | 11.80 | 74.07 | 85.87 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.32 | 104.65 | 108.97 |