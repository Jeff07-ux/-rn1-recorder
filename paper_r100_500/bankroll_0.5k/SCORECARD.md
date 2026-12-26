# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 159 (136.9 h of data).
- **Reward:** $100.87 (pessimistic $44.91, optimistic $139.32).
- **Fill PnL** (marked to mid): $-103.97 on 212 fills, $3,779 traded.
- **Net:** $-3.10, pessimistic $-59.06. That is about $-1 per day (pessimistic $-10).
- **Hours with a positive net:** 95 of 159.

- **Open inventory now:** $415.03 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-10.58, pessimistic $-66.54. Inventory at liquidation $407.55 against $415.03 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.62% (pessimistic -11.81%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 3 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $6.26 (pessimistic $2.84, optimistic $9.63).
- **Fill PnL** (marked to mid): $1.68 on 11 fills, $208 traded.
- **Net:** $7.94, pessimistic $4.52. That is about $9 per day (pessimistic $5).
- **Hours with a positive net:** 20 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261225/00 | 3 | 0 | 0.16 | -0.00 | 0.16 | 0.05 | +nan | 421 |
| 20261225/01 | 3 | 0 | 0.18 | -0.00 | 0.18 | 0.05 | +nan | 421 |
| 20261225/02 | 4 | 0 | 0.18 | -0.00 | 0.18 | 0.05 | +nan | 421 |
| 20261225/03 | 3 | 0 | 0.04 | -0.50 | -0.46 | -0.49 | +nan | 420 |
| 20261225/03 | 3 | 0 | 0.10 | 0.50 | 0.60 | 0.53 | +nan | 421 |
| 20261225/04 | 3 | 0 | 0.16 | -0.00 | 0.16 | 0.05 | +nan | 421 |
| 20261225/05 | 3 | 0 | 0.14 | 0.00 | 0.14 | 0.04 | +nan | 421 |
| 20261225/06 | 4 | 0 | 0.14 | -0.00 | 0.14 | 0.04 | +nan | 421 |
| 20261225/07 | 4 | 1 | 0.06 | -5.50 | -5.44 | -5.48 | -2.00 | 467 |
| 20261225/08 | 3 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 467 |
| 20261225/08 | 4 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 467 |
| 20261225/09 | 4 | 0 | 0.02 | -0.00 | 0.02 | 0.01 | +nan | 467 |
| 20261225/10 | 4 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 467 |
| 20261225/11 | 4 | 0 | 0.03 | -0.00 | 0.03 | 0.01 | +nan | 467 |
| 20261225/12 | 4 | 0 | 0.03 | 0.00 | 0.03 | 0.01 | +nan | 467 |
| 20261225/13 | 4 | 0 | 0.05 | 2.00 | 2.05 | 2.01 | +nan | 469 |
| 20261225/17 | 3 | 0 | 0.00 | -0.00 | 0.00 | 0.00 | +nan | 469 |
| 20261225/18 | 3 | 0 | 0.01 | -0.00 | 0.01 | 0.00 | +nan | 469 |
| 20261225/19 | 3 | 0 | 0.01 | 2.00 | 2.01 | 2.00 | +nan | 471 |
| 20261225/20 | 4 | 1 | 0.14 | -2.32 | -2.18 | -2.26 | +2.00 | 442 |
| 20261225/21 | 4 | 2 | 0.80 | 0.24 | 1.04 | 0.58 | +0.00 | 428 |
| 20261225/22 | 4 | 0 | 1.09 | -0.24 | 0.86 | 0.33 | +nan | 428 |
| 20261225/22 | 4 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 428 |
| 20261225/23 | 4 | 0 | 0.95 | -0.24 | 0.71 | 0.25 | +nan | 428 |
| 20261226/00 | 4 | 6 | 0.65 | -1.50 | -0.85 | -1.20 | -2.81 | 413 |
| 20261226/01 | 6 | 0 | 0.55 | 0.75 | 1.30 | 0.98 | +nan | 414 |
| 20261226/02 | 5 | 0 | 0.69 | -0.00 | 0.69 | 0.30 | +nan | 414 |
| 20261226/03 | 4 | 1 | 0.06 | -5.97 | -5.91 | -5.95 | -1.50 | 459 |
| 20261226/04 | 5 | 0 | 0.09 | -0.58 | -0.49 | -0.54 | +nan | 458 |
| 20261226/04 | 4 | 0 | 0.31 | 0.06 | 0.38 | 0.20 | +nan | 459 |
| 20261226/05 | 5 | 0 | 0.29 | 0.15 | 0.44 | 0.28 | +nan | 459 |
| 20261226/06 | 4 | 0 | 0.33 | -0.13 | 0.20 | -0.00 | +nan | 459 |
| 20261226/07 | 3 | 0 | 0.01 | -0.00 | 0.01 | 0.00 | +nan | 459 |
| 20261226/08 | 3 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 459 |
| 20261226/09 | 3 | 1 | 0.04 | 7.46 | 7.50 | 7.47 | -2.00 | 415 |
| 20261226/09 | 3 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 415 |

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
| Will Canada's annual inflation increase by ≤2.2% in December? | 6.76 | -10.82 | -4.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 1.11 | 0.00 | 1.11 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 1.17 | 0.00 | 1.17 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.03 | 0.00 | 3.03 |
| Will no Fed rate cuts happen in 2027? | 2.49 | 3.25 | 5.74 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.85 | 9.00 | 9.85 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.68 | 25.71 | 35.39 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 11.66 | 26.45 | 38.11 |