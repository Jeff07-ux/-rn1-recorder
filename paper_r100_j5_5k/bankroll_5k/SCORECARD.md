# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 332 (285.7 h of data).
- **Reward:** $2,080.29 (pessimistic $830.75, optimistic $3,054.09).
- **Fill PnL** (marked to mid): $-865.28 on 5,401 fills, $124,919 traded.
- **Net:** $1,215.01, pessimistic $-34.53. That is about $102 per day (pessimistic $-3).
- **Hours with a positive net:** 207 of 332.

- **Open inventory now:** $4,038.22 across 190 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1,013.31, pessimistic $-236.23. Inventory at liquidation $3,836.52 against $4,038.22 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +24.30% (pessimistic -0.69%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 45 markets with about $5,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $201.38 (pessimistic $77.79, optimistic $291.10).
- **Fill PnL** (marked to mid): $-140.69 on 1,001 fills, $24,136 traded.
- **Net:** $60.68, pessimistic $-62.90. That is about $70 per day (pessimistic $-73).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/01 | 52 | 3 | 3.44 | -4.42 | -0.98 | -3.18 | +0.50 | 4,178 |
| 20261231/02 | 55 | 9 | 3.80 | -19.57 | -15.77 | -18.14 | -0.27 | 4,110 |
| 20261231/03 | 51 | 16 | 4.22 | -9.95 | -5.73 | -8.24 | -0.90 | 4,223 |
| 20261231/04 | 54 | 24 | 11.41 | -4.40 | 7.01 | 0.37 | -0.03 | 4,460 |
| 20261231/05 | 52 | 38 | 10.00 | -52.41 | -42.41 | -47.71 | -0.40 | 4,572 |
| 20261231/05 | 54 | 5 | 5.56 | 42.09 | 47.65 | 44.42 | +0.71 | 4,594 |
| 20261231/06 | 52 | 20 | 7.98 | 3.87 | 11.84 | 6.74 | -0.86 | 4,511 |
| 20261231/07 | 48 | 12 | 12.45 | 19.08 | 31.53 | 23.92 | +0.05 | 4,337 |
| 20261231/08 | 48 | 15 | 5.30 | -9.37 | -4.08 | -7.48 | -0.20 | 4,350 |
| 20261231/09 | 51 | 21 | 10.04 | 6.23 | 16.27 | 9.82 | -0.33 | 4,485 |
| 20261231/10 | 50 | 16 | 4.59 | -22.33 | -17.75 | -20.83 | -0.31 | 4,389 |
| 20261231/11 | 54 | 9 | 5.63 | 0.12 | 5.75 | 2.23 | -2.05 | 4,284 |
| 20261231/12 | 55 | 9 | 3.99 | -10.81 | -6.82 | -9.43 | -0.38 | 4,234 |
| 20261231/13 | 54 | 16 | 7.07 | -10.41 | -3.34 | -7.74 | -1.87 | 4,223 |
| 20261231/14 | 52 | 8 | 3.37 | -1.12 | 2.25 | 0.05 | -0.61 | 4,264 |
| 20261231/15 | 53 | 5 | 2.62 | 4.90 | 7.53 | 5.74 | +0.45 | 4,461 |
| 20261231/16 | 52 | 1 | 1.57 | -9.85 | -8.27 | -9.26 | +0.50 | 4,428 |
| 20261231/16 | 52 | 3 | 1.57 | 1.71 | 3.27 | 2.26 | +0.20 | 4,448 |
| 20261231/17 | 54 | 17 | 4.65 | -13.76 | -9.12 | -12.00 | -0.12 | 4,558 |
| 20261231/18 | 53 | 22 | 4.55 | 5.84 | 10.39 | 7.73 | -0.01 | 4,597 |
| 20261231/19 | 51 | 9 | 3.94 | 7.28 | 11.23 | 8.64 | -0.06 | 4,514 |
| 20261231/20 | 52 | 30 | 10.79 | 5.63 | 16.43 | 9.64 | +0.96 | 4,519 |
| 20261231/21 | 49 | 24 | 10.74 | -3.06 | 7.68 | 1.38 | +0.49 | 4,472 |
| 20261231/21 | 47 | 7 | 1.37 | -4.52 | -3.15 | -4.05 | -1.84 | 4,452 |
| 20261231/22 | 50 | 30 | 6.21 | -9.74 | -3.53 | -7.47 | -0.73 | 4,560 |
| 20261231/23 | 48 | 61 | 17.13 | 17.38 | 34.51 | 23.65 | +2.63 | 4,573 |
| 20270101/00 | 49 | 22 | 5.58 | -7.36 | -1.78 | -5.25 | -1.21 | 4,533 |
| 20270101/01 | 48 | 23 | 8.76 | -1.34 | 7.42 | 1.59 | -0.70 | 4,562 |
| 20270101/02 | 49 | 21 | 5.70 | -35.90 | -30.20 | -33.73 | -2.40 | 4,548 |
| 20270101/03 | 50 | 6 | 3.53 | 0.30 | 3.83 | 1.86 | -2.01 | 4,517 |
| 20270101/09 | 45 | 4 | 0.74 | 19.96 | 20.70 | 20.21 | -0.89 | 4,569 |
| 20270101/10 | 45 | 4 | 5.19 | -2.54 | 2.64 | -0.21 | +0.02 | 4,534 |
| 20270101/11 | 44 | 12 | 3.40 | 5.34 | 8.74 | 6.53 | -0.04 | 4,592 |
| 20270101/12 | 46 | 7 | 3.49 | -16.35 | -12.87 | -15.13 | +0.70 | 4,577 |
| 20270101/13 | 47 | 22 | 6.15 | -22.45 | -16.30 | -20.37 | -0.42 | 4,533 |
| 20270101/14 | 46 | 11 | 7.05 | 7.57 | 14.63 | 9.96 | +0.12 | 4,460 |
| 20270101/15 | 46 | 12 | 6.16 | 10.80 | 16.96 | 13.07 | +0.14 | 4,470 |
| 20270101/15 | 47 | 14 | 6.01 | -3.33 | 2.69 | -1.08 | -0.61 | 4,544 |
| 20270101/16 | 47 | 34 | 12.82 | 8.40 | 21.22 | 12.99 | +0.10 | 4,590 |
| 20270101/17 | 46 | 15 | 9.29 | 6.26 | 15.55 | 9.78 | +0.72 | 4,560 |
| 20270101/18 | 48 | 77 | 19.37 | 5.62 | 24.99 | 13.76 | +0.29 | 4,652 |
| 20270101/19 | 48 | 31 | 12.74 | -18.37 | -5.63 | -13.40 | -0.24 | 4,639 |
| 20270101/20 | 49 | 50 | 7.27 | -27.65 | -20.38 | -24.88 | -0.39 | 4,552 |
| 20270101/20 | 48 | 64 | 6.70 | 7.72 | 14.42 | 10.34 | +0.38 | 4,494 |
| 20270101/21 | 51 | 139 | 20.93 | 34.45 | 55.38 | 42.61 | +0.12 | 4,544 |
| 20270101/22 | 49 | 322 | 18.23 | -136.68 | -118.45 | -129.82 | -0.30 | 4,065 |
| 20270101/23 | 44 | 10 | 2.70 | 0.06 | 2.76 | 1.07 | -2.90 | 4,119 |
| 20270102/00 | 45 | 10 | 6.23 | 17.16 | 23.38 | 21.00 | -0.95 | 4,038 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Variational launch a token by December 31, 2026? | 16.66 | -128.23 | -111.57 |
| Will the median home value in the US be less than $403,000 on December 31? | 9.49 | -62.47 | -52.98 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.88 | -62.43 | -51.55 |
| Israel x Iran ceasefire continues through January 5, 2027? | 14.64 | -57.50 | -42.86 |
| Will the Fed increase interest rates by 25 bps after the June 2027 meeting? | 4.47 | -47.26 | -42.79 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 5.24 | -47.93 | -42.69 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Trump veto the chip export bill? | 17.06 | -56.13 | -39.07 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 2.86 | 51.30 | 54.16 |
| US x Iran effective ceasefire continues through January 2, 2027? | 29.00 | 27.20 | 56.20 |
| Cuba leader Miguel Diaz-Canel in US custody by June 30, 2027? | 24.12 | 32.11 | 56.23 |
| Israel x Iran ceasefire continues through January 31, 2027? | 21.42 | 38.92 | 60.34 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 27.62 | 48.91 | 76.53 |
| Will 4 Jensen Huang affairs be reported by December 31? | 34.19 | 44.94 | 79.13 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 18.90 | 63.29 | 82.19 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 38.18 | 59.54 | 97.73 |