# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 261 (224.8 h of data).
- **Reward:** $136.16 (pessimistic $58.61, optimistic $191.91).
- **Fill PnL** (marked to mid): $-73.45 on 417 fills, $7,894 traded.
- **Net:** $62.71, pessimistic $-14.84. That is about $7 per day (pessimistic $-2).
- **Hours with a positive net:** 158 of 261.

- **Open inventory now:** $426.53 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $54.05, pessimistic $-23.50. Inventory at liquidation $417.87 against $426.53 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +12.54% (pessimistic -2.97%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $4.07 (pessimistic $1.41, optimistic $6.18).
- **Fill PnL** (marked to mid): $-2.75 on 20 fills, $622 traded.
- **Net:** $1.33, pessimistic $-1.34. That is about $2 per day (pessimistic $-2).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261228/17 | 8 | 3 | 0.34 | -2.05 | -1.71 | -1.93 | -0.27 | 413 |
| 20261228/18 | 7 | 1 | 0.05 | 1.06 | 1.11 | 1.08 | -0.05 | 416 |
| 20261228/19 | 6 | 0 | 0.02 | 0.25 | 0.28 | 0.26 | +nan | 416 |
| 20261228/19 | 6 | 0 | 0.05 | -0.66 | -0.62 | -0.65 | +nan | 415 |
| 20261228/20 | 6 | 0 | 0.06 | 0.24 | 0.30 | 0.26 | +nan | 416 |
| 20261228/21 | 5 | 0 | 0.07 | 0.39 | 0.46 | 0.42 | +nan | 416 |
| 20261228/22 | 6 | 1 | 0.05 | 0.88 | 0.93 | 0.90 | -1.00 | 398 |
| 20261228/23 | 7 | 0 | 0.11 | 1.91 | 2.02 | 1.95 | +nan | 400 |
| 20261229/00 | 6 | 5 | 0.36 | 1.35 | 1.71 | 1.50 | +0.57 | 421 |
| 20261229/00 | 5 | 0 | 0.07 | -0.41 | -0.33 | -0.38 | +nan | 421 |
| 20261229/01 | 5 | 2 | 0.12 | -5.24 | -5.12 | -5.20 | -5.50 | 478 |
| 20261229/02 | 5 | 3 | 0.26 | 2.89 | 3.15 | 2.99 | +3.00 | 422 |
| 20261229/03 | 5 | 0 | 0.21 | -0.54 | -0.33 | -0.48 | +nan | 421 |
| 20261229/04 | 5 | 0 | 0.01 | 2.08 | 2.10 | 2.09 | +nan | 423 |
| 20261229/05 | 5 | 0 | 0.04 | -2.39 | -2.35 | -2.38 | +nan | 421 |
| 20261229/05 | 5 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 421 |
| 20261229/06 | 5 | 1 | 0.02 | 2.56 | 2.58 | 2.57 | +1.50 | 424 |
| 20261229/07 | 5 | 2 | 0.06 | -1.11 | -1.05 | -1.09 | +1.07 | 398 |
| 20261229/08 | 6 | 0 | 0.49 | -2.44 | -1.95 | -2.29 | +nan | 396 |
| 20261229/09 | 6 | 3 | 0.19 | -0.02 | 0.16 | 0.04 | +0.04 | 397 |
| 20261229/10 | 6 | 0 | 0.18 | -0.13 | 0.05 | -0.05 | +nan | 396 |
| 20261229/11 | 6 | 0 | 0.11 | 0.05 | 0.16 | 0.08 | +nan | 396 |
| 20261229/18 | 5 | 0 | 0.20 | 1.23 | 1.43 | 1.31 | +nan | 398 |
| 20261229/19 | 5 | 0 | 0.55 | -0.28 | 0.27 | -0.09 | +nan | 397 |
| 20261229/20 | 5 | 0 | 0.31 | -0.38 | -0.07 | -0.25 | +nan | 397 |
| 20261229/21 | 5 | 0 | 0.10 | -1.40 | -1.29 | -1.37 | +nan | 396 |
| 20261229/22 | 5 | 0 | 0.45 | -0.76 | -0.31 | -0.56 | +nan | 395 |
| 20261229/23 | 5 | 2 | 0.19 | -0.52 | -0.34 | -0.47 | +0.00 | 457 |
| 20261229/23 | 4 | 1 | 0.10 | 1.12 | 1.21 | 1.15 | +0.50 | 397 |
| 20261230/00 | 5 | 2 | 0.45 | 2.51 | 2.96 | 2.71 | +0.83 | 403 |
| 20261230/01 | 4 | 2 | 0.23 | 4.61 | 4.84 | 4.68 | +0.80 | 415 |
| 20261230/02 | 4 | 0 | 0.13 | -0.77 | -0.64 | -0.74 | +nan | 415 |
| 20261230/03 | 5 | 0 | 0.22 | 0.31 | 0.53 | 0.37 | +nan | 415 |
| 20261230/04 | 5 | 0 | 0.29 | 0.88 | 1.18 | 0.96 | +nan | 416 |
| 20261230/04 | 5 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 416 |
| 20261230/05 | 5 | 2 | 0.25 | -1.09 | -0.84 | -1.03 | +1.50 | 416 |
| 20261230/06 | 5 | 0 | 0.18 | -1.26 | -1.08 | -1.22 | +nan | 415 |
| 20261230/07 | 5 | 2 | 0.17 | -1.09 | -0.92 | -1.04 | +0.35 | 402 |
| 20261230/08 | 5 | 5 | 0.12 | 4.50 | 4.62 | 4.53 | -0.41 | 394 |
| 20261230/09 | 6 | 0 | 0.10 | -0.71 | -0.61 | -0.68 | +nan | 394 |
| 20261230/10 | 6 | 0 | 0.01 | -0.08 | -0.06 | -0.07 | +nan | 394 |
| 20261230/10 | 6 | 0 | 0.08 | -0.94 | -0.85 | -0.91 | +nan | 393 |
| 20261230/11 | 6 | 0 | 0.43 | 0.31 | 0.75 | 0.50 | +nan | 393 |
| 20261230/12 | 6 | 2 | 0.05 | 0.40 | 0.45 | 0.42 | +1.24 | 393 |
| 20261230/13 | 7 | 0 | 0.08 | 0.29 | 0.37 | 0.33 | +nan | 393 |
| 20261230/14 | 7 | 0 | 0.04 | -0.04 | 0.00 | -0.02 | +nan | 393 |
| 20261230/15 | 6 | 2 | 0.04 | -1.61 | -1.57 | -1.59 | -0.50 | 434 |
| 20261230/15 | 5 | 0 | 0.02 | -7.03 | -7.01 | -7.03 | +nan | 427 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 4.56 | -35.43 | -30.87 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 6.18 | -26.52 | -20.35 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 8.36 | -22.84 | -14.48 |
| Will Trump veto the chip export bill? | 9.00 | -21.07 | -12.06 |
| Will Spider-Man die in Avengers: Doomsday? | 22.86 | -32.00 | -9.15 |
| Teyonah Parris as Monica Rambeau? | 2.27 | -8.06 | -5.78 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 4.01 | -8.07 | -4.06 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 3.89 | -7.60 | -3.70 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 1.97 | 0.00 | 1.97 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.03 | 0.00 | 3.03 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.85 | 9.00 | 9.85 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 5.01 | 5.24 | 10.26 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 7.33 | 8.65 | 15.98 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.68 | 25.73 | 35.41 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 11.66 | 26.45 | 38.11 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 11.25 | 28.48 | 39.72 |