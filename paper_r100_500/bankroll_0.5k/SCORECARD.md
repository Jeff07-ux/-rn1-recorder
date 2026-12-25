# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 123 (106.0 h of data).
- **Reward:** $93.40 (pessimistic $41.72, optimistic $128.30).
- **Fill PnL** (marked to mid): $-100.15 on 200 fills, $3,519 traded.
- **Net:** $-6.75, pessimistic $-58.43. That is about $-2 per day (pessimistic $-13).
- **Hours with a positive net:** 65 of 123.

- **Open inventory now:** $420.92 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-16.59, pessimistic $-68.27. Inventory at liquidation $411.08 against $420.92 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -1.35% (pessimistic -11.69%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.2 h of data).
- **Reward:** $9.91 (pessimistic $4.01, optimistic $15.62).
- **Fill PnL** (marked to mid): $-53.37 on 26 fills, $376 traded.
- **Net:** $-43.46, pessimistic $-49.36. That is about $-52 per day (pessimistic $-59).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/03 | 1 | 0 | 0.02 | -0.46 | -0.45 | -0.46 | +nan | 437 |
| 20261223/04 | 1 | 0 | 0.05 | 0.76 | 0.81 | 0.78 | +nan | 438 |
| 20261223/05 | 2 | 1 | 0.47 | 3.17 | 3.64 | 3.35 | -2.10 | 368 |
| 20261223/06 | 4 | 8 | 2.28 | -4.10 | -1.82 | -3.41 | -0.99 | 413 |
| 20261223/07 | 3 | 10 | 1.93 | -0.47 | 1.46 | 0.24 | +1.25 | 394 |
| 20261223/08 | 2 | 5 | 1.63 | 1.44 | 3.08 | 2.20 | +0.65 | 378 |
| 20261223/09 | 2 | 0 | 0.29 | 0.43 | 0.72 | 0.57 | +nan | 378 |
| 20261223/09 | 3 | 5 | 1.49 | 2.17 | 3.66 | 2.82 | -0.00 | 397 |
| 20261223/10 | 3 | 3 | 1.07 | -2.68 | -1.61 | -2.25 | -0.55 | 398 |
| 20261223/11 | 3 | 3 | 1.30 | -0.57 | 0.73 | 0.02 | +0.50 | 424 |
| 20261223/12 | 2 | 0 | 0.80 | 8.67 | 9.47 | 8.96 | +nan | 432 |
| 20261223/13 | 3 | 1 | 0.41 | -5.36 | -4.95 | -5.21 | +0.50 | 478 |
| 20261223/14 | 3 | 1 | 0.31 | -4.31 | -4.00 | -4.20 | +2.00 | 468 |
| 20261223/14 | 3 | 3 | 0.60 | -20.34 | -19.74 | -19.94 | +0.50 | 409 |
| 20261223/15 | 3 | 10 | 1.17 | 0.73 | 1.90 | 1.23 | +5.08 | 369 |
| 20261223/16 | 3 | 2 | 1.01 | 0.08 | 1.09 | 0.55 | +2.50 | 363 |
| 20261223/17 | 3 | 0 | 1.77 | 0.00 | 1.77 | 0.58 | +nan | 363 |
| 20261223/18 | 3 | 0 | 0.99 | 0.00 | 0.99 | 0.43 | +nan | 363 |
| 20261223/19 | 3 | 0 | 0.67 | -0.00 | 0.67 | 0.26 | +nan | 363 |
| 20261223/19 | 3 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 363 |
| 20261223/20 | 4 | 2 | 0.76 | -0.85 | -0.09 | -0.57 | -0.95 | 419 |
| 20261223/21 | 4 | 0 | 0.43 | -0.95 | -0.52 | -0.77 | +nan | 418 |
| 20261223/22 | 4 | 1 | 0.93 | 1.98 | 2.90 | 2.41 | +0.95 | 399 |
| 20261223/23 | 5 | 0 | 0.51 | 0.85 | 1.36 | 1.04 | +nan | 400 |
| 20261224/00 | 5 | 0 | 0.91 | -1.45 | -0.54 | -1.10 | +nan | 398 |
| 20261224/01 | 4 | 0 | 0.38 | -1.04 | -0.65 | -0.87 | +nan | 397 |
| 20261224/01 | 4 | 3 | 0.31 | -0.37 | -0.06 | -0.24 | +0.15 | 450 |
| 20261224/02 | 3 | 1 | 0.33 | 6.54 | 6.88 | 6.69 | +0.25 | 455 |
| 20261224/03 | 3 | 0 | 0.30 | -2.65 | -2.34 | -2.54 | +nan | 452 |
| 20261224/04 | 5 | 0 | 0.53 | -2.13 | -1.60 | -1.95 | +nan | 450 |
| 20261224/05 | 5 | 2 | 0.76 | -5.42 | -4.66 | -5.09 | +1.35 | 416 |
| 20261224/06 | 4 | 0 | 0.73 | -9.07 | -8.33 | -8.81 | +nan | 407 |
| 20261224/10 | 3 | 0 | 0.03 | -9.28 | -9.25 | -9.26 | +nan | 398 |
| 20261224/11 | 4 | 8 | 0.47 | 0.65 | 1.12 | 0.84 | -2.56 | 451 |
| 20261224/12 | 3 | 1 | 0.17 | 0.41 | 0.58 | 0.46 | +0.50 | 449 |
| 20261224/13 | 3 | 0 | 0.47 | -15.71 | -15.23 | -15.52 | +nan | 433 |
| 20261224/14 | 3 | 1 | 0.97 | 14.52 | 15.48 | 14.99 | -4.00 | 468 |
| 20261224/15 | 3 | 0 | 0.43 | -45.15 | -44.72 | -44.91 | +nan | 423 |
| 20261224/16 | 3 | 0 | 0.15 | 9.72 | 9.88 | 9.79 | +nan | 433 |
| 20261224/16 | 3 | 0 | 0.14 | -1.39 | -1.25 | -1.34 | +nan | 431 |
| 20261224/17 | 4 | 0 | 0.35 | 16.25 | 16.60 | 16.39 | +nan | 448 |
| 20261224/18 | 4 | 0 | 0.77 | -5.20 | -4.43 | -4.91 | +nan | 442 |
| 20261224/19 | 3 | 0 | 0.62 | -8.01 | -7.39 | -7.76 | +nan | 434 |
| 20261224/20 | 2 | 5 | 0.32 | 3.61 | 3.93 | 3.75 | +0.60 | 381 |
| 20261224/21 | 3 | 4 | 0.31 | 1.61 | 1.92 | 1.74 | -0.17 | 423 |
| 20261224/21 | 3 | 0 | 0.04 | 0.48 | 0.52 | 0.49 | +nan | 423 |
| 20261224/22 | 4 | 0 | 0.20 | -1.00 | -0.80 | -0.94 | +nan | 422 |
| 20261224/23 | 4 | 1 | 0.20 | 0.69 | 0.89 | 0.75 | +1.00 | 421 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 4.56 | -35.43 | -30.87 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 6.18 | -26.52 | -20.35 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 8.36 | -22.84 | -14.48 |
| Will Trump veto the chip export bill? | 9.00 | -21.07 | -12.06 |
| Will Spider-Man die in Avengers: Doomsday? | 22.86 | -32.00 | -9.15 |
| Teyonah Parris as Monica Rambeau? | 2.27 | -8.06 | -5.78 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 3.22 | -7.60 | -4.38 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.88 | -4.05 | -3.17 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 1.11 | 0.00 | 1.11 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 1.17 | 0.00 | 1.17 |
| Will no Fed rate cuts happen in 2027? | 0.71 | 0.50 | 1.21 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.03 | 0.00 | 3.03 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.85 | 9.00 | 9.85 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.68 | 24.20 | 33.88 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 11.66 | 26.45 | 38.11 |