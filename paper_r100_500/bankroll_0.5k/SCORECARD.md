# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 93 (80.8 h of data).
- **Reward:** $80.19 (pessimistic $36.38, optimistic $106.92).
- **Fill PnL** (marked to mid): $-47.81 on 171 fills, $3,070 traded.
- **Net:** $32.38, pessimistic $-11.43. That is about $10 per day (pessimistic $-3).
- **Hours with a positive net:** 51 of 93.

- **Open inventory now:** $362.99 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $24.86, pessimistic $-18.95. Inventory at liquidation $355.47 against $362.99 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +6.48% (pessimistic -2.29%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 3 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $18.47 (pessimistic $7.40, optimistic $26.70).
- **Fill PnL** (marked to mid): $-14.57 on 59 fills, $877 traded.
- **Net:** $3.90, pessimistic $-7.17. That is about $4 per day (pessimistic $-8).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/23 | 2 | 0 | 0.13 | -11.14 | -11.02 | -11.09 | +nan | 550 |
| 20261222/00 | 2 | 0 | 0.16 | -1.92 | -1.76 | -1.84 | +nan | 548 |
| 20261222/01 | 1 | 0 | 0.03 | -0.66 | -0.63 | -0.65 | +nan | 548 |
| 20261222/02 | 3 | 1 | 0.23 | 7.08 | 7.31 | 7.17 | +0.30 | 529 |
| 20261222/03 | 2 | 0 | 0.05 | -6.90 | -6.85 | -6.88 | +nan | 522 |
| 20261222/04 | 1 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 522 |
| 20261222/05 | 1 | 4 | 0.04 | 4.27 | 4.32 | 4.29 | -1.23 | 463 |
| 20261222/07 | 1 | 1 | 0.00 | -1.28 | -1.28 | -1.28 | -1.95 | 498 |
| 20261222/08 | 1 | 0 | 0.00 | 0.58 | 0.58 | 0.58 | +nan | 498 |
| 20261222/09 | 2 | 0 | 0.02 | 0.38 | 0.40 | 0.39 | +nan | 499 |
| 20261222/10 | 2 | 0 | 0.05 | -0.79 | -0.74 | -0.77 | +nan | 498 |
| 20261222/10 | 3 | 5 | 0.36 | 0.97 | 1.33 | 1.14 | +0.10 | 542 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 6.18 | -26.52 | -20.35 |
| Will Trump veto the chip export bill? | 9.00 | -21.07 | -12.06 |
| Will Spider-Man die in Avengers: Doomsday? | 22.86 | -32.00 | -9.15 |
| Teyonah Parris as Monica Rambeau? | 2.27 | -8.06 | -5.78 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 2.21 | -7.60 | -5.39 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.88 | -4.05 | -3.17 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 0.38 | 0.00 | 0.38 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 1.11 | 0.00 | 1.11 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 1.17 | 0.00 | 1.17 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 2.76 | 0.00 | 2.76 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.03 | 0.00 | 3.03 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.85 | 9.00 | 9.85 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.02 | 18.78 | 27.80 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 11.66 | 26.45 | 38.11 |