# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 216 (186.1 h of data).
- **Reward:** $128.87 (pessimistic $56.05, optimistic $180.44).
- **Fill PnL** (marked to mid): $-71.04 on 380 fills, $6,924 traded.
- **Net:** $57.83, pessimistic $-14.99. That is about $7 per day (pessimistic $-2).
- **Hours with a positive net:** 133 of 216.

- **Open inventory now:** $416.08 across 16 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $49.83, pessimistic $-22.99. Inventory at liquidation $408.08 against $416.08 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +11.57% (pessimistic -3.00%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $16.80 (pessimistic $6.39, optimistic $25.96).
- **Fill PnL** (marked to mid): $12.57 on 82 fills, $1,490 traded.
- **Net:** $29.37, pessimistic $18.96. That is about $35 per day (pessimistic $22).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/18 | 4 | 4 | 0.31 | -1.95 | -1.64 | -1.84 | +1.34 | 364 |
| 20261226/19 | 4 | 17 | 1.71 | 9.30 | 11.01 | 10.32 | +0.61 | 396 |
| 20261226/20 | 5 | 1 | 0.44 | -1.90 | -1.46 | -1.73 | +1.00 | 397 |
| 20261226/23 | 6 | 0 | 0.08 | -0.25 | -0.18 | -0.23 | +nan | 397 |
| 20261227/00 | 5 | 0 | 0.03 | 0.00 | 0.03 | 0.01 | +nan | 397 |
| 20261227/01 | 5 | 0 | 0.04 | 0.06 | 0.11 | 0.08 | +nan | 397 |
| 20261227/02 | 5 | 4 | 0.76 | 6.17 | 6.93 | 6.48 | -2.89 | 410 |
| 20261227/03 | 5 | 3 | 0.69 | -2.45 | -1.76 | -2.15 | -1.11 | 411 |
| 20261227/04 | 5 | 1 | 0.34 | -11.43 | -11.09 | -11.31 | -0.00 | 418 |
| 20261227/04 | 4 | 0 | 0.04 | 0.00 | 0.04 | 0.02 | +nan | 418 |
| 20261227/05 | 5 | 2 | 0.34 | 6.89 | 7.23 | 7.00 | +1.00 | 406 |
| 20261227/06 | 6 | 5 | 0.55 | -0.45 | 0.10 | -0.26 | -2.75 | 437 |
| 20261227/07 | 5 | 0 | 0.25 | 1.07 | 1.32 | 1.16 | +nan | 438 |
| 20261227/08 | 5 | 3 | 0.19 | 0.00 | 0.19 | 0.07 | -4.50 | 438 |
| 20261227/09 | 5 | 1 | 0.22 | 1.18 | 1.40 | 1.25 | -2.50 | 441 |
| 20261227/09 | 4 | 0 | 0.00 | 0.00 | 0.00 | 0.00 | +nan | 441 |
| 20261227/10 | 5 | 1 | 0.04 | 10.70 | 10.74 | 10.72 | -2.00 | 431 |
| 20261227/11 | 5 | 4 | 0.40 | 0.41 | 0.80 | 0.55 | -0.33 | 394 |
| 20261227/12 | 6 | 15 | 2.99 | 5.10 | 8.09 | 6.38 | +0.76 | 394 |
| 20261227/13 | 6 | 4 | 0.17 | -0.50 | -0.33 | -0.44 | +0.62 | 451 |
| 20261227/14 | 6 | 4 | 0.19 | 2.01 | 2.20 | 2.08 | -0.00 | 386 |
| 20261227/15 | 6 | 9 | 0.18 | 0.37 | 0.55 | 0.44 | +0.29 | 400 |
| 20261227/15 | 5 | 2 | 0.04 | -2.92 | -2.88 | -2.91 | +0.00 | 388 |
| 20261227/16 | 7 | 3 | 0.53 | -2.43 | -1.89 | -2.22 | +1.77 | 470 |
| 20261227/17 | 6 | 5 | 0.48 | 1.53 | 2.01 | 1.69 | +0.44 | 437 |
| 20261227/18 | 6 | 9 | 0.71 | 1.02 | 1.73 | 1.28 | +1.13 | 453 |
| 20261227/19 | 7 | 14 | 1.68 | 1.87 | 3.55 | 2.65 | -0.65 | 447 |
| 20261227/20 | 6 | 4 | 1.19 | 0.72 | 1.90 | 1.15 | +2.98 | 440 |
| 20261227/20 | 6 | 1 | 0.02 | -0.80 | -0.78 | -0.80 | +3.00 | 435 |
| 20261227/21 | 6 | 4 | 0.06 | 1.51 | 1.57 | 1.53 | +1.19 | 462 |
| 20261227/22 | 6 | 3 | 0.41 | -2.98 | -2.57 | -2.83 | -3.37 | 441 |
| 20261227/23 | 6 | 3 | 0.34 | -2.28 | -1.94 | -2.15 | -2.25 | 440 |
| 20261228/00 | 6 | 3 | 0.42 | -4.89 | -4.47 | -4.75 | +2.89 | 430 |
| 20261228/01 | 7 | 5 | 0.80 | 10.37 | 11.17 | 10.68 | +1.50 | 395 |
| 20261228/02 | 7 | 0 | 0.01 | 0.66 | 0.67 | 0.66 | +nan | 396 |
| 20261228/08 | 7 | 2 | 0.68 | -0.00 | 0.67 | 0.30 | -2.50 | 387 |
| 20261228/09 | 7 | 7 | 0.82 | -2.50 | -1.68 | -2.14 | +0.69 | 396 |
| 20261228/10 | 7 | 7 | 1.05 | 11.82 | 12.87 | 12.18 | +1.64 | 413 |
| 20261228/11 | 7 | 9 | 3.44 | 1.35 | 4.79 | 2.49 | +0.25 | 402 |
| 20261228/12 | 7 | 1 | 3.45 | -3.03 | 0.42 | -1.64 | -1.55 | 406 |
| 20261228/13 | 7 | 0 | 0.13 | -0.08 | 0.04 | -0.05 | +nan | 405 |
| 20261228/13 | 7 | 0 | 0.02 | -0.15 | -0.12 | -0.14 | +nan | 405 |
| 20261228/14 | 7 | 0 | 0.29 | 0.16 | 0.45 | 0.27 | +nan | 405 |
| 20261228/15 | 7 | 0 | 0.15 | -1.06 | -0.91 | -1.01 | +nan | 404 |
| 20261228/16 | 7 | 1 | 0.25 | 0.08 | 0.33 | 0.19 | +1.50 | 398 |
| 20261228/17 | 8 | 3 | 0.34 | -2.05 | -1.71 | -1.93 | -0.27 | 413 |
| 20261228/18 | 7 | 1 | 0.05 | 1.06 | 1.11 | 1.08 | -0.05 | 416 |
| 20261228/19 | 6 | 0 | 0.02 | 0.25 | 0.28 | 0.26 | +nan | 416 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 4.56 | -35.43 | -30.87 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 6.18 | -26.52 | -20.35 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 8.36 | -22.84 | -14.48 |
| Will Trump veto the chip export bill? | 9.00 | -21.07 | -12.06 |
| Will Spider-Man die in Avengers: Doomsday? | 22.86 | -32.00 | -9.15 |
| Teyonah Parris as Monica Rambeau? | 2.27 | -8.06 | -5.78 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 3.89 | -7.60 | -3.70 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 1.00 | -3.49 | -2.49 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 2.89 | 0.14 | 3.02 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.03 | 0.00 | 3.03 |
| Will no Fed rate cuts happen in 2027? | 3.39 | 5.18 | 8.57 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.85 | 9.00 | 9.85 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 6.57 | 5.71 | 12.28 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.68 | 25.73 | 35.41 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 11.66 | 26.45 | 38.11 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 11.25 | 28.48 | 39.72 |