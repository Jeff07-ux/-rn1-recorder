# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 23 (20.2 h of data).
- **Reward:** $340.43 (pessimistic $163.78, optimistic $421.52).
- **Fill PnL** (marked to mid): $-139.67 on 967 fills, $11,590 traded.
- **Net:** $200.76, pessimistic $24.10. That is about $238 per day (pessimistic $29).
- **Hours with a positive net:** 18 of 23.

- **Open inventory now:** $2,875.68 across 76 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $20.20, pessimistic $-156.46. Inventory at liquidation $2,695.12 against $2,875.68 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +4.02% (pessimistic +0.48%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 29 markets with about $3,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 23 (20.2 h of data).
- **Reward:** $340.43 (pessimistic $163.78, optimistic $421.52).
- **Fill PnL** (marked to mid): $-139.67 on 967 fills, $11,590 traded.
- **Net:** $200.76, pessimistic $24.10. That is about $238 per day (pessimistic $29).
- **Hours with a positive net:** 18 of 23.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 15 | 24 | 21.67 | 7.53 | 29.20 | 15.96 | -0.43 | 216 |
| 20261221/01 | 23 | 38 | 16.38 | -15.90 | 0.48 | -8.60 | +0.19 | 579 |
| 20261221/02 | 30 | 29 | 14.79 | -22.40 | -7.61 | -16.26 | -2.19 | 807 |
| 20261221/03 | 29 | 34 | 16.91 | 111.48 | 128.39 | 118.11 | -3.74 | 1,224 |
| 20261221/04 | 33 | 25 | 11.69 | 9.84 | 21.53 | 14.97 | -1.45 | 1,196 |
| 20261221/04 | 36 | 37 | 5.40 | 0.02 | 5.42 | 2.79 | -2.34 | 1,206 |
| 20261221/05 | 38 | 65 | 21.39 | -0.08 | 21.31 | 9.51 | -0.03 | 1,562 |
| 20261221/06 | 32 | 64 | 16.82 | -28.19 | -11.37 | -19.64 | -2.63 | 2,036 |
| 20261221/07 | 30 | 77 | 17.53 | -11.73 | 5.80 | -3.34 | -1.97 | 1,953 |
| 20261221/08 | 28 | 43 | 13.41 | -68.79 | -55.38 | -62.76 | -1.94 | 2,135 |
| 20261221/09 | 28 | 25 | 18.12 | -13.30 | 4.82 | -2.75 | +0.09 | 2,283 |
| 20261221/10 | 21 | 2 | 1.09 | 11.68 | 12.77 | 12.20 | -1.00 | 2,300 |
| 20261221/10 | 38 | 35 | 21.97 | -15.30 | 6.66 | -2.84 | -1.51 | 2,401 |
| 20261221/11 | 23 | 21 | 12.54 | 21.91 | 34.45 | 27.91 | -2.19 | 2,443 |
| 20261221/12 | 30 | 39 | 15.70 | -4.25 | 11.45 | 4.82 | +0.17 | 2,326 |
| 20261221/13 | 31 | 80 | 14.66 | -8.44 | 6.22 | -1.37 | -0.68 | 2,578 |
| 20261221/14 | 31 | 43 | 20.39 | -9.37 | 11.02 | -0.15 | -0.25 | 2,705 |
| 20261221/15 | 24 | 15 | 11.71 | 9.00 | 20.72 | 14.20 | -1.79 | 2,653 |
| 20261221/15 | 28 | 18 | 10.34 | -250.01 | -239.67 | -243.97 | +0.42 | 2,631 |
| 20261221/16 | 31 | 48 | 14.99 | 16.08 | 31.07 | 22.59 | -5.84 | 2,547 |
| 20261221/17 | 30 | 40 | 18.85 | -30.53 | -11.68 | -20.55 | -1.67 | 2,523 |
| 20261221/18 | 29 | 55 | 10.28 | 84.25 | 94.53 | 89.40 | -0.65 | 2,665 |
| 20261221/19 | 29 | 110 | 13.80 | 66.81 | 80.61 | 73.86 | -1.31 | 2,876 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.70 | -68.87 | -67.17 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 15.72 | -72.39 | -56.67 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.53 | -57.01 | -56.48 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 21.90 | -77.41 | -55.51 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 10.96 | -49.02 | -38.07 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.41 | -23.05 | -20.64 |
| Will the highest temperature in Atlanta be between 62°F and 63°F on December 21? | 1.87 | -19.36 | -17.50 |
| Will Spider-Man die in Avengers: Doomsday? | 6.77 | 22.95 | 29.72 |
| Will the highest temperature in London be 10°C on December 21? | 1.62 | 29.40 | 31.02 |
| Will the highest temperature in Helsinki be 6°C on December 21? | 7.00 | 29.44 | 36.45 |
| Will the highest temperature in Helsinki be 5°C on December 21? | 6.95 | 31.03 | 37.99 |
| Will the highest temperature in London be 9°C on December 21? | 6.14 | 48.17 | 54.31 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 3.96 | 71.33 | 75.29 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |