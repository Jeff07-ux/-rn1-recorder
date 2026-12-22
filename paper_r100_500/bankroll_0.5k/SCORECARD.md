# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 51 (44.6 h of data).
- **Reward:** $55.83 (pessimistic $26.51, optimistic $70.73).
- **Fill PnL** (marked to mid): $-28.89 on 77 fills, $1,662 traded.
- **Net:** $26.94, pessimistic $-2.38. That is about $14 per day (pessimistic $-1).
- **Hours with a positive net:** 27 of 51.

- **Open inventory now:** $522.21 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-1.40, pessimistic $-30.72. Inventory at liquidation $493.87 against $522.21 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +5.39% (pessimistic -0.48%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 1 markets with about $100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.4 h of data).
- **Reward:** $9.75 (pessimistic $4.55, optimistic $14.26).
- **Fill PnL** (marked to mid): $14.36 on 24 fills, $433 traded.
- **Net:** $24.11, pessimistic $18.91. That is about $27 per day (pessimistic $21).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/16 | 4 | 3 | 2.67 | -0.09 | 2.57 | 1.13 | -2.82 | 199 |
| 20261219/17 | 4 | 4 | 4.81 | -1.77 | 3.04 | 0.21 | -1.17 | 287 |
| 20261219/18 | 4 | 7 | 2.80 | 7.01 | 9.81 | 8.09 | +0.50 | 469 |
| 20261219/19 | 2 | 3 | 0.56 | -13.00 | -12.45 | -12.78 | +1.40 | 421 |
| 20261219/20 | 1 | 0 | 0.03 | 1.89 | 1.93 | 1.91 | +nan | 423 |
| 20261219/21 | 1 | 0 | 0.07 | 1.89 | 1.96 | 1.93 | +nan | 425 |
| 20261220/04 | 1 | 0 | 0.00 | 13.74 | 13.74 | 13.74 | +nan | 438 |
| 20261220/05 | 1 | 0 | 0.85 | 1.49 | 2.34 | 1.87 | +nan | 440 |
| 20261220/06 | 1 | 4 | 0.97 | 0.09 | 1.06 | 0.48 | -3.83 | 401 |
| 20261220/07 | 2 | 0 | 0.36 | -4.73 | -4.37 | -4.57 | +nan | 396 |
| 20261220/08 | 2 | 0 | 0.51 | 0.00 | 0.51 | 0.23 | +nan | 396 |
| 20261220/08 | 3 | 0 | 0.77 | -1.89 | -1.12 | -1.52 | +nan | 394 |
| 20261220/09 | 3 | 1 | 2.34 | -10.94 | -8.60 | -9.97 | +0.50 | 384 |
| 20261220/10 | 2 | 1 | 5.26 | -1.89 | 3.36 | 0.94 | +0.35 | 382 |
| 20261220/11 | 2 | 3 | 2.03 | 12.16 | 14.19 | 13.01 | +0.12 | 431 |
| 20261220/12 | 1 | 0 | 1.00 | -4.23 | -3.23 | -3.70 | +nan | 427 |
| 20261220/13 | 1 | 5 | 0.62 | -2.08 | -1.46 | -1.82 | +0.25 | 422 |
| 20261220/17 | 1 | 0 | 0.09 | 0.85 | 0.94 | 0.90 | +nan | 423 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.16 | -21.32 | -18.16 |
| Will Spider-Man die in Avengers: Doomsday? | 22.86 | -32.00 | -9.15 |
| Teyonah Parris as Monica Rambeau? | 2.27 | -8.06 | -5.78 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 2.21 | -7.60 | -5.39 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.33 | -0.94 | -0.61 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 0.38 | 0.00 | 0.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.47 | 0.00 | 0.47 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.96 | 0.00 | 0.96 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 1.11 | 0.00 | 1.11 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 1.17 | 0.00 | 1.17 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.03 | 0.00 | 3.03 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.85 | 9.00 | 9.85 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 5.86 | 14.20 | 20.06 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.65 | 20.57 | 28.22 |