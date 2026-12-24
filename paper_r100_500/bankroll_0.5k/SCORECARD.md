# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 105 (90.9 h of data).
- **Reward:** $86.26 (pessimistic $38.78, optimistic $117.46).
- **Fill PnL** (marked to mid): $-47.87 on 178 fills, $3,197 traded.
- **Net:** $38.39, pessimistic $-9.09. That is about $10 per day (pessimistic $-2).
- **Hours with a positive net:** 56 of 105.

- **Open inventory now:** $450.37 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $30.80, pessimistic $-16.68. Inventory at liquidation $442.78 against $450.37 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +7.68% (pessimistic -1.82%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $17.27 (pessimistic $7.14, optimistic $27.03).
- **Fill PnL** (marked to mid): $-21.23 on 35 fills, $500 traded.
- **Net:** $-3.96, pessimistic $-14.10. That is about $-5 per day (pessimistic $-17).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/11 | 1 | 6 | 0.95 | -1.52 | -0.58 | -1.13 | +0.15 | 506 |
| 20261222/12 | 1 | 4 | 0.43 | 5.70 | 6.13 | 5.88 | +1.56 | 484 |
| 20261222/13 | 1 | 0 | 0.02 | -0.12 | -0.10 | -0.11 | +nan | 484 |
| 20261222/14 | 2 | 5 | 0.66 | -4.51 | -3.85 | -4.22 | -3.50 | 436 |
| 20261222/15 | 3 | 0 | 0.56 | 2.05 | 2.62 | 2.29 | +nan | 438 |
| 20261222/15 | 3 | 1 | 0.39 | -1.99 | -1.60 | -1.81 | +1.45 | 432 |
| 20261222/16 | 3 | 3 | 0.73 | 0.87 | 1.60 | 1.20 | -1.25 | 418 |
| 20261222/17 | 3 | 6 | 1.17 | -5.12 | -3.94 | -4.67 | -2.00 | 429 |
| 20261222/18 | 2 | 0 | 0.15 | -0.94 | -0.79 | -0.89 | +nan | 428 |
| 20261222/19 | 2 | 0 | 0.20 | -2.77 | -2.57 | -2.68 | +nan | 425 |
| 20261222/20 | 1 | 0 | 0.16 | -0.11 | 0.05 | -0.05 | +nan | 425 |
| 20261222/20 | 1 | 0 | 0.00 | -0.04 | -0.04 | -0.04 | +nan | 425 |
| 20261222/21 | 1 | 0 | 0.14 | -0.05 | 0.09 | 0.00 | +nan | 425 |
| 20261222/22 | 1 | 0 | 0.13 | -0.01 | 0.12 | 0.05 | +nan | 425 |
| 20261222/23 | 1 | 2 | 0.17 | -1.38 | -1.21 | -1.33 | -1.55 | 425 |
| 20261223/00 | 3 | 5 | 0.17 | 7.99 | 8.16 | 8.06 | -1.34 | 438 |
| 20261223/01 | 3 | 0 | 0.20 | -0.12 | 0.08 | -0.05 | +nan | 437 |
| 20261223/02 | 2 | 0 | 0.07 | -0.17 | -0.10 | -0.14 | +nan | 437 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 6.18 | -26.52 | -20.35 |
| Will Trump veto the chip export bill? | 9.00 | -21.07 | -12.06 |
| Will Spider-Man die in Avengers: Doomsday? | 22.86 | -32.00 | -9.15 |
| Teyonah Parris as Monica Rambeau? | 2.27 | -8.06 | -5.78 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 2.91 | -7.60 | -4.68 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.88 | -4.05 | -3.17 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Trump tries to fire Warsh by December 31, 2027? | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 1.11 | 0.00 | 1.11 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 1.17 | 0.00 | 1.17 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.03 | 0.00 | 3.03 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 7.42 | -0.74 | 6.68 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.85 | 9.00 | 9.85 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.06 | 19.46 | 28.51 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 11.66 | 26.45 | 38.11 |