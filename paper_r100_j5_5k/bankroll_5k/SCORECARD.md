# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 141 (120.8 h of data).
- **Reward:** $982.81 (pessimistic $399.95, optimistic $1,483.74).
- **Fill PnL** (marked to mid): $-791.83 on 1,985 fills, $45,724 traded.
- **Net:** $190.98, pessimistic $-391.87. That is about $38 per day (pessimistic $-78).
- **Hours with a positive net:** 80 of 141.

- **Open inventory now:** $3,372.23 across 103 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $50.45, pessimistic $-532.40. Inventory at liquidation $3,231.70 against $3,372.23 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.82% (pessimistic -7.84%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 50 markets with about $5,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $127.99 (pessimistic $50.61, optimistic $182.98).
- **Fill PnL** (marked to mid): $-211.10 on 385 fills, $7,630 traded.
- **Net:** $-83.12, pessimistic $-160.49. That is about $-96 per day (pessimistic $-186).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/05 | 52 | 34 | 12.81 | -73.52 | -60.71 | -68.33 | -3.03 | 3,299 |
| 20261223/06 | 48 | 30 | 13.45 | -44.18 | -30.74 | -39.05 | -1.89 | 3,350 |
| 20261223/07 | 48 | 15 | 8.62 | -16.03 | -7.41 | -12.64 | -1.65 | 3,419 |
| 20261223/08 | 48 | 13 | 10.50 | 26.95 | 37.45 | 31.31 | -0.98 | 3,312 |
| 20261223/09 | 44 | 4 | 1.75 | -5.46 | -3.71 | -4.72 | -1.05 | 3,258 |
| 20261223/09 | 47 | 10 | 7.07 | -3.48 | 3.59 | -0.58 | -0.24 | 3,394 |
| 20261223/10 | 50 | 11 | 10.30 | -6.27 | 4.03 | -1.74 | -1.94 | 3,320 |
| 20261223/11 | 49 | 6 | 9.14 | -4.02 | 5.12 | 0.03 | +0.85 | 3,327 |
| 20261223/12 | 49 | 8 | 9.24 | 11.87 | 21.11 | 15.73 | -0.48 | 3,431 |
| 20261223/13 | 55 | 8 | 7.64 | -15.26 | -7.62 | -12.23 | -11.24 | 3,356 |
| 20261223/14 | 55 | 4 | 5.00 | -41.99 | -36.98 | -39.90 | +0.55 | 3,437 |
| 20261223/14 | 53 | 16 | 3.66 | -18.45 | -14.79 | -16.87 | -0.27 | 3,317 |
| 20261223/15 | 55 | 26 | 9.42 | -58.96 | -49.54 | -55.10 | -2.58 | 3,252 |
| 20261223/16 | 56 | 14 | 8.35 | -6.63 | 1.73 | -3.34 | -3.93 | 3,226 |
| 20261223/17 | 57 | 12 | 8.58 | 100.31 | 108.89 | 103.68 | -2.39 | 3,330 |
| 20261223/18 | 54 | 15 | 8.13 | -18.58 | -10.46 | -15.38 | -2.28 | 3,380 |
| 20261223/19 | 58 | 13 | 7.59 | -1.97 | 5.62 | 0.92 | +0.57 | 3,377 |
| 20261223/19 | 54 | 0 | 0.20 | 0.71 | 0.91 | 0.78 | +nan | 3,378 |
| 20261223/20 | 56 | 6 | 6.62 | -9.57 | -2.95 | -7.11 | +0.23 | 3,296 |
| 20261223/21 | 59 | 10 | 11.46 | -10.45 | 1.02 | -6.08 | -1.65 | 3,355 |
| 20261223/22 | 57 | 16 | 8.35 | 4.72 | 13.07 | 7.95 | -1.24 | 3,479 |
| 20261223/23 | 58 | 10 | 7.30 | -10.13 | -2.83 | -7.43 | +0.30 | 3,485 |
| 20261224/00 | 57 | 34 | 7.20 | -9.97 | -2.78 | -7.28 | +1.12 | 3,373 |
| 20261224/01 | 53 | 4 | 2.75 | -15.78 | -13.04 | -14.69 | +0.29 | 3,328 |
| 20261224/01 | 55 | 8 | 3.54 | -11.78 | -8.25 | -10.40 | -2.72 | 3,389 |
| 20261224/02 | 54 | 7 | 10.76 | -22.20 | -11.44 | -17.67 | -1.36 | 3,265 |
| 20261224/03 | 55 | 5 | 6.76 | 3.88 | 10.63 | 6.73 | +0.82 | 3,387 |
| 20261224/04 | 60 | 16 | 6.91 | -4.58 | 2.34 | -1.97 | -1.21 | 3,382 |
| 20261224/05 | 58 | 14 | 7.19 | -47.27 | -40.09 | -44.28 | -1.80 | 3,351 |
| 20261224/06 | 57 | 16 | 8.25 | 21.60 | 29.85 | 24.89 | -0.47 | 3,472 |
| 20261224/10 | 51 | 0 | 0.15 | -27.75 | -27.60 | -27.69 | +nan | 3,445 |
| 20261224/11 | 53 | 21 | 4.52 | -3.55 | 0.97 | -1.88 | -1.12 | 3,486 |
| 20261224/12 | 55 | 17 | 4.55 | 5.37 | 9.92 | 7.04 | +0.35 | 3,427 |
| 20261224/13 | 56 | 20 | 4.57 | 18.55 | 23.11 | 20.43 | -1.81 | 3,395 |
| 20261224/14 | 57 | 20 | 8.41 | -11.51 | -3.10 | -8.03 | -2.30 | 3,383 |
| 20261224/15 | 53 | 15 | 8.11 | 0.91 | 9.02 | 3.78 | -0.43 | 3,164 |
| 20261224/16 | 53 | 56 | 3.68 | -18.45 | -14.77 | -17.14 | +0.41 | 3,213 |
| 20261224/16 | 55 | 13 | 5.03 | -5.17 | -0.13 | -3.70 | +0.15 | 3,369 |
| 20261224/17 | 56 | 18 | 5.35 | -17.44 | -12.10 | -15.11 | -0.69 | 3,394 |
| 20261224/18 | 56 | 17 | 3.77 | 18.42 | 22.19 | 19.85 | +0.66 | 3,404 |
| 20261224/19 | 53 | 13 | 7.61 | -17.37 | -9.76 | -14.34 | -7.30 | 3,387 |
| 20261224/20 | 54 | 22 | 6.07 | -17.09 | -11.03 | -14.71 | +1.27 | 3,583 |
| 20261224/21 | 58 | 10 | 5.82 | -0.22 | 5.60 | 2.07 | +1.15 | 3,547 |
| 20261224/21 | 54 | 6 | 1.02 | 1.17 | 2.19 | 1.59 | -0.26 | 3,537 |
| 20261224/22 | 56 | 43 | 5.95 | 51.18 | 57.12 | 54.00 | -6.13 | 3,678 |
| 20261224/23 | 49 | 3 | 2.95 | 21.62 | 24.56 | 22.71 | -1.10 | 3,635 |
| 20261225/00 | 49 | 19 | 3.11 | -153.76 | -150.65 | -152.53 | -1.12 | 3,413 |
| 20261225/01 | 50 | 6 | 3.94 | 4.34 | 8.28 | 5.87 | -2.74 | 3,372 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Variational launch a token by December 31, 2026? | 16.66 | -128.23 | -111.57 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.88 | -62.44 | -51.55 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Trump veto the chip export bill? | 17.06 | -56.13 | -39.07 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 3.45 | -42.40 | -38.95 |
| Will the median home value in the US be less than $403,000 on December 31? | 9.49 | -46.23 | -36.73 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 10.79 | -42.70 | -31.91 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 7.29 | -38.49 | -31.20 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 18.25 | 13.89 | 32.15 |
| O/U 7.5 Rounds | 26.07 | 14.96 | 41.02 |
| Will Jake Paul win by decision? | 7.42 | 36.63 | 44.05 |
| Will Paul vs. Doumbe go the distance? | 4.13 | 41.45 | 45.59 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 12.57 | 34.12 | 46.70 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 2.86 | 51.30 | 54.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 22.07 | 47.79 | 69.86 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 18.90 | 63.29 | 82.19 |