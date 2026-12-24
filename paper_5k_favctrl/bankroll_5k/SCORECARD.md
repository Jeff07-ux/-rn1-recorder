# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 97 (83.3 h of data).
- **Reward:** $1,205.04 (pessimistic $546.47, optimistic $1,608.02).
- **Fill PnL** (marked to mid): $-602.36 on 2,577 fills, $38,262 traded.
- **Net:** $602.69, pessimistic $-55.89. That is about $174 per day (pessimistic $-16).
- **Hours with a positive net:** 61 of 97.

- **Open inventory now:** $3,978.26 across 156 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $275.05, pessimistic $-383.53. Inventory at liquidation $3,650.62 against $3,978.26 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +12.05% (pessimistic -1.12%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 39 markets with about $4,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.1 h of data).
- **Reward:** $230.14 (pessimistic $100.78, optimistic $312.75).
- **Fill PnL** (marked to mid): $-185.86 on 362 fills, $6,814 traded.
- **Net:** $44.28, pessimistic $-85.08. That is about $53 per day (pessimistic $-101).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/20 | 34 | 1 | 0.33 | -11.13 | -10.80 | -10.97 | +1.25 | 3,391 |
| 20261222/21 | 38 | 47 | 17.95 | -41.34 | -23.39 | -33.07 | -1.79 | 3,690 |
| 20261222/22 | 33 | 37 | 16.99 | -19.25 | -2.26 | -11.59 | -1.26 | 3,815 |
| 20261222/23 | 35 | 35 | 17.45 | -19.00 | -1.55 | -10.81 | -1.17 | 3,736 |
| 20261223/00 | 42 | 17 | 15.57 | -7.85 | 7.72 | -0.96 | -0.89 | 3,653 |
| 20261223/01 | 27 | 14 | 9.37 | -21.11 | -11.74 | -17.43 | -1.16 | 3,636 |
| 20261223/02 | 32 | 8 | 5.57 | -3.69 | 1.88 | -1.36 | -1.53 | 3,694 |
| 20261223/03 | 28 | 0 | 3.63 | -23.36 | -19.73 | -21.79 | +nan | 3,671 |
| 20261223/04 | 32 | 16 | 11.55 | 30.57 | 42.13 | 35.27 | -0.30 | 3,789 |
| 20261223/05 | 23 | 24 | 13.86 | -39.27 | -25.41 | -33.59 | -0.52 | 3,887 |
| 20261223/06 | 25 | 37 | 17.91 | -60.58 | -42.67 | -51.78 | -2.25 | 3,921 |
| 20261223/07 | 30 | 36 | 11.35 | -4.61 | 6.75 | 0.15 | -0.23 | 3,798 |
| 20261223/08 | 33 | 19 | 11.90 | 58.63 | 70.54 | 63.73 | -1.27 | 3,870 |
| 20261223/09 | 27 | 1 | 1.65 | -3.40 | -1.75 | -2.69 | -0.40 | 3,907 |
| 20261223/09 | 30 | 9 | 8.97 | 15.22 | 24.19 | 18.98 | -0.18 | 3,883 |
| 20261223/10 | 30 | 14 | 10.33 | -29.98 | -19.65 | -25.56 | -16.60 | 3,837 |
| 20261223/11 | 35 | 29 | 12.36 | -26.53 | -14.17 | -21.14 | -1.34 | 3,907 |
| 20261223/12 | 29 | 22 | 12.34 | 3.20 | 15.53 | 8.47 | -1.97 | 3,890 |
| 20261223/13 | 37 | 21 | 11.57 | -15.03 | -3.46 | -9.79 | -12.29 | 3,963 |
| 20261223/14 | 33 | 19 | 7.40 | -43.33 | -35.94 | -40.28 | +0.45 | 4,051 |
| 20261223/14 | 36 | 20 | 6.04 | 18.47 | 24.51 | 21.16 | +0.34 | 3,831 |
| 20261223/15 | 37 | 34 | 11.47 | -48.63 | -37.17 | -43.45 | -3.86 | 3,780 |
| 20261223/16 | 37 | 52 | 12.58 | 33.25 | 45.83 | 38.90 | -3.34 | 3,849 |
| 20261223/17 | 37 | 9 | 12.37 | -3.96 | 8.41 | 1.91 | -2.64 | 3,822 |
| 20261223/18 | 40 | 6 | 12.72 | -4.10 | 8.63 | 1.78 | +1.75 | 3,793 |
| 20261223/19 | 37 | 21 | 13.03 | 12.59 | 25.61 | 18.13 | -0.18 | 3,677 |
| 20261223/19 | 28 | 1 | 0.74 | 0.67 | 1.41 | 1.03 | +4.00 | 3,682 |
| 20261223/20 | 40 | 16 | 14.37 | -45.11 | -30.74 | -38.75 | +0.08 | 3,709 |
| 20261223/21 | 41 | 43 | 22.56 | 9.77 | 32.34 | 19.65 | -0.80 | 3,676 |
| 20261223/22 | 44 | 24 | 11.29 | -38.52 | -27.23 | -33.75 | -1.50 | 3,630 |
| 20261223/23 | 35 | 10 | 14.75 | 30.09 | 44.84 | 36.82 | -3.08 | 3,722 |
| 20261224/00 | 32 | 15 | 13.75 | -43.76 | -30.02 | -37.35 | +0.85 | 3,690 |
| 20261224/01 | 29 | 3 | 5.62 | 0.95 | 6.56 | 3.48 | +0.39 | 3,699 |
| 20261224/01 | 34 | 13 | 8.62 | -4.29 | 4.33 | -0.48 | -2.28 | 3,647 |
| 20261224/02 | 33 | 11 | 12.40 | -24.61 | -12.21 | -18.96 | -1.34 | 3,817 |
| 20261224/03 | 37 | 1 | 12.40 | -1.36 | 11.04 | 3.91 | +1.00 | 3,799 |
| 20261224/04 | 37 | 17 | 11.15 | -10.00 | 1.15 | -4.95 | -0.76 | 3,806 |
| 20261224/05 | 34 | 28 | 8.92 | 12.29 | 21.21 | 15.94 | -2.12 | 3,853 |
| 20261224/06 | 36 | 10 | 8.37 | 2.40 | 10.77 | 6.04 | +0.52 | 3,912 |
| 20261224/10 | 27 | 0 | 0.34 | 23.51 | 23.85 | 23.67 | +nan | 3,936 |
| 20261224/11 | 34 | 13 | 9.62 | -14.18 | -4.56 | -9.97 | -3.21 | 3,850 |
| 20261224/12 | 36 | 12 | 9.10 | -17.48 | -8.38 | -13.36 | +0.46 | 3,800 |
| 20261224/13 | 34 | 19 | 5.57 | -1.64 | 3.94 | 0.45 | -0.42 | 3,842 |
| 20261224/14 | 34 | 12 | 6.86 | 13.04 | 19.90 | 16.06 | -2.09 | 3,849 |
| 20261224/15 | 38 | 17 | 7.35 | -48.56 | -41.20 | -45.55 | -2.96 | 4,090 |
| 20261224/16 | 32 | 15 | 4.51 | -8.92 | -4.40 | -6.79 | -0.71 | 4,060 |
| 20261224/16 | 35 | 17 | 7.36 | 27.26 | 34.62 | 30.08 | +0.31 | 3,914 |
| 20261224/17 | 39 | 38 | 8.72 | -55.89 | -47.17 | -52.21 | -1.52 | 3,978 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.47 | -100.23 | -84.76 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 69.17 | -145.93 | -76.75 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.77 | -69.58 | -67.81 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.26 | -78.28 | -56.02 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.16 | -72.04 | -55.88 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 12.48 | -50.52 | -38.04 |
| Will "Avengers: Doomsday" gross at least $130M on its 2nd weekend? | 14.99 | 41.16 | 56.15 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will 4 Jensen Huang affairs be reported by December 31? | 14.89 | 48.87 | 63.76 |
| Will the highest temperature in London be 9°C on December 21? | 7.77 | 59.35 | 67.13 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.16 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.41 | 107.39 | 111.80 |