# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 301 (259.9 h of data).
- **Reward:** $198.05 (pessimistic $73.76, optimistic $307.24).
- **Fill PnL** (marked to mid): $-182.09 on 587 fills, $13,141 traded.
- **Net:** $15.95, pessimistic $-108.34. That is about $1 per day (pessimistic $-10).
- **Hours with a positive net:** 197 of 301.

- **Open inventory now:** $300.55 across 24 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $4.52, pessimistic $-119.77. Inventory at liquidation $289.12 against $300.55 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +3.19% (pessimistic -21.67%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $24.59 (pessimistic $8.31, optimistic $37.06).
- **Fill PnL** (marked to mid): $-61.65 on 73 fills, $1,893 traded.
- **Net:** $-37.07, pessimistic $-53.34. That is about $-42 per day (pessimistic $-60).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/00 | 4 | 2 | 0.47 | -2.36 | -1.89 | -2.16 | +0.86 | 378 |
| 20261230/01 | 5 | 2 | 0.44 | 3.46 | 3.90 | 3.60 | -0.00 | 319 |
| 20261230/02 | 6 | 0 | 0.32 | 1.43 | 1.75 | 1.53 | +nan | 321 |
| 20261230/03 | 7 | 1 | 0.33 | -4.97 | -4.64 | -4.86 | +1.00 | 275 |
| 20261230/04 | 8 | 1 | 0.46 | 1.67 | 2.13 | 1.84 | -0.50 | 268 |
| 20261230/04 | 8 | 0 | 0.03 | 0.00 | 0.03 | 0.01 | +nan | 268 |
| 20261230/05 | 8 | 4 | 0.84 | 9.41 | 10.25 | 9.69 | -1.10 | 264 |
| 20261230/06 | 8 | 3 | 0.21 | 1.98 | 2.18 | 2.04 | +1.16 | 259 |
| 20261230/07 | 8 | 3 | 0.30 | -1.93 | -1.63 | -1.82 | +0.77 | 248 |
| 20261230/08 | 8 | 2 | 0.47 | 4.79 | 5.26 | 4.95 | -0.50 | 241 |
| 20261230/09 | 8 | 0 | 0.87 | -0.92 | -0.05 | -0.62 | +nan | 240 |
| 20261230/10 | 8 | 0 | 0.08 | -0.00 | 0.08 | 0.03 | +nan | 240 |
| 20261230/10 | 8 | 0 | 0.29 | -1.87 | -1.59 | -1.78 | +nan | 238 |
| 20261230/11 | 8 | 2 | 0.68 | 0.81 | 1.48 | 1.10 | +0.65 | 243 |
| 20261230/12 | 8 | 0 | 0.10 | -0.65 | -0.55 | -0.61 | +nan | 243 |
| 20261230/13 | 8 | 3 | 0.55 | -4.26 | -3.71 | -4.07 | -4.84 | 324 |
| 20261230/14 | 8 | 0 | 0.92 | -0.43 | 0.49 | -0.17 | +nan | 324 |
| 20261230/15 | 5 | 0 | 0.25 | 1.93 | 2.17 | 2.01 | +nan | 326 |
| 20261230/15 | 5 | 0 | 0.06 | 0.48 | 0.54 | 0.50 | +nan | 326 |
| 20261230/16 | 5 | 0 | 0.32 | -2.25 | -1.93 | -2.15 | +nan | 324 |
| 20261230/17 | 5 | 0 | 0.31 | 0.00 | 0.31 | 0.10 | +nan | 324 |
| 20261230/18 | 5 | 2 | 0.42 | 2.35 | 2.77 | 2.49 | +0.34 | 246 |
| 20261230/19 | 6 | 0 | 0.27 | 0.06 | 0.33 | 0.15 | +nan | 246 |
| 20261230/20 | 6 | 1 | 0.46 | -4.76 | -4.30 | -4.60 | -0.50 | 327 |
| 20261230/21 | 5 | 1 | 0.11 | 2.43 | 2.54 | 2.48 | -1.50 | 246 |
| 20261231/00 | 8 | 1 | 0.17 | 0.22 | 0.39 | 0.28 | +1.45 | 248 |
| 20261231/01 | 9 | 11 | 0.52 | 2.10 | 2.62 | 2.24 | -0.78 | 344 |
| 20261231/02 | 9 | 2 | 0.04 | 2.54 | 2.58 | 2.56 | +0.91 | 351 |
| 20261231/03 | 9 | 0 | 0.11 | -4.63 | -4.52 | -4.59 | +nan | 346 |
| 20261231/04 | 9 | 2 | 0.81 | -2.09 | -1.29 | -1.83 | +2.59 | 250 |
| 20261231/05 | 10 | 4 | 0.37 | 4.45 | 4.82 | 4.57 | +1.50 | 250 |
| 20261231/05 | 10 | 6 | 1.48 | -4.12 | -2.65 | -3.59 | -1.66 | 322 |
| 20261231/06 | 9 | 4 | 0.47 | 2.41 | 2.87 | 2.57 | +0.36 | 264 |
| 20261231/07 | 10 | 1 | 2.69 | 0.97 | 3.66 | 2.06 | +1.00 | 273 |
| 20261231/08 | 10 | 5 | 1.50 | -4.30 | -2.80 | -3.77 | -0.76 | 269 |
| 20261231/09 | 10 | 5 | 4.21 | -12.99 | -8.78 | -11.49 | -1.23 | 401 |
| 20261231/10 | 10 | 2 | 1.66 | -6.80 | -5.14 | -6.20 | -1.46 | 344 |
| 20261231/11 | 10 | 1 | 1.41 | -0.23 | 1.18 | 0.22 | -2.00 | 299 |
| 20261231/12 | 10 | 7 | 1.31 | 1.20 | 2.52 | 1.62 | -0.61 | 363 |
| 20261231/13 | 11 | 3 | 0.80 | 2.17 | 2.97 | 2.41 | -1.90 | 319 |
| 20261231/14 | 10 | 0 | 0.69 | -0.87 | -0.18 | -0.71 | +nan | 318 |
| 20261231/15 | 10 | 0 | 0.60 | 0.53 | 1.13 | 0.69 | +nan | 318 |
| 20261231/16 | 10 | 0 | 0.28 | 0.12 | 0.39 | 0.18 | +nan | 319 |
| 20261231/16 | 10 | 0 | 0.38 | -0.31 | 0.07 | -0.23 | +nan | 318 |
| 20261231/17 | 10 | 0 | 0.56 | 0.57 | 1.13 | 0.69 | +nan | 319 |
| 20261231/18 | 10 | 0 | 0.71 | 0.90 | 1.60 | 1.07 | +nan | 320 |
| 20261231/19 | 9 | 10 | 1.09 | -17.02 | -15.93 | -16.66 | -2.39 | 343 |
| 20261231/20 | 10 | 8 | 2.60 | -28.87 | -26.28 | -27.91 | -0.17 | 301 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.29 | -48.09 | -41.80 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 4.76 | -31.54 | -26.78 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 7.45 | -25.69 | -18.25 |
| Will Paul win by KO/TKO/DQ? | 3.66 | -21.14 | -17.49 |
| Will Spider-Man die in Avengers: Doomsday? | 4.58 | -21.86 | -17.28 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.46 | -20.72 | -17.26 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.31 | -16.85 | -12.54 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -9.94 | -9.19 |
| US x Cuba effective ceasefire continues through December 30, 2026? | 5.65 | 1.00 | 6.65 |
| Anthropic announces its own chip before 2028? | 15.47 | -7.90 | 7.57 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.75 |
| Will Trump veto the chip export bill? | 5.33 | 9.12 | 14.44 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 15.01 | 2.45 | 17.46 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.87 | -1.21 | 18.65 |
| Will Jake Paul win by decision? | 1.85 | 36.63 | 38.48 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 10.76 | 32.84 | 43.59 |