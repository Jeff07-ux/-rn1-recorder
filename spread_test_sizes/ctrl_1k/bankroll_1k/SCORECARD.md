# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/16.

## Since start
- **Hours replayed:** 45 (45.2 h of data).
- **Reward:** $199.44 (pessimistic $82.10, optimistic $296.95).
- **Fill PnL** (marked to mid): $-228.11 on 434 fills, $9,549 traded.
- **Net:** $-28.66, pessimistic $-146.00. That is about $-15 per day (pessimistic $-77).
- **Hours with a positive net:** 20 of 45.

- **Open inventory now:** $406.98 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-65.51, pessimistic $-182.85. Inventory at liquidation $370.13 against $406.98 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.87% (pessimistic -14.60%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $109.84 (pessimistic $45.35, optimistic $163.99).
- **Fill PnL** (marked to mid): $-60.06 on 230 fills, $4,983 traded.
- **Net:** $49.78, pessimistic $-14.71. That is about $49 per day (pessimistic $-15).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 8 | 8 | 4.89 | -3.57 | 1.32 | -1.53 | -2.34 | 34 |
| 20261221/17 | 8 | 2 | 6.28 | -11.27 | -4.99 | -8.21 | -20.83 | 67 |
| 20261221/18 | 7 | 2 | 3.63 | -3.54 | 0.08 | -2.09 | +1.48 | 125 |
| 20261221/19 | 8 | 7 | 3.61 | 9.46 | 13.07 | 10.85 | -0.71 | 198 |
| 20261221/20 | 8 | 8 | 5.40 | -5.69 | -0.30 | -3.49 | -1.10 | 296 |
| 20261221/23 | 11 | 5 | 5.00 | -23.13 | -18.14 | -21.32 | -0.20 | 363 |
| 20261222/00 | 9 | 6 | 4.81 | -7.30 | -2.49 | -5.49 | -0.57 | 317 |
| 20261222/01 | 9 | 13 | 5.44 | -6.20 | -0.76 | -4.14 | -1.73 | 431 |
| 20261222/02 | 12 | 6 | 3.38 | -16.16 | -12.78 | -14.90 | +0.58 | 474 |
| 20261222/03 | 12 | 9 | 4.82 | -7.87 | -3.05 | -5.72 | +0.51 | 462 |
| 20261222/04 | 12 | 9 | 2.69 | 1.60 | 4.29 | 2.63 | -3.76 | 573 |
| 20261222/05 | 13 | 16 | 4.49 | 11.64 | 16.13 | 13.47 | -4.89 | 550 |
| 20261222/06 | 10 | 4 | 5.85 | 3.19 | 9.04 | 5.93 | +0.07 | 528 |
| 20261222/07 | 11 | 7 | 4.09 | -33.46 | -29.37 | -31.83 | -3.31 | 456 |
| 20261222/08 | 12 | 11 | 4.39 | -13.61 | -9.22 | -11.96 | -0.42 | 462 |
| 20261222/09 | 12 | 1 | 2.39 | -4.02 | -1.62 | -3.09 | +0.50 | 444 |
| 20261222/10 | 11 | 5 | 2.70 | -6.07 | -3.37 | -4.99 | -0.76 | 434 |
| 20261222/11 | 11 | 2 | 3.37 | -1.90 | 1.48 | -0.59 | -3.10 | 459 |
| 20261222/12 | 13 | 21 | 5.58 | -23.91 | -18.33 | -21.51 | -1.50 | 645 |
| 20261222/13 | 13 | 40 | 3.82 | -25.96 | -22.15 | -24.17 | -0.86 | 454 |
| 20261222/14 | 14 | 22 | 2.97 | -0.27 | 2.71 | 0.86 | +0.02 | 379 |
| 20261222/15 | 15 | 4 | 1.41 | -4.50 | -3.08 | -3.95 | -2.07 | 395 |
| 20261222/16 | 16 | 20 | 4.14 | 8.69 | 12.83 | 10.39 | -0.57 | 479 |
| 20261222/17 | 17 | 13 | 7.64 | -8.87 | -1.22 | -5.40 | -0.06 | 313 |
| 20261222/18 | 18 | 5 | 7.04 | -14.32 | -7.28 | -11.13 | -0.83 | 421 |
| 20261222/19 | 17 | 17 | 6.23 | -1.96 | 4.27 | 0.55 | -3.43 | 344 |
| 20261222/20 | 17 | 9 | 4.21 | 2.90 | 7.11 | 4.48 | +0.46 | 321 |
| 20261222/21 | 18 | 4 | 4.23 | 9.70 | 13.92 | 11.31 | +0.55 | 359 |
| 20261222/22 | 16 | 13 | 4.25 | -1.69 | 2.56 | 0.11 | +0.08 | 552 |
| 20261222/23 | 15 | 31 | 4.10 | 4.00 | 8.10 | 5.95 | +0.15 | 302 |
| 20261223/00 | 15 | 3 | 3.90 | -0.49 | 3.41 | 1.09 | -0.12 | 359 |
| 20261223/01 | 14 | 6 | 5.92 | -10.42 | -4.50 | -7.88 | -4.78 | 378 |
| 20261223/02 | 15 | 4 | 2.05 | 7.21 | 9.26 | 8.03 | -1.00 | 420 |
| 20261223/03 | 15 | 1 | 1.02 | -3.47 | -2.46 | -3.09 | -4.50 | 330 |
| 20261223/04 | 16 | 13 | 5.67 | 6.85 | 12.52 | 9.10 | -1.05 | 447 |
| 20261223/05 | 12 | 10 | 6.12 | -9.73 | -3.62 | -7.25 | -0.62 | 438 |
| 20261223/06 | 14 | 20 | 5.60 | -25.60 | -20.00 | -23.42 | -1.84 | 206 |
| 20261223/07 | 13 | 6 | 4.32 | 5.87 | 10.19 | 7.56 | +0.36 | 374 |
| 20261223/08 | 14 | 9 | 5.92 | -9.67 | -3.74 | -7.02 | +0.97 | 367 |
| 20261223/09 | 13 | 8 | 4.17 | -10.59 | -6.42 | -8.81 | -0.45 | 452 |
| 20261223/10 | 15 | 7 | 3.71 | -9.26 | -5.55 | -7.72 | -5.41 | 390 |
| 20261223/11 | 14 | 3 | 2.84 | -6.68 | -3.84 | -5.50 | +1.23 | 372 |
| 20261223/12 | 14 | 3 | 6.00 | 14.85 | 20.85 | 17.00 | -3.15 | 364 |
| 20261223/13 | 16 | 6 | 5.14 | 2.75 | 7.89 | 4.82 | -25.31 | 375 |
| 20261223/14 | 13 | 15 | 4.21 | -5.63 | -1.42 | -3.95 | +0.13 | 407 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 13.86 | -45.63 | -31.77 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 18.33 | -48.41 | -30.08 |
| Italy Election: PD & M5S Run in Same Coalition? | 1.96 | -14.31 | -12.36 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.63 | -13.00 | -11.37 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between 0.1% and 0.3%? | 3.64 | -15.00 | -11.36 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.96 | -19.76 | -10.81 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 1.42 | -7.68 | -6.26 |
| Liu Guoliang purged by June 30, 2027? | 3.30 | -6.00 | -2.70 |
| Liu Guoliang purged by March 31, 2027? | 2.83 | 5.00 | 7.83 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 7.60 | 2.00 | 9.60 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.27 | 5.80 | 10.07 |
| O/U 7.5 Rounds | 11.87 | -0.74 | 11.12 |
| Will 4 Jensen Huang affairs be reported by December 31? | 9.67 | 3.70 | 13.38 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 19.78 | -2.38 | 17.40 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.03 | 14.26 | 18.29 |
| Will Variational launch a token by December 31, 2026? | 3.21 | 17.37 | 20.58 |