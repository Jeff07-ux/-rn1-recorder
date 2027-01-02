# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 323 (278.9 h of data).
- **Reward:** $138.60 (pessimistic $59.43, optimistic $195.58).
- **Fill PnL** (marked to mid): $-73.74 on 444 fills, $8,644 traded.
- **Net:** $64.86, pessimistic $-14.31. That is about $6 per day (pessimistic $-1).
- **Hours with a positive net:** 198 of 323.

- **Open inventory now:** $493.87 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $57.00, pessimistic $-22.17. Inventory at liquidation $486.01 against $493.87 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +12.97% (pessimistic -2.86%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 3 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $0.38 (pessimistic $0.12, optimistic $0.52).
- **Fill PnL** (marked to mid): $-5.39 on 8 fills, $161 traded.
- **Net:** $-5.00, pessimistic $-5.26. That is about $-6 per day (pessimistic $-6).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/07 | 4 | 0 | 0.02 | -0.00 | 0.02 | 0.01 | +nan | 444 |
| 20261231/08 | 4 | 0 | 0.12 | -0.00 | 0.12 | 0.04 | +nan | 444 |
| 20261231/09 | 4 | 1 | 0.22 | -0.07 | 0.15 | -0.00 | -3.00 | 430 |
| 20261231/10 | 4 | 3 | 0.11 | -2.23 | -2.12 | -2.19 | -0.75 | 485 |
| 20261231/11 | 4 | 0 | 0.11 | -2.00 | -1.89 | -1.97 | +nan | 483 |
| 20261231/12 | 4 | 1 | 0.09 | -1.84 | -1.75 | -1.81 | +0.50 | 486 |
| 20261231/13 | 4 | 1 | 0.09 | 3.57 | 3.66 | 3.59 | -1.50 | 479 |
| 20261231/14 | 4 | 0 | 0.02 | -0.57 | -0.55 | -0.56 | +nan | 479 |
| 20261231/15 | 4 | 0 | 0.01 | -0.00 | 0.01 | 0.00 | +nan | 479 |
| 20261231/16 | 4 | 0 | 0.01 | -0.00 | 0.01 | 0.00 | +nan | 479 |
| 20261231/16 | 4 | 0 | 0.01 | -0.00 | 0.01 | 0.00 | +nan | 479 |
| 20261231/17 | 4 | 0 | 0.01 | -0.00 | 0.01 | 0.00 | +nan | 479 |
| 20261231/18 | 4 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 479 |
| 20261231/19 | 4 | 0 | 0.05 | -0.00 | 0.05 | 0.02 | +nan | 479 |
| 20261231/20 | 5 | 2 | 0.06 | 8.96 | 9.02 | 8.98 | +1.00 | 486 |
| 20261231/21 | 5 | 0 | 0.15 | -0.64 | -0.49 | -0.59 | +nan | 485 |
| 20261231/21 | 5 | 0 | 0.01 | -0.00 | 0.01 | 0.01 | +nan | 485 |
| 20261231/22 | 5 | 0 | 0.16 | 0.00 | 0.16 | 0.07 | +nan | 485 |
| 20261231/23 | 4 | 0 | 0.01 | -0.17 | -0.15 | -0.16 | +nan | 485 |
| 20270101/00 | 4 | 2 | 0.00 | -1.65 | -1.64 | -1.64 | -3.88 | 484 |
| 20270101/01 | 4 | 0 | 0.00 | 0.11 | 0.11 | 0.11 | +nan | 484 |
| 20270101/02 | 4 | 0 | 0.00 | -0.00 | 0.00 | 0.00 | +nan | 484 |
| 20270101/03 | 4 | 0 | 0.00 | 0.00 | 0.00 | 0.00 | +nan | 484 |
| 20270101/09 | 4 | 0 | 0.00 | -0.22 | -0.22 | -0.22 | +nan | 484 |
| 20270101/10 | 4 | 0 | 0.01 | -0.44 | -0.43 | -0.43 | +nan | 483 |
| 20270101/11 | 4 | 0 | 0.01 | -0.11 | -0.10 | -0.11 | +nan | 483 |
| 20270101/12 | 4 | 0 | 0.00 | 0.11 | 0.11 | 0.11 | +nan | 483 |
| 20270101/13 | 4 | 0 | 0.00 | -0.00 | 0.00 | 0.00 | +nan | 483 |
| 20270101/14 | 4 | 0 | 0.00 | 0.00 | 0.00 | 0.00 | +nan | 483 |
| 20270101/15 | 4 | 0 | 0.00 | -0.11 | -0.11 | -0.11 | +nan | 483 |
| 20270101/15 | 4 | 1 | 0.00 | 0.31 | 0.31 | 0.31 | +0.50 | 498 |
| 20270101/16 | 4 | 0 | 0.00 | 0.18 | 0.19 | 0.18 | +nan | 499 |
| 20270101/17 | 4 | 0 | 0.00 | -0.09 | -0.09 | -0.09 | +nan | 498 |
| 20270101/18 | 4 | 0 | 0.00 | -0.28 | -0.27 | -0.27 | +nan | 498 |
| 20270101/19 | 4 | 0 | 0.00 | 0.00 | 0.00 | 0.00 | +nan | 498 |
| 20270101/20 | 4 | 0 | 0.00 | -0.00 | 0.00 | 0.00 | +nan | 498 |
| 20270101/20 | 4 | 0 | 0.00 | 0.00 | 0.00 | 0.00 | +nan | 498 |
| 20270101/21 | 4 | 3 | 0.11 | -2.07 | -1.96 | -2.04 | -2.00 | 489 |
| 20270101/22 | 4 | 0 | 0.03 | -1.07 | -1.04 | -1.06 | +nan | 488 |
| 20270101/23 | 4 | 1 | 0.00 | 0.72 | 0.72 | 0.72 | +1.00 | 484 |
| 20270102/00 | 4 | 1 | 0.09 | 0.20 | 0.28 | 0.22 | +0.50 | 491 |
| 20270102/01 | 4 | 1 | 0.01 | 0.28 | 0.28 | 0.28 | -0.00 | 484 |
| 20270102/02 | 4 | 0 | 0.00 | -0.00 | 0.00 | 0.00 | +nan | 484 |
| 20270102/02 | 4 | 0 | 0.00 | 0.00 | 0.01 | 0.00 | +nan | 484 |
| 20270102/03 | 4 | 0 | 0.00 | 0.00 | 0.00 | 0.00 | +nan | 484 |
| 20270102/04 | 3 | 0 | 0.00 | 0.00 | 0.00 | 0.00 | +nan | 484 |
| 20270102/05 | 3 | 1 | 0.05 | -2.65 | -2.60 | -2.64 | +0.50 | 494 |
| 20270102/06 | 3 | 0 | 0.04 | -0.36 | -0.32 | -0.35 | +nan | 494 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 4.56 | -35.43 | -30.87 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 6.18 | -26.52 | -20.35 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 8.36 | -22.84 | -14.48 |
| Will Trump veto the chip export bill? | 9.00 | -21.07 | -12.06 |
| Will Spider-Man die in Avengers: Doomsday? | 22.86 | -32.00 | -9.15 |
| Teyonah Parris as Monica Rambeau? | 2.27 | -8.06 | -5.78 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 4.07 | -8.07 | -4.00 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 3.89 | -7.60 | -3.70 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.03 | 0.00 | 3.03 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 6.41 | -2.90 | 3.51 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 7.70 | -1.23 | 6.47 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.85 | 9.00 | 9.85 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 7.33 | 9.91 | 17.24 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.68 | 25.73 | 35.41 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 11.66 | 26.45 | 38.11 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 11.25 | 28.48 | 39.72 |