# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 77 (66.6 h of data).
- **Reward:** $66.23 (pessimistic $25.95, optimistic $107.88).
- **Fill PnL** (marked to mid): $-142.57 on 134 fills, $3,485 traded.
- **Net:** $-76.33, pessimistic $-116.62. That is about $-28 per day (pessimistic $-42).
- **Hours with a positive net:** 47 of 77.

- **Open inventory now:** $351.74 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-86.58, pessimistic $-126.87. Inventory at liquidation $341.49 against $351.74 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -15.27% (pessimistic -23.32%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $19.00 (pessimistic $6.87, optimistic $29.06).
- **Fill PnL** (marked to mid): $-68.08 on 57 fills, $1,483 traded.
- **Net:** $-49.08, pessimistic $-61.22. That is about $-56 per day (pessimistic $-70).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/23 | 5 | 1 | 1.00 | -13.00 | -12.00 | -12.60 | -11.50 | 168 |
| 20261221/00 | 5 | 2 | 0.82 | 1.36 | 2.18 | 1.68 | -1.50 | 128 |
| 20261221/01 | 5 | 5 | 1.23 | 0.35 | 1.57 | 0.83 | -0.66 | 170 |
| 20261221/02 | 6 | 6 | 1.27 | 6.19 | 7.46 | 6.66 | -0.33 | 190 |
| 20261221/03 | 5 | 3 | 1.12 | 0.57 | 1.69 | 1.00 | +0.75 | 317 |
| 20261221/04 | 5 | 5 | 0.54 | -4.97 | -4.43 | -4.73 | -0.50 | 239 |
| 20261221/04 | 6 | 1 | 0.33 | 1.87 | 2.20 | 2.00 | +1.50 | 190 |
| 20261221/05 | 6 | 7 | 1.01 | -2.62 | -1.60 | -2.22 | -1.78 | 204 |
| 20261221/06 | 6 | 3 | 1.06 | -11.17 | -10.11 | -10.75 | -3.06 | 203 |
| 20261221/07 | 4 | 0 | 0.86 | 1.35 | 2.21 | 1.70 | +nan | 205 |
| 20261221/08 | 4 | 0 | 0.63 | -0.57 | 0.06 | -0.32 | +nan | 204 |
| 20261221/09 | 4 | 3 | 0.51 | -0.16 | 0.35 | 0.03 | +0.50 | 227 |
| 20261221/10 | 3 | 0 | 0.04 | 1.26 | 1.31 | 1.28 | +nan | 228 |
| 20261221/10 | 4 | 2 | 0.68 | -5.36 | -4.68 | -5.10 | -2.00 | 302 |
| 20261221/11 | 2 | 2 | 0.28 | 2.72 | 3.00 | 2.82 | -0.00 | 226 |
| 20261221/12 | 3 | 2 | 0.30 | -0.43 | -0.13 | -0.31 | -0.50 | 191 |
| 20261221/13 | 4 | 7 | 1.42 | -15.77 | -14.35 | -15.23 | -3.95 | 297 |
| 20261221/14 | 4 | 2 | 1.07 | 5.09 | 6.16 | 5.50 | -4.30 | 264 |
| 20261221/15 | 4 | 3 | 0.84 | -0.41 | 0.43 | -0.06 | +0.58 | 280 |
| 20261221/15 | 5 | 0 | 0.65 | -5.22 | -4.57 | -4.95 | +nan | 274 |
| 20261221/16 | 5 | 0 | 1.05 | 1.18 | 2.23 | 1.60 | +nan | 276 |
| 20261221/17 | 5 | 0 | 0.93 | -1.35 | -0.42 | -0.99 | +nan | 274 |
| 20261221/18 | 5 | 1 | 1.07 | 9.67 | 10.75 | 10.09 | +2.00 | 262 |
| 20261221/19 | 5 | 5 | 0.93 | -20.68 | -19.74 | -20.30 | +0.03 | 282 |
| 20261221/20 | 5 | 0 | 1.07 | -1.93 | -0.87 | -1.48 | +nan | 280 |
| 20261221/23 | 6 | 2 | 1.84 | -23.57 | -21.73 | -22.96 | -0.65 | 272 |
| 20261222/00 | 6 | 2 | 1.22 | -8.74 | -7.52 | -8.30 | -1.27 | 299 |
| 20261222/01 | 5 | 8 | 0.78 | 5.51 | 6.29 | 5.79 | -0.26 | 313 |
| 20261222/02 | 7 | 3 | 0.33 | -6.00 | -5.67 | -5.88 | +0.80 | 376 |
| 20261222/03 | 6 | 5 | 0.25 | -10.77 | -10.52 | -10.68 | -1.35 | 381 |
| 20261222/04 | 5 | 2 | 0.48 | 3.42 | 3.90 | 3.59 | -1.75 | 495 |
| 20261222/04 | 4 | 2 | 0.08 | 9.34 | 9.42 | 9.37 | -0.50 | 459 |
| 20261222/05 | 5 | 6 | 0.40 | -20.73 | -20.33 | -20.58 | -1.41 | 354 |
| 20261222/06 | 5 | 1 | 0.42 | 0.42 | 0.84 | 0.55 | -0.85 | 349 |
| 20261222/07 | 5 | 6 | 1.12 | -1.53 | -0.41 | -1.17 | -1.96 | 275 |
| 20261222/08 | 6 | 6 | 1.57 | -2.40 | -0.83 | -1.86 | +0.50 | 361 |
| 20261222/09 | 6 | 0 | 0.39 | -0.75 | -0.37 | -0.61 | +nan | 360 |
| 20261222/10 | 7 | 0 | 0.09 | -1.60 | -1.51 | -1.56 | +nan | 359 |
| 20261222/10 | 7 | 4 | 0.82 | -0.58 | 0.23 | -0.27 | -0.16 | 446 |
| 20261222/11 | 5 | 4 | 0.68 | 1.63 | 2.31 | 1.86 | -0.92 | 360 |
| 20261222/12 | 6 | 1 | 0.78 | -0.19 | 0.58 | 0.10 | +1.25 | 352 |
| 20261222/13 | 6 | 0 | 0.81 | -1.13 | -0.32 | -0.85 | +nan | 351 |
| 20261222/14 | 7 | 0 | 0.36 | -1.21 | -0.85 | -1.07 | +nan | 350 |
| 20261222/15 | 7 | 0 | 0.37 | 0.78 | 1.14 | 0.92 | +nan | 351 |
| 20261222/15 | 7 | 0 | 0.43 | 0.00 | 0.43 | 0.19 | +nan | 351 |
| 20261222/16 | 7 | 2 | 1.18 | 2.41 | 3.60 | 2.87 | -1.50 | 351 |
| 20261222/17 | 7 | 3 | 1.85 | -5.80 | -3.95 | -5.12 | +0.28 | 356 |
| 20261222/18 | 6 | 0 | 1.68 | -4.65 | -2.97 | -4.05 | +nan | 352 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.29 | -48.09 | -41.80 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 4.76 | -31.54 | -26.78 |
| Will Spider-Man die in Avengers: Doomsday? | 4.58 | -21.86 | -17.28 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.56 | -13.74 | -11.17 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -9.94 | -9.19 |
| Anthropic announces its own chip before 2028? | 5.35 | -13.50 | -8.15 |
| Will PPI YoY be 5.2% or less in December? | 0.59 | -7.00 | -6.41 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 2.66 | -6.22 | -3.56 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 1.79 | 0.00 | 1.79 |
| Will the median home value in the US be less than $403,000 on December 31? | 2.08 | 0.00 | 2.08 |
| Will India’s Unemployment Rate increase in December? | 2.09 | 0.00 | 2.09 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 2.53 | 0.00 | 2.53 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.12 | 0.35 | 3.47 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.15 | 3.95 | 7.10 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.75 |
| Will 4 Jensen Huang affairs be reported by December 31? | 5.44 | 10.00 | 15.44 |