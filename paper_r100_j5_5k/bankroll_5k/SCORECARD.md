# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 344 (295.8 h of data).
- **Reward:** $2,122.63 (pessimistic $847.05, optimistic $3,114.22).
- **Fill PnL** (marked to mid): $-949.57 on 5,548 fills, $128,403 traded.
- **Net:** $1,173.06, pessimistic $-102.53. That is about $95 per day (pessimistic $-8).
- **Hours with a positive net:** 211 of 344.

- **Open inventory now:** $3,983.65 across 197 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $973.41, pessimistic $-302.18. Inventory at liquidation $3,784.00 against $3,983.65 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +23.46% (pessimistic -2.05%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 49 markets with about $5,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $170.79 (pessimistic $67.31, optimistic $246.13).
- **Fill PnL** (marked to mid): $-179.85 on 925 fills, $22,775 traded.
- **Net:** $-9.07, pessimistic $-112.55. That is about $-11 per day (pessimistic $-133).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20270102/01 | 44 | 2 | 3.96 | -11.36 | -7.39 | -9.33 | -0.27 | 4,040 |
| 20270102/02 | 43 | 0 | 0.35 | 9.97 | 10.32 | 10.09 | +nan | 4,050 |
| 20270102/02 | 40 | 3 | 1.80 | 11.68 | 13.48 | 12.38 | +0.19 | 4,068 |
| 20270102/03 | 44 | 5 | 2.28 | -16.16 | -13.88 | -15.29 | +0.01 | 4,079 |
| 20270102/04 | 46 | 4 | 3.82 | -8.55 | -4.73 | -7.13 | -1.53 | 4,076 |
| 20270102/05 | 46 | 5 | 3.01 | 1.41 | 4.42 | 2.54 | +0.37 | 4,146 |
| 20270102/06 | 47 | 5 | 1.85 | -17.40 | -15.55 | -16.68 | +0.64 | 4,163 |
| 20270102/07 | 43 | 6 | 2.31 | -13.69 | -11.38 | -12.85 | -1.70 | 4,121 |
| 20270102/07 | 43 | 1 | 1.85 | -8.01 | -6.16 | -7.36 | -0.50 | 4,110 |
| 20270102/08 | 44 | 24 | 5.96 | -10.35 | -4.39 | -8.16 | -0.82 | 4,047 |
| 20270102/09 | 45 | 12 | 5.78 | 5.02 | 10.81 | 7.05 | +0.06 | 4,063 |
| 20270102/10 | 49 | 80 | 9.37 | -26.86 | -17.50 | -23.24 | -1.54 | 3,984 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Variational launch a token by December 31, 2026? | 16.66 | -128.23 | -111.57 |
| Will the median home value in the US be less than $403,000 on December 31? | 9.49 | -62.47 | -52.98 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.88 | -62.43 | -51.55 |
| Will the Fed increase interest rates by 25 bps after the June 2027 meeting? | 4.53 | -49.20 | -44.67 |
| Israel x Iran ceasefire continues through January 5, 2027? | 14.64 | -57.50 | -42.86 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 5.24 | -47.93 | -42.69 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Trump veto the chip export bill? | 17.06 | -56.13 | -39.07 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 2.86 | 51.30 | 54.16 |
| Cuba leader Miguel Diaz-Canel in US custody by June 30, 2027? | 24.54 | 31.49 | 56.03 |
| US x Iran effective ceasefire continues through January 2, 2027? | 29.00 | 27.20 | 56.20 |
| Israel x Iran ceasefire continues through January 31, 2027? | 21.42 | 38.92 | 60.34 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 27.62 | 48.91 | 76.53 |
| Will 4 Jensen Huang affairs be reported by December 31? | 34.19 | 44.94 | 79.13 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 18.90 | 63.29 | 82.19 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 38.18 | 59.54 | 97.73 |