# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 54 (46.3 h of data).
- **Reward:** $776.82 (pessimistic $362.17, optimistic $1,003.50).
- **Fill PnL** (marked to mid): $-104.52 on 1,739 fills, $24,932 traded.
- **Net:** $672.31, pessimistic $257.65. That is about $348 per day (pessimistic $134).
- **Hours with a positive net:** 39 of 54.

- **Open inventory now:** $3,688.50 across 122 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $376.41, pessimistic $-38.25. Inventory at liquidation $3,392.60 against $3,688.50 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +13.45% (pessimistic +5.15%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 38 markets with about $4,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $291.41 (pessimistic $126.41, optimistic $401.37).
- **Fill PnL** (marked to mid): $-51.23 on 589 fills, $10,534 traded.
- **Net:** $240.18, pessimistic $75.19. That is about $284 per day (pessimistic $89).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/03 | 29 | 27 | 20.39 | 69.24 | 89.64 | 77.93 | -2.76 | 1,533 |
| 20261221/04 | 31 | 26 | 12.05 | -1.38 | 10.68 | 4.05 | -1.43 | 1,382 |
| 20261221/04 | 35 | 39 | 5.84 | 2.23 | 8.07 | 5.24 | -2.44 | 1,401 |
| 20261221/05 | 37 | 68 | 22.51 | -8.53 | 13.99 | 1.81 | -0.11 | 1,769 |
| 20261221/06 | 32 | 67 | 17.69 | -15.30 | 2.39 | -6.14 | -2.62 | 2,149 |
| 20261221/07 | 29 | 81 | 17.96 | 29.96 | 47.92 | 38.69 | -1.97 | 2,114 |
| 20261221/08 | 27 | 43 | 13.87 | -64.35 | -50.49 | -58.10 | -1.85 | 2,300 |
| 20261221/09 | 28 | 26 | 16.14 | -5.52 | 10.63 | 2.44 | +0.08 | 2,384 |
| 20261221/10 | 20 | 2 | 1.15 | 11.58 | 12.73 | 12.12 | -1.00 | 2,400 |
| 20261221/10 | 37 | 40 | 25.51 | -2.76 | 22.75 | 11.28 | -0.96 | 2,510 |
| 20261221/11 | 22 | 21 | 12.89 | 20.18 | 33.07 | 26.46 | -2.19 | 2,550 |
| 20261221/12 | 27 | 42 | 15.44 | -4.16 | 11.29 | 4.88 | +0.12 | 2,547 |
| 20261221/13 | 29 | 102 | 15.60 | -6.19 | 9.40 | 1.44 | -0.59 | 2,714 |
| 20261221/14 | 28 | 52 | 19.25 | -19.56 | -0.30 | -10.85 | -0.58 | 2,852 |
| 20261221/15 | 20 | 16 | 9.59 | 11.47 | 21.06 | 15.86 | -1.86 | 2,809 |
| 20261221/15 | 27 | 16 | 9.57 | -221.98 | -212.41 | -216.37 | +0.32 | 2,724 |
| 20261221/16 | 29 | 47 | 14.62 | 10.27 | 24.89 | 16.45 | -5.90 | 2,641 |
| 20261221/17 | 29 | 42 | 18.39 | -42.33 | -23.93 | -33.34 | -1.73 | 2,609 |
| 20261221/18 | 27 | 56 | 11.80 | 101.75 | 113.55 | 107.70 | -0.58 | 2,763 |
| 20261221/19 | 27 | 111 | 14.17 | 116.90 | 131.08 | 124.18 | -1.30 | 3,003 |
| 20261221/20 | 26 | 39 | 18.76 | 1.58 | 20.34 | 11.41 | -1.22 | 2,925 |
| 20261221/23 | 18 | 6 | 7.31 | -26.13 | -18.83 | -23.33 | -1.62 | 2,867 |
| 20261222/00 | 25 | 20 | 15.91 | -21.33 | -5.42 | -14.74 | -1.47 | 2,971 |
| 20261222/01 | 23 | 15 | 15.14 | -18.09 | -2.94 | -11.34 | -1.62 | 3,061 |
| 20261222/02 | 21 | 12 | 12.77 | -6.53 | 6.24 | -0.60 | -0.76 | 3,162 |
| 20261222/03 | 23 | 13 | 17.96 | -4.91 | 13.05 | 1.70 | -0.85 | 3,125 |
| 20261222/04 | 20 | 6 | 6.21 | 33.90 | 40.10 | 36.04 | -2.32 | 3,192 |
| 20261222/04 | 24 | 11 | 4.04 | 29.73 | 33.76 | 31.48 | -0.14 | 3,202 |
| 20261222/05 | 28 | 75 | 15.44 | -42.48 | -27.03 | -35.60 | -3.82 | 3,350 |
| 20261222/06 | 28 | 38 | 22.35 | 49.74 | 72.09 | 59.02 | -0.82 | 3,491 |
| 20261222/07 | 22 | 8 | 11.07 | 41.64 | 52.71 | 46.17 | -2.16 | 3,525 |
| 20261222/08 | 22 | 17 | 12.72 | 10.20 | 22.92 | 14.62 | -1.66 | 3,484 |
| 20261222/09 | 20 | 18 | 7.68 | 1.03 | 8.70 | 3.90 | -1.12 | 3,554 |
| 20261222/10 | 19 | 4 | 2.34 | 0.72 | 3.06 | 1.70 | -0.06 | 3,569 |
| 20261222/10 | 23 | 44 | 11.19 | -4.24 | 6.95 | 0.53 | -1.32 | 3,732 |
| 20261222/11 | 22 | 39 | 11.81 | -15.04 | -3.23 | -9.33 | -0.23 | 3,653 |
| 20261222/12 | 29 | 27 | 14.59 | -56.07 | -41.48 | -49.00 | -3.48 | 3,797 |
| 20261222/13 | 28 | 32 | 13.71 | -15.01 | -1.29 | -8.54 | -0.97 | 3,753 |
| 20261222/14 | 31 | 36 | 13.17 | 1.94 | 15.11 | 7.87 | -1.56 | 3,670 |
| 20261222/15 | 26 | 10 | 9.30 | 2.44 | 11.74 | 6.85 | +1.76 | 3,679 |
| 20261222/15 | 30 | 10 | 6.96 | 1.60 | 8.56 | 4.52 | -5.44 | 3,810 |
| 20261222/16 | 32 | 33 | 15.74 | 23.32 | 39.06 | 30.04 | -1.24 | 3,842 |
| 20261222/17 | 35 | 30 | 17.35 | 10.27 | 27.62 | 18.39 | -1.10 | 3,698 |
| 20261222/18 | 34 | 25 | 15.85 | -28.47 | -12.62 | -21.75 | -3.95 | 3,594 |
| 20261222/19 | 34 | 40 | 16.76 | -64.41 | -47.65 | -56.93 | -3.81 | 3,517 |
| 20261222/20 | 34 | 15 | 15.56 | 1.44 | 17.01 | 8.43 | +0.21 | 3,414 |
| 20261222/20 | 34 | 1 | 0.28 | -10.78 | -10.50 | -10.65 | +1.25 | 3,402 |
| 20261222/21 | 38 | 45 | 16.55 | -11.26 | 5.29 | -3.68 | -0.88 | 3,688 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.81 | -69.58 | -67.77 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 13.80 | -69.55 | -55.75 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.53 | -72.04 | -50.52 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will the highest temperature in Madrid be 12°C on December 22? | 0.74 | -37.98 | -37.24 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 18.43 | -50.72 | -32.28 |
| Will Donald Trump post 80-99 Truth Social posts from December 15 to December 22, | 12.04 | -31.64 | -19.60 |
| Will "Ultimate Christmas - Bing Crosby" be the Billboard 200 #1 album for the we | 7.01 | 35.21 | 42.23 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.96 | 20.12 | 51.08 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will Spider-Man die in Avengers: Doomsday? | 12.20 | 51.28 | 63.48 |
| Will the highest temperature in London be 9°C on December 21? | 7.90 | 59.35 | 67.26 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.15 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.43 | 107.39 | 111.82 |