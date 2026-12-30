# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 270 (232.5 h of data).
- **Reward:** $171.38 (pessimistic $64.76, optimistic $267.43).
- **Fill PnL** (marked to mid): $-118.25 on 511 fills, $11,081 traded.
- **Net:** $53.14, pessimistic $-53.49. That is about $5 per day (pessimistic $-6).
- **Hours with a positive net:** 177 of 270.

- **Open inventory now:** $324.00 across 21 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $39.72, pessimistic $-66.91. Inventory at liquidation $310.58 against $324.00 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +10.63% (pessimistic -10.70%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $10.80 (pessimistic $3.89, optimistic $16.42).
- **Fill PnL** (marked to mid): $-2.10 on 33 fills, $1,081 traded.
- **Net:** $8.70, pessimistic $1.78. That is about $10 per day (pessimistic $2).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261228/15 | 7 | 0 | 0.65 | -7.63 | -6.98 | -7.39 | +nan | 309 |
| 20261228/16 | 7 | 1 | 1.24 | -4.55 | -3.31 | -4.05 | +1.50 | 297 |
| 20261228/17 | 8 | 7 | 1.24 | 2.20 | 3.43 | 2.63 | -2.45 | 354 |
| 20261228/18 | 8 | 1 | 1.67 | -9.82 | -8.15 | -9.19 | -0.55 | 351 |
| 20261228/19 | 8 | 0 | 0.20 | 5.47 | 5.67 | 5.56 | +nan | 356 |
| 20261228/19 | 8 | 0 | 1.52 | 2.38 | 3.89 | 2.98 | +nan | 359 |
| 20261228/20 | 8 | 4 | 1.10 | 7.40 | 8.50 | 7.78 | +0.47 | 344 |
| 20261228/21 | 7 | 3 | 0.73 | -1.60 | -0.86 | -1.29 | -4.00 | 274 |
| 20261228/22 | 7 | 1 | 1.36 | 0.30 | 1.66 | 0.84 | -1.00 | 230 |
| 20261228/23 | 7 | 0 | 1.43 | 0.86 | 2.29 | 1.42 | +nan | 231 |
| 20261229/00 | 7 | 2 | 1.04 | -0.17 | 0.87 | 0.20 | +0.50 | 239 |
| 20261229/00 | 8 | 1 | 0.79 | 0.99 | 1.78 | 1.28 | -0.00 | 230 |
| 20261229/01 | 7 | 2 | 1.17 | 0.88 | 2.05 | 1.28 | +1.00 | 232 |
| 20261229/02 | 6 | 0 | 0.24 | 0.40 | 0.63 | 0.49 | +nan | 232 |
| 20261229/03 | 6 | 0 | 0.74 | 0.08 | 0.82 | 0.33 | +nan | 232 |
| 20261229/04 | 6 | 7 | 7.27 | 3.06 | 10.33 | 5.87 | -0.09 | 335 |
| 20261229/05 | 6 | 5 | 4.33 | -5.80 | -1.47 | -4.13 | -0.17 | 418 |
| 20261229/05 | 6 | 0 | 0.05 | 0.00 | 0.05 | 0.02 | +nan | 418 |
| 20261229/06 | 6 | 2 | 0.56 | 0.77 | 1.33 | 0.99 | +0.35 | 416 |
| 20261229/07 | 6 | 2 | 0.38 | 1.44 | 1.82 | 1.56 | +0.95 | 417 |
| 20261229/08 | 5 | 0 | 0.10 | -0.47 | -0.36 | -0.43 | +nan | 417 |
| 20261229/09 | 5 | 1 | 0.34 | -0.92 | -0.58 | -0.84 | -1.00 | 408 |
| 20261229/10 | 5 | 0 | 0.32 | -7.21 | -6.89 | -7.11 | +nan | 401 |
| 20261229/11 | 5 | 0 | 0.10 | 1.00 | 1.10 | 1.04 | +nan | 402 |
| 20261229/18 | 3 | 3 | 0.40 | 3.50 | 3.90 | 3.65 | +0.75 | 343 |
| 20261229/19 | 4 | 2 | 0.72 | -12.81 | -12.10 | -12.55 | -1.50 | 361 |
| 20261229/20 | 4 | 0 | 0.48 | 2.99 | 3.48 | 3.17 | +nan | 364 |
| 20261229/21 | 5 | 1 | 0.34 | 0.12 | 0.46 | 0.24 | +1.00 | 368 |
| 20261229/22 | 4 | 0 | 0.90 | 1.43 | 2.33 | 1.83 | +nan | 370 |
| 20261229/23 | 4 | 3 | 0.31 | -4.89 | -4.57 | -4.77 | +0.00 | 369 |
| 20261229/23 | 4 | 1 | 0.27 | 1.41 | 1.69 | 1.52 | +0.50 | 373 |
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
| Anthropic announces its own chip before 2028? | 14.99 | -7.90 | 7.09 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.75 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 13.41 | -1.50 | 11.91 |
| Will Trump veto the chip export bill? | 5.01 | 10.64 | 15.66 |
| Will Jake Paul win by decision? | 1.85 | 36.63 | 38.48 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 10.76 | 32.84 | 43.59 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.08 | 36.03 | 55.10 |