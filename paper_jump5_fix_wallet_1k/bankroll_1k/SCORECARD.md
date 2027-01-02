# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 308 (265.4 h of data).
- **Reward:** $1,413.16 (pessimistic $569.32, optimistic $1,989.24).
- **Fill PnL** (marked to mid): $-724.02 on 4,245 fills, $88,210 traded.
- **Net:** $689.14, pessimistic $-154.70. That is about $62 per day (pessimistic $-14).
- **Hours with a positive net:** 187 of 308.

- **Open inventory now:** $458.40 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $671.88, pessimistic $-171.96. Inventory at liquidation $441.14 against $458.40 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +68.91% (pessimistic -15.47%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $170.19 (pessimistic $64.40, optimistic $246.78).
- **Fill PnL** (marked to mid): $-18.57 on 1,024 fills, $24,127 traded.
- **Net:** $151.62, pessimistic $45.83. That is about $171 per day (pessimistic $52).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/07 | 23 | 26 | 12.45 | -17.30 | -4.85 | -12.56 | -0.45 | 434 |
| 20261231/08 | 23 | 20 | 4.59 | 0.35 | 4.94 | 1.98 | -0.35 | 452 |
| 20261231/09 | 23 | 14 | 4.49 | -5.73 | -1.24 | -4.21 | -0.66 | 411 |
| 20261231/10 | 22 | 32 | 4.21 | -21.53 | -17.33 | -20.01 | -0.42 | 364 |
| 20261231/11 | 25 | 16 | 4.56 | -7.05 | -2.50 | -5.46 | -0.89 | 460 |
| 20261231/12 | 24 | 31 | 4.72 | 1.85 | 6.57 | 3.78 | -0.43 | 468 |
| 20261231/13 | 25 | 19 | 4.72 | -1.73 | 2.99 | -0.04 | -0.65 | 326 |
| 20261231/14 | 26 | 5 | 3.64 | 2.09 | 5.73 | 3.35 | -0.96 | 417 |
| 20261231/15 | 26 | 19 | 3.78 | -4.71 | -0.93 | -3.41 | +0.03 | 478 |
| 20261231/16 | 25 | 0 | 1.95 | 2.86 | 4.80 | 3.46 | +nan | 481 |
| 20261231/16 | 28 | 7 | 2.42 | -0.66 | 1.76 | 0.21 | +0.26 | 546 |
| 20261231/17 | 27 | 37 | 5.34 | -0.86 | 4.49 | 1.40 | +0.20 | 549 |
| 20261231/18 | 28 | 27 | 5.79 | -6.28 | -0.49 | -3.24 | +0.18 | 459 |
| 20261231/19 | 26 | 52 | 13.47 | -16.80 | -3.33 | -11.70 | -1.08 | 510 |
| 20261231/20 | 24 | 37 | 12.01 | -40.41 | -28.40 | -36.01 | +0.48 | 436 |
| 20261231/21 | 24 | 32 | 11.04 | -1.59 | 9.45 | 2.77 | -0.30 | 458 |
| 20261231/21 | 23 | 15 | 1.47 | -13.25 | -11.78 | -12.71 | -1.74 | 575 |
| 20261231/22 | 23 | 92 | 10.05 | 38.98 | 49.02 | 42.59 | +1.08 | 447 |
| 20261231/23 | 25 | 96 | 30.66 | -3.66 | 27.00 | 7.69 | +0.41 | 433 |
| 20270101/00 | 26 | 44 | 14.40 | -41.11 | -26.71 | -35.88 | -0.77 | 385 |
| 20270101/01 | 27 | 22 | 16.52 | 17.02 | 33.54 | 23.18 | -0.33 | 462 |
| 20270101/02 | 26 | 47 | 15.44 | -24.29 | -8.85 | -18.74 | -0.89 | 429 |
| 20270101/03 | 26 | 7 | 4.20 | -9.04 | -4.83 | -7.51 | -2.50 | 481 |
| 20270101/09 | 24 | 7 | 1.15 | -26.76 | -25.61 | -26.36 | -0.55 | 447 |
| 20270101/10 | 24 | 39 | 9.12 | 4.35 | 13.47 | 7.55 | +0.07 | 305 |
| 20270101/11 | 25 | 12 | 6.43 | -0.04 | 6.39 | 1.87 | +0.09 | 436 |
| 20270101/12 | 26 | 13 | 4.67 | 6.70 | 11.38 | 8.40 | +0.47 | 386 |
| 20270101/13 | 27 | 13 | 6.60 | -9.86 | -3.25 | -7.62 | +0.00 | 389 |
| 20270101/14 | 27 | 15 | 9.10 | -0.29 | 8.81 | 2.90 | +0.74 | 364 |
| 20270101/15 | 26 | 6 | 3.05 | 4.16 | 7.22 | 5.27 | -0.21 | 402 |
| 20270101/15 | 26 | 17 | 7.99 | 14.70 | 22.69 | 17.55 | -0.16 | 415 |
| 20270101/16 | 26 | 36 | 15.84 | 10.74 | 26.58 | 16.72 | -0.12 | 398 |
| 20270101/17 | 26 | 32 | 12.45 | -6.44 | 6.02 | -1.63 | +0.11 | 329 |
| 20270101/18 | 27 | 100 | 18.99 | 3.99 | 22.98 | 11.47 | +0.25 | 384 |
| 20270101/19 | 28 | 65 | 14.11 | -5.93 | 8.19 | -0.69 | -0.52 | 482 |
| 20270101/20 | 27 | 149 | 11.64 | 6.03 | 17.68 | 10.37 | -0.19 | 295 |
| 20270101/20 | 28 | 52 | 6.92 | -6.16 | 0.75 | -3.48 | +0.24 | 337 |
| 20270101/21 | 28 | 220 | 15.39 | -0.54 | 14.85 | 5.03 | -0.49 | 502 |
| 20270101/22 | 26 | 188 | 6.43 | 18.19 | 24.62 | 20.56 | +0.35 | 346 |
| 20270101/23 | 19 | 6 | 3.18 | -6.36 | -3.18 | -4.76 | -1.48 | 399 |
| 20270102/00 | 18 | 14 | 2.40 | -14.04 | -11.63 | -12.91 | -3.96 | 464 |
| 20270102/01 | 16 | 5 | 2.75 | -36.68 | -33.93 | -35.38 | -2.12 | 395 |
| 20270102/02 | 19 | 2 | 0.39 | 21.60 | 21.99 | 21.76 | +2.70 | 433 |
| 20270102/02 | 18 | 12 | 1.65 | -12.92 | -11.27 | -12.22 | -1.09 | 337 |
| 20270102/03 | 21 | 9 | 2.63 | -29.20 | -26.57 | -28.13 | -1.68 | 322 |
| 20270102/04 | 21 | 5 | 2.41 | 20.05 | 22.46 | 21.13 | +0.27 | 371 |
| 20270102/05 | 22 | 3 | 3.63 | -21.71 | -18.09 | -19.96 | -0.12 | 550 |
| 20270102/06 | 20 | 11 | 2.39 | 21.06 | 23.45 | 22.03 | -0.72 | 458 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -35.88 | -34.65 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.87 | -46.86 | -33.99 |
| Next Grok Model (4.8+) released by January 7, 2027? | 8.27 | -32.67 | -24.40 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.93 | -28.28 | -24.35 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.57 | -31.68 | -24.11 |
| US x Iran effective ceasefire continues through January 4, 2027? | 7.04 | -29.81 | -22.76 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.42 | -23.50 | -20.08 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.56 | -20.00 | -19.44 |
| O/U 7.5 Rounds | 28.06 | 17.40 | 45.47 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 13.26 | 34.07 | 47.34 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 35.16 | 13.36 | 48.52 |
| Israel x Iran ceasefire continues through January 1, 2027? | 26.01 | 25.91 | 51.92 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.53 | 36.83 | 56.36 |
| Will 4 Jensen Huang affairs be reported by December 31? | 28.35 | 37.97 | 66.32 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |
| Israel x Iran ceasefire continues through January 2, 2027? | 54.17 | 52.93 | 107.10 |