# Paper trading: rewards bot, bankroll $10,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $5,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/16.

## Since start
- **Hours replayed:** 45 (45.2 h of data).
- **Reward:** $591.79 (pessimistic $241.86, optimistic $903.03).
- **Fill PnL** (marked to mid): $-576.63 on 1,050 fills, $26,563 traded.
- **Net:** $15.16, pessimistic $-334.77. That is about $8 per day (pessimistic $-178).
- **Hours with a positive net:** 25 of 45.

- **Open inventory now:** $2,448.49 across 63 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-96.63, pessimistic $-446.56. Inventory at liquidation $2,336.70 against $2,448.49 at mid.
- **Bankroll:** $10,000, fixed (profits not reinvested). Net since start = +0.15% (pessimistic -3.35%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 94 markets with about $11,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $339.96 (pessimistic $141.30, optimistic $506.67).
- **Fill PnL** (marked to mid): $-338.22 on 518 fills, $12,893 traded.
- **Net:** $1.74, pessimistic $-196.92. That is about $2 per day (pessimistic $-196).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 69 | 14 | 9.90 | -5.65 | 4.25 | -1.72 | -0.52 | 577 |
| 20261221/17 | 68 | 18 | 9.26 | -18.59 | -9.33 | -14.90 | -3.60 | 800 |
| 20261221/18 | 66 | 20 | 9.10 | -79.99 | -70.88 | -76.37 | -0.36 | 1,278 |
| 20261221/19 | 66 | 32 | 9.76 | 10.82 | 20.58 | 14.64 | -1.84 | 1,226 |
| 20261221/20 | 65 | 11 | 10.97 | -7.19 | 3.78 | -2.87 | -2.66 | 1,317 |
| 20261221/23 | 65 | 8 | 7.95 | 2.02 | 9.98 | 4.92 | -1.67 | 1,340 |
| 20261222/00 | 69 | 23 | 8.28 | -29.70 | -21.41 | -26.43 | -1.21 | 1,397 |
| 20261222/01 | 70 | 17 | 11.91 | 12.42 | 24.33 | 17.24 | -1.21 | 1,469 |
| 20261222/02 | 70 | 20 | 9.12 | -5.40 | 3.71 | -1.75 | -2.33 | 1,560 |
| 20261222/03 | 70 | 27 | 10.59 | 5.37 | 15.96 | 9.76 | -0.84 | 1,700 |
| 20261222/04 | 71 | 25 | 10.46 | -5.51 | 4.95 | -1.37 | -1.21 | 2,234 |
| 20261222/05 | 70 | 53 | 15.19 | -33.74 | -18.55 | -27.73 | -2.50 | 2,527 |
| 20261222/06 | 65 | 21 | 14.90 | -7.59 | 7.31 | -1.29 | +0.32 | 2,286 |
| 20261222/07 | 67 | 16 | 13.17 | -1.25 | 11.93 | 3.87 | -1.94 | 2,211 |
| 20261222/08 | 71 | 22 | 12.73 | -15.71 | -2.98 | -11.00 | -0.41 | 2,269 |
| 20261222/09 | 68 | 13 | 11.55 | -3.46 | 8.09 | 0.85 | -0.61 | 2,648 |
| 20261222/10 | 63 | 40 | 15.18 | 27.79 | 42.98 | 33.90 | -0.35 | 2,226 |
| 20261222/11 | 64 | 29 | 15.25 | -23.20 | -7.95 | -17.33 | -0.43 | 2,470 |
| 20261222/12 | 64 | 21 | 18.91 | -24.86 | -5.96 | -17.05 | -1.62 | 2,520 |
| 20261222/13 | 66 | 61 | 16.00 | -44.19 | -28.19 | -36.96 | -1.32 | 2,648 |
| 20261222/14 | 67 | 41 | 11.64 | 9.19 | 20.83 | 13.74 | -0.27 | 2,683 |
| 20261222/15 | 69 | 22 | 8.05 | -42.21 | -34.15 | -39.01 | -2.37 | 2,772 |
| 20261222/16 | 72 | 40 | 17.21 | 3.95 | 21.15 | 11.11 | -0.98 | 2,950 |
| 20261222/17 | 83 | 29 | 27.18 | -28.95 | -1.77 | -16.49 | -0.56 | 3,313 |
| 20261222/18 | 80 | 31 | 27.48 | -39.33 | -11.85 | -27.89 | -1.92 | 3,328 |
| 20261222/19 | 76 | 38 | 21.67 | -29.99 | -8.32 | -20.47 | -3.38 | 3,107 |
| 20261222/20 | 77 | 22 | 15.64 | 12.85 | 28.49 | 19.49 | +0.03 | 3,129 |
| 20261222/21 | 82 | 12 | 13.92 | 18.69 | 32.61 | 24.28 | -0.26 | 2,930 |
| 20261222/22 | 82 | 31 | 13.11 | 18.61 | 31.72 | 24.07 | -1.97 | 3,008 |
| 20261222/23 | 81 | 45 | 16.97 | -23.66 | -6.69 | -15.99 | -0.48 | 3,183 |
| 20261223/00 | 81 | 19 | 13.31 | -12.84 | 0.48 | -7.39 | -0.29 | 3,196 |
| 20261223/01 | 81 | 22 | 14.31 | -66.62 | -52.31 | -60.85 | -2.69 | 3,334 |
| 20261223/02 | 82 | 26 | 6.70 | 13.88 | 20.58 | 16.51 | +0.01 | 3,023 |
| 20261223/03 | 85 | 2 | 3.68 | 6.07 | 9.75 | 7.55 | -7.25 | 3,026 |
| 20261223/04 | 84 | 21 | 12.69 | 36.19 | 48.88 | 41.07 | -0.79 | 2,758 |
| 20261223/05 | 83 | 32 | 14.93 | -63.15 | -48.22 | -58.41 | -1.36 | 3,007 |
| 20261223/06 | 82 | 30 | 17.14 | -62.01 | -44.87 | -54.77 | -0.62 | 2,706 |
| 20261223/07 | 89 | 17 | 12.28 | -33.83 | -21.54 | -28.89 | -1.97 | 2,548 |
| 20261223/08 | 91 | 14 | 14.12 | 35.93 | 50.05 | 41.97 | -1.37 | 2,293 |
| 20261223/09 | 91 | 12 | 10.92 | -0.43 | 10.49 | 3.95 | -1.02 | 2,354 |
| 20261223/10 | 94 | 9 | 14.47 | -2.12 | 12.34 | 3.90 | -2.25 | 2,366 |
| 20261223/11 | 93 | 12 | 13.33 | 6.13 | 19.45 | 11.57 | -4.09 | 2,392 |
| 20261223/12 | 94 | 12 | 11.84 | -21.04 | -9.20 | -16.09 | -2.03 | 2,370 |
| 20261223/13 | 93 | 13 | 10.52 | -12.51 | -1.99 | -8.11 | -5.96 | 2,436 |
| 20261223/14 | 94 | 7 | 8.49 | -51.82 | -43.33 | -48.05 | -3.26 | 2,448 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic have the best AI model at the end of December 2026? | 0.31 | -57.86 | -57.55 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 10.39 | -45.64 | -35.25 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.20 | -46.85 | -34.65 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.24 | -26.82 | -21.58 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 2.80 | -20.11 | -17.31 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between 0.1% and 0.3%? | 4.17 | -18.00 | -13.83 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 11.02 | -23.96 | -12.94 |
| Will the average Ornn H100 rental price in January 2027 be above $2.90? | 3.77 | -16.52 | -12.76 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 7.12 | 10.52 | 17.64 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 7.64 | 10.27 | 17.91 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 22.01 | -3.38 | 18.63 |
| US x Iran effective ceasefire continues through December 25, 2026? | 8.74 | 11.45 | 20.19 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 6.42 | 14.26 | 20.68 |
| O/U 7.5 Rounds | 21.83 | -0.74 | 21.09 |
| Will Spider-Man die in Avengers: Doomsday? | 1.10 | 21.94 | 23.04 |
| Will Variational launch a token by December 31, 2026? | 11.22 | 24.58 | 35.80 |