# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 69 (59.8 h of data).
- **Reward:** $61.72 (pessimistic $28.98, optimistic $80.22).
- **Fill PnL** (marked to mid): $-33.24 on 112 fills, $2,193 traded.
- **Net:** $28.48, pessimistic $-4.27. That is about $11 per day (pessimistic $-2).
- **Hours with a positive net:** 35 of 69.

- **Open inventory now:** $425.26 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $13.26, pessimistic $-19.49. Inventory at liquidation $410.04 against $425.26 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +5.70% (pessimistic -0.85%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 1 markets with about $100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $6.50 (pessimistic $2.73, optimistic $10.64).
- **Fill PnL** (marked to mid): $-17.91 on 36 fills, $546 traded.
- **Net:** $-11.41, pessimistic $-15.18. That is about $-13 per day (pessimistic $-18).
- **Hours with a positive net:** 9 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/18 | 1 | 4 | 2.68 | 3.11 | 5.78 | 4.89 | -1.78 | 420 |
| 20261220/19 | 1 | 1 | 1.36 | 5.43 | 6.79 | 6.02 | -2.00 | 361 |
| 20261220/20 | 2 | 4 | 2.65 | -17.77 | -15.12 | -16.47 | -0.50 | 402 |
| 20261220/21 | 1 | 1 | 2.62 | -4.48 | -1.85 | -3.11 | +0.50 | 449 |
| 20261220/22 | 2 | 6 | 1.67 | -22.30 | -20.62 | -21.38 | +0.64 | 422 |
| 20261220/23 | 1 | 0 | 0.01 | -6.53 | -6.52 | -6.53 | +nan | 415 |
| 20261220/23 | 1 | 0 | 1.24 | -2.80 | -1.56 | -1.95 | +nan | 412 |
| 20261221/00 | 1 | 4 | 0.41 | 12.91 | 13.32 | 13.07 | -1.88 | 336 |
| 20261221/01 | 1 | 2 | 1.07 | -2.74 | -1.67 | -2.27 | -1.00 | 375 |
| 20261221/02 | 2 | 0 | 1.07 | -9.62 | -8.55 | -9.18 | +nan | 366 |
| 20261221/03 | 1 | 0 | 0.28 | 0.00 | 0.28 | 0.12 | +nan | 366 |
| 20261221/04 | 1 | 0 | 0.13 | 0.00 | 0.13 | 0.06 | +nan | 366 |
| 20261221/04 | 1 | 2 | 0.19 | -1.89 | -1.69 | -1.81 | -1.00 | 409 |
| 20261221/05 | 1 | 2 | 0.37 | 11.83 | 12.19 | 11.96 | +1.25 | 399 |
| 20261221/06 | 2 | 1 | 1.21 | -6.94 | -5.73 | -6.39 | -2.25 | 400 |
| 20261221/07 | 1 | 3 | 0.81 | 0.70 | 1.51 | 1.08 | -1.73 | 491 |
| 20261221/08 | 1 | 5 | 0.59 | -14.10 | -13.51 | -13.82 | -2.53 | 556 |
| 20261221/09 | 1 | 3 | 1.01 | -5.73 | -4.72 | -5.25 | +0.50 | 520 |
| 20261221/10 | 1 | 0 | 0.10 | -1.09 | -1.00 | -1.04 | +nan | 519 |
| 20261221/10 | 1 | 0 | 0.22 | 10.93 | 11.16 | 11.04 | +nan | 530 |
| 20261221/17 | 1 | 0 | 0.01 | 0.94 | 0.96 | 0.95 | +nan | 531 |
| 20261221/18 | 3 | 0 | 0.19 | 29.96 | 30.15 | 30.02 | +nan | 561 |
| 20261221/19 | 2 | 1 | 0.12 | 4.07 | 4.18 | 4.10 | -7.50 | 560 |
| 20261221/20 | 2 | 0 | 0.12 | 1.48 | 1.60 | 1.51 | +nan | 561 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 6.13 | -31.60 | -25.47 |
| Will Spider-Man die in Avengers: Doomsday? | 22.86 | -32.00 | -9.15 |
| Teyonah Parris as Monica Rambeau? | 2.27 | -8.06 | -5.78 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 2.21 | -7.60 | -5.39 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.34 | -0.94 | -0.60 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 0.38 | 0.00 | 0.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.47 | 0.00 | 0.47 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.96 | 0.00 | 0.96 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 1.11 | 0.00 | 1.11 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 1.17 | 0.00 | 1.17 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.03 | 0.00 | 3.03 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.85 | 9.00 | 9.85 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 6.56 | 13.02 | 19.58 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 9.86 | 27.68 | 37.54 |