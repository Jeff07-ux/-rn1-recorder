# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 71 (61.5 h of data).
- **Reward:** $97.16 (pessimistic $38.40, optimistic $155.15).
- **Fill PnL** (marked to mid): $-162.54 on 223 fills, $4,848 traded.
- **Net:** $-65.38, pessimistic $-124.15. That is about $-26 per day (pessimistic $-48).
- **Hours with a positive net:** 38 of 71.

- **Open inventory now:** $663.52 across 19 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-90.92, pessimistic $-149.69. Inventory at liquidation $637.98 against $663.52 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -6.54% (pessimistic -12.41%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $43.68 (pessimistic $16.62, optimistic $68.71).
- **Fill PnL** (marked to mid): $-40.06 on 109 fills, $2,457 traded.
- **Net:** $3.62, pessimistic $-23.44. That is about $4 per day (pessimistic $-27).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/18 | 11 | 0 | 0.27 | -19.12 | -18.86 | -19.01 | +nan | 170 |
| 20261220/19 | 10 | 0 | 0.50 | 0.00 | 0.50 | 0.16 | +nan | 170 |
| 20261220/20 | 12 | 1 | 1.65 | -14.50 | -12.84 | -13.90 | +1.50 | 214 |
| 20261220/21 | 11 | 1 | 1.49 | -0.03 | 1.46 | 0.59 | +0.50 | 265 |
| 20261220/22 | 10 | 8 | 3.08 | -9.76 | -6.67 | -8.29 | -3.88 | 220 |
| 20261220/23 | 8 | 0 | 0.72 | 0.14 | 0.87 | 0.46 | +nan | 220 |
| 20261220/23 | 9 | 2 | 1.58 | -11.38 | -9.81 | -10.70 | -10.39 | 255 |
| 20261221/00 | 10 | 2 | 0.83 | 1.30 | 2.13 | 1.63 | -1.50 | 215 |
| 20261221/01 | 10 | 5 | 1.54 | 0.17 | 1.72 | 0.76 | -0.66 | 256 |
| 20261221/02 | 12 | 6 | 1.84 | 6.65 | 8.49 | 7.34 | -0.33 | 277 |
| 20261221/03 | 12 | 8 | 1.64 | -9.12 | -7.48 | -8.46 | -4.34 | 392 |
| 20261221/04 | 10 | 5 | 0.71 | -8.74 | -8.02 | -8.42 | -4.67 | 298 |
| 20261221/04 | 11 | 0 | 0.38 | 1.87 | 2.25 | 2.01 | +nan | 300 |
| 20261221/05 | 12 | 6 | 1.44 | 8.32 | 9.77 | 8.90 | -1.91 | 289 |
| 20261221/06 | 11 | 4 | 1.53 | -12.19 | -10.65 | -11.53 | -2.60 | 300 |
| 20261221/07 | 7 | 4 | 0.88 | -7.79 | -6.91 | -7.39 | -5.35 | 322 |
| 20261221/08 | 9 | 4 | 0.82 | 4.02 | 4.84 | 4.36 | -3.59 | 245 |
| 20261221/09 | 9 | 4 | 0.64 | -0.78 | -0.14 | -0.52 | +0.66 | 262 |
| 20261221/10 | 8 | 0 | 0.10 | 1.07 | 1.17 | 1.11 | +nan | 263 |
| 20261221/10 | 10 | 7 | 1.16 | -5.64 | -4.49 | -5.16 | -1.08 | 296 |
| 20261221/11 | 9 | 2 | 0.53 | -1.98 | -1.45 | -1.78 | -0.00 | 316 |
| 20261221/12 | 11 | 1 | 0.94 | 2.50 | 3.45 | 2.83 | -0.50 | 302 |
| 20261221/13 | 9 | 1 | 1.91 | 1.75 | 3.66 | 2.46 | +2.00 | 325 |
| 20261221/14 | 11 | 4 | 2.83 | -7.83 | -4.99 | -6.77 | -1.43 | 502 |
| 20261221/15 | 10 | 4 | 2.08 | -2.78 | -0.69 | -1.99 | -5.23 | 564 |
| 20261221/15 | 10 | 0 | 1.55 | -0.34 | 1.21 | 0.21 | +nan | 563 |
| 20261221/16 | 12 | 1 | 2.44 | 6.12 | 8.56 | 7.06 | +2.00 | 554 |
| 20261221/17 | 12 | 0 | 1.72 | -7.44 | -5.72 | -6.71 | +nan | 546 |
| 20261221/18 | 10 | 3 | 1.78 | 17.00 | 18.78 | 17.71 | +2.32 | 410 |
| 20261221/19 | 11 | 7 | 2.35 | 4.56 | 6.91 | 5.47 | +2.96 | 449 |
| 20261221/20 | 12 | 13 | 1.57 | 2.01 | 3.58 | 2.64 | -1.22 | 395 |
| 20261221/23 | 14 | 3 | 1.74 | 16.63 | 18.37 | 17.26 | +0.12 | 424 |
| 20261222/00 | 12 | 3 | 1.48 | -8.15 | -6.66 | -7.63 | -0.93 | 438 |
| 20261222/01 | 11 | 7 | 2.53 | -7.01 | -4.48 | -5.99 | +0.65 | 461 |
| 20261222/02 | 14 | 4 | 1.34 | -20.24 | -18.90 | -19.73 | +0.35 | 516 |
| 20261222/03 | 12 | 6 | 1.84 | -7.12 | -5.27 | -6.33 | +1.02 | 499 |
| 20261222/04 | 11 | 1 | 0.78 | 5.14 | 5.92 | 5.44 | -2.50 | 475 |
| 20261222/04 | 10 | 3 | 0.47 | 13.53 | 14.00 | 13.72 | -0.63 | 438 |
| 20261222/05 | 12 | 6 | 1.40 | -4.34 | -2.94 | -3.81 | -1.22 | 477 |
| 20261222/06 | 11 | 8 | 1.46 | 2.77 | 4.23 | 3.34 | -0.40 | 491 |
| 20261222/07 | 12 | 6 | 2.14 | -1.54 | 0.60 | -0.79 | -1.96 | 418 |
| 20261222/08 | 11 | 9 | 3.11 | -8.55 | -5.43 | -7.41 | -1.99 | 544 |
| 20261222/09 | 12 | 1 | 1.96 | -0.58 | 1.38 | 0.13 | +0.50 | 530 |
| 20261222/10 | 12 | 3 | 0.56 | -2.02 | -1.46 | -1.79 | -0.12 | 656 |
| 20261222/10 | 11 | 6 | 2.99 | -4.50 | -1.51 | -3.29 | -0.53 | 764 |
| 20261222/11 | 9 | 6 | 1.86 | 0.22 | 2.08 | 0.90 | -2.07 | 611 |
| 20261222/12 | 11 | 4 | 2.58 | -23.17 | -20.58 | -22.25 | -4.22 | 739 |
| 20261222/13 | 11 | 5 | 1.94 | -10.29 | -8.35 | -9.59 | +1.28 | 664 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.45 | -33.33 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 3.71 | -32.00 | -28.29 |
| Democratic 2028 presidential odds 66-68% on December 25? | 0.20 | -14.60 | -14.40 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.50 | -13.74 | -11.24 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.80 | -9.94 | -9.14 |
| Anthropic announces its own chip before 2028? | 5.15 | -13.50 | -8.35 |
| Will PPI YoY be 5.2% or less in December? | 0.19 | -7.60 | -7.41 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 0.85 | -8.13 | -7.28 |
| Will the median home value in the US be less than $403,000 on December 31? | 2.08 | 0.00 | 2.08 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 1.97 | 0.20 | 2.17 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.65 | 2.31 | 3.96 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 6.44 | -2.35 | 4.09 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 2.44 | 4.50 | 6.94 |
| Will 4 Jensen Huang affairs be reported by December 31? | 5.69 | 5.05 | 10.75 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.76 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |