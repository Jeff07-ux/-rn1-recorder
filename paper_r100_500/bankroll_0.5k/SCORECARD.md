# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 201 (173.8 h of data).
- **Reward:** $117.38 (pessimistic $51.73, optimistic $161.12).
- **Fill PnL** (marked to mid): $-87.92 on 344 fills, $6,139 traded.
- **Net:** $29.46, pessimistic $-36.18. That is about $4 per day (pessimistic $-5).
- **Hours with a positive net:** 122 of 201.

- **Open inventory now:** $430.46 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $21.06, pessimistic $-44.58. Inventory at liquidation $422.06 against $430.46 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +5.89% (pessimistic -7.24%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $11.45 (pessimistic $4.50, optimistic $14.76).
- **Fill PnL** (marked to mid): $17.12 on 99 fills, $1,911 traded.
- **Net:** $28.57, pessimistic $21.62. That is about $33 per day (pessimistic $25).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/05 | 5 | 0 | 0.29 | 0.15 | 0.44 | 0.28 | +nan | 459 |
| 20261226/06 | 4 | 0 | 0.33 | -0.13 | 0.20 | -0.00 | +nan | 459 |
| 20261226/07 | 3 | 0 | 0.01 | -0.00 | 0.01 | 0.00 | +nan | 459 |
| 20261226/08 | 3 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 459 |
| 20261226/09 | 3 | 1 | 0.04 | 7.46 | 7.50 | 7.47 | -2.00 | 415 |
| 20261226/09 | 3 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 415 |
| 20261226/10 | 4 | 0 | 0.15 | 0.13 | 0.28 | 0.18 | +nan | 415 |
| 20261226/11 | 3 | 0 | 0.03 | 0.75 | 0.78 | 0.75 | +nan | 416 |
| 20261226/12 | 3 | 0 | 0.03 | 0.00 | 0.03 | 0.01 | +nan | 416 |
| 20261226/13 | 3 | 0 | 0.04 | -0.75 | -0.71 | -0.73 | +nan | 415 |
| 20261226/14 | 3 | 1 | 0.19 | -5.72 | -5.53 | -5.64 | +1.00 | 435 |
| 20261226/15 | 3 | 0 | 0.01 | -0.00 | 0.01 | 0.01 | +nan | 435 |
| 20261226/15 | 4 | 0 | 0.06 | -0.99 | -0.94 | -0.97 | +nan | 434 |
| 20261226/16 | 3 | 0 | 0.07 | 2.98 | 3.06 | 3.02 | +nan | 437 |
| 20261226/17 | 3 | 2 | 0.07 | 4.98 | 5.04 | 5.00 | -0.50 | 336 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 4.56 | -35.43 | -30.87 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 6.18 | -26.52 | -20.35 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 8.36 | -22.84 | -14.48 |
| Will Trump veto the chip export bill? | 9.00 | -21.07 | -12.06 |
| Will Spider-Man die in Avengers: Doomsday? | 22.86 | -32.00 | -9.15 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 2.32 | -9.18 | -6.86 |
| Teyonah Parris as Monica Rambeau? | 2.27 | -8.06 | -5.78 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 3.22 | -7.60 | -4.38 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 1.17 | 0.00 | 1.17 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 1.97 | 0.00 | 1.97 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.03 | 0.00 | 3.03 |
| Will no Fed rate cuts happen in 2027? | 3.31 | 5.18 | 8.49 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.85 | 9.00 | 9.85 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 10.64 | 22.11 | 32.75 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.68 | 25.73 | 35.41 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 11.66 | 26.45 | 38.11 |