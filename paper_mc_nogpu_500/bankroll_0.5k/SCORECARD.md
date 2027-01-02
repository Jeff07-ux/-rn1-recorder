# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 227 (196.1 h of data).
- **Reward:** $598.62 (pessimistic $235.57, optimistic $820.17).
- **Fill PnL** (marked to mid): $-258.48 on 1,540 fills, $34,074 traded.
- **Net:** $340.14, pessimistic $-22.91. That is about $42 per day (pessimistic $-3).
- **Hours with a positive net:** 145 of 227.

- **Open inventory now:** $160.82 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $333.89, pessimistic $-29.16. Inventory at liquidation $154.57 against $160.82 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +68.03% (pessimistic -4.58%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $101.85 (pessimistic $36.43, optimistic $148.39).
- **Fill PnL** (marked to mid): $-155.63 on 316 fills, $8,455 traded.
- **Net:** $-53.78, pessimistic $-119.20. That is about $-62 per day (pessimistic $-138).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/02 | 12 | 3 | 0.90 | -0.99 | -0.08 | -0.64 | +0.00 | 130 |
| 20261231/03 | 12 | 4 | 1.05 | -2.61 | -1.56 | -2.24 | +0.50 | 166 |
| 20261231/04 | 12 | 4 | 3.87 | 2.15 | 6.02 | 3.59 | +0.43 | 213 |
| 20261231/05 | 11 | 7 | 3.84 | -15.51 | -11.67 | -14.13 | -1.11 | 179 |
| 20261231/05 | 12 | 1 | 3.80 | 2.66 | 6.46 | 4.50 | +1.00 | 203 |
| 20261231/06 | 11 | 6 | 9.67 | 4.41 | 14.09 | 9.34 | -1.04 | 199 |
| 20261231/07 | 12 | 5 | 6.70 | -4.98 | 1.72 | -2.22 | -0.78 | 193 |
| 20261231/08 | 12 | 9 | 1.42 | 12.29 | 13.71 | 12.77 | +0.50 | 137 |
| 20261231/09 | 12 | 5 | 1.55 | -0.65 | 0.91 | -0.12 | -1.85 | 101 |
| 20261231/10 | 12 | 3 | 1.87 | -3.99 | -2.12 | -3.29 | -1.04 | 107 |
| 20261231/11 | 13 | 7 | 3.35 | -7.61 | -4.26 | -6.37 | -1.63 | 185 |
| 20261231/12 | 14 | 8 | 2.17 | 6.96 | 9.13 | 7.76 | +0.66 | 109 |
| 20261231/13 | 13 | 5 | 2.28 | 4.21 | 6.49 | 4.98 | -0.03 | 113 |
| 20261231/14 | 13 | 3 | 1.10 | -5.84 | -4.74 | -5.48 | -1.49 | 199 |
| 20261231/15 | 14 | 0 | 1.43 | -0.38 | 1.05 | 0.09 | +nan | 199 |
| 20261231/16 | 14 | 0 | 0.72 | -0.54 | 0.19 | -0.31 | +nan | 198 |
| 20261231/16 | 15 | 1 | 0.60 | -1.44 | -0.85 | -1.26 | +0.50 | 217 |
| 20261231/17 | 14 | 6 | 1.04 | 8.46 | 9.51 | 8.86 | -0.32 | 237 |
| 20261231/18 | 15 | 8 | 1.66 | 0.93 | 2.58 | 1.55 | +0.32 | 235 |
| 20261231/19 | 14 | 21 | 2.22 | -15.91 | -13.70 | -15.12 | -2.25 | 188 |
| 20261231/20 | 15 | 7 | 5.12 | -23.08 | -17.95 | -21.39 | +1.67 | 159 |
| 20261231/21 | 13 | 6 | 4.17 | 3.22 | 7.38 | 4.73 | +0.82 | 159 |
| 20261231/21 | 13 | 1 | 0.39 | 0.85 | 1.24 | 1.01 | +2.00 | 164 |
| 20261231/22 | 13 | 7 | 4.43 | 2.91 | 7.34 | 4.46 | +0.74 | 210 |
| 20261231/23 | 13 | 35 | 17.68 | 14.40 | 32.08 | 20.54 | +0.90 | 99 |
| 20270101/00 | 15 | 20 | 11.54 | -23.43 | -11.89 | -19.16 | -0.70 | 99 |
| 20270101/01 | 15 | 12 | 5.85 | 4.56 | 10.42 | 6.57 | -1.34 | 90 |
| 20270101/02 | 16 | 2 | 3.05 | 2.39 | 5.44 | 3.48 | -0.28 | 102 |
| 20270101/03 | 15 | 1 | 2.11 | -1.35 | 0.76 | -0.57 | -2.00 | 130 |
| 20270101/09 | 16 | 2 | 0.53 | -11.37 | -10.84 | -11.19 | -0.27 | 106 |
| 20270101/10 | 15 | 24 | 4.31 | 0.37 | 4.68 | 1.77 | +0.16 | 147 |
| 20270101/11 | 15 | 7 | 2.85 | -1.33 | 1.52 | -0.32 | -0.01 | 218 |
| 20270101/12 | 16 | 4 | 1.24 | -3.57 | -2.34 | -3.15 | +0.79 | 201 |
| 20270101/13 | 16 | 5 | 2.39 | -0.89 | 1.50 | -0.08 | -1.10 | 139 |
| 20270101/14 | 16 | 5 | 4.44 | -14.90 | -10.46 | -13.30 | +0.55 | 166 |
| 20270101/15 | 16 | 8 | 2.44 | 2.28 | 4.72 | 3.17 | +0.70 | 198 |
| 20270101/15 | 16 | 17 | 4.41 | -2.01 | 2.40 | -0.30 | -0.55 | 179 |
| 20270101/16 | 17 | 12 | 6.28 | 0.61 | 6.89 | 2.83 | -0.46 | 172 |
| 20270101/17 | 17 | 14 | 6.56 | 2.91 | 9.47 | 5.25 | +0.91 | 149 |
| 20270101/18 | 18 | 14 | 5.08 | -11.11 | -6.03 | -9.17 | -0.28 | 88 |
| 20270101/19 | 18 | 11 | 4.62 | -5.09 | -0.47 | -3.34 | +0.67 | 126 |
| 20270101/20 | 18 | 12 | 3.30 | -23.46 | -20.16 | -22.25 | +0.83 | 129 |
| 20270101/20 | 18 | 13 | 2.93 | -12.51 | -9.58 | -11.50 | -0.68 | 149 |
| 20270101/21 | 19 | 37 | 4.58 | -1.79 | 2.79 | -0.16 | -1.36 | 56 |
| 20270101/22 | 16 | 50 | 2.78 | -71.73 | -68.96 | -70.85 | -0.71 | 96 |
| 20270101/23 | 15 | 3 | 0.87 | 1.84 | 2.71 | 2.18 | +0.85 | 85 |
| 20270102/00 | 13 | 7 | 0.92 | -10.42 | -9.50 | -10.08 | -1.67 | 149 |
| 20270102/01 | 12 | 1 | 1.12 | 9.96 | 11.08 | 10.43 | -0.00 | 161 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 3, 2027? | 10.09 | -63.07 | -52.98 |
| Will the Houthis successfully target shipping by December 31, 2026? | 5.19 | -45.11 | -39.93 |
| US x Iran effective ceasefire continues through January 8, 2027? | 5.28 | -26.63 | -21.35 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 4.15 | -21.00 | -16.85 |
| Israel x Iran ceasefire continues through January 4, 2027? | 10.59 | -26.44 | -15.85 |
| US x Iran effective ceasefire continues through January 31, 2027? | 11.14 | -26.14 | -15.00 |
| McEntee's Republican nomination odds dip to 5% by March 31? | 14.69 | -28.58 | -13.89 |
| Will Donald Trump publicly insult Thomas Massie by January 31, 2027? | 0.95 | -14.00 | -13.05 |
| Will Trump veto the chip export bill? | 21.87 | 3.07 | 24.94 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 17.22 | 8.81 | 26.03 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 14.17 | 19.17 | 33.35 |
| Will Frank Ocean release a new song in 2026? | 2.44 | 33.77 | 36.21 |
| US strike on Cuba by December 31? | 27.26 | 15.84 | 43.10 |
| Israel x Iran ceasefire continues through January 2, 2027? | 33.82 | 18.18 | 52.00 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.92 | 38.48 | 54.40 |
| O/U 7.5 Rounds | 8.30 | 83.21 | 91.50 |