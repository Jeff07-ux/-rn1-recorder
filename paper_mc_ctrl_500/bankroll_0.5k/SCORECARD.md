# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 201 (174.3 h of data).
- **Reward:** $452.37 (pessimistic $177.15, optimistic $605.18).
- **Fill PnL** (marked to mid): $-121.49 on 1,135 fills, $23,288 traded.
- **Net:** $330.88, pessimistic $55.66. That is about $46 per day (pessimistic $8).
- **Hours with a positive net:** 127 of 201.

- **Open inventory now:** $206.70 across 16 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $326.08, pessimistic $50.86. Inventory at liquidation $201.90 against $206.70 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +66.18% (pessimistic +11.13%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $65.25 (pessimistic $22.13, optimistic $89.02).
- **Fill PnL** (marked to mid): $5.09 on 174 fills, $4,246 traded.
- **Net:** $70.34, pessimistic $27.22. That is about $79 per day (pessimistic $31).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/00 | 14 | 2 | 1.56 | -8.52 | -6.96 | -7.80 | +0.91 | 167 |
| 20261230/01 | 14 | 7 | 1.85 | -2.49 | -0.65 | -1.75 | -0.70 | 224 |
| 20261230/02 | 13 | 1 | 1.06 | 1.81 | 2.88 | 2.17 | +0.50 | 215 |
| 20261230/03 | 14 | 1 | 1.19 | -0.36 | 0.83 | 0.09 | -0.00 | 200 |
| 20261230/04 | 15 | 7 | 2.97 | 4.21 | 7.18 | 5.31 | -2.25 | 167 |
| 20261230/04 | 14 | 0 | 0.10 | 0.00 | 0.10 | 0.04 | +nan | 167 |
| 20261230/05 | 14 | 3 | 2.81 | -1.34 | 1.46 | -0.29 | -1.75 | 166 |
| 20261230/06 | 14 | 1 | 0.63 | -1.49 | -0.86 | -1.25 | +0.50 | 170 |
| 20261230/07 | 14 | 1 | 1.54 | -0.51 | 1.03 | -0.24 | +1.00 | 162 |
| 20261230/08 | 15 | 7 | 2.00 | 3.59 | 5.59 | 4.51 | -0.44 | 162 |
| 20261230/09 | 15 | 2 | 1.01 | 1.51 | 2.51 | 1.88 | +3.00 | 148 |
| 20261230/10 | 14 | 0 | 0.20 | 0.00 | 0.20 | 0.07 | +nan | 148 |
| 20261230/10 | 14 | 1 | 0.59 | -0.63 | -0.04 | -0.44 | +0.50 | 147 |
| 20261230/11 | 14 | 1 | 1.58 | 1.23 | 2.81 | 1.87 | -6.50 | 106 |
| 20261230/12 | 12 | 6 | 1.07 | 1.11 | 2.17 | 1.38 | +0.82 | 160 |
| 20261230/13 | 12 | 3 | 1.14 | -1.47 | -0.33 | -1.09 | -1.46 | 125 |
| 20261230/14 | 13 | 2 | 1.39 | 8.17 | 9.56 | 8.57 | -0.50 | 127 |
| 20261230/15 | 14 | 4 | 1.69 | -2.41 | -0.71 | -1.68 | -0.16 | 187 |
| 20261230/15 | 15 | 1 | 0.11 | -8.36 | -8.25 | -8.33 | -0.50 | 220 |
| 20261230/16 | 14 | 18 | 0.60 | 10.30 | 10.90 | 10.52 | +0.10 | 214 |
| 20261230/17 | 14 | 4 | 1.45 | -10.24 | -8.80 | -9.65 | -1.33 | 273 |
| 20261230/18 | 13 | 6 | 2.63 | 0.11 | 2.74 | 0.61 | -0.76 | 253 |
| 20261230/19 | 13 | 3 | 1.22 | 0.68 | 1.90 | 1.19 | -0.30 | 225 |
| 20261230/20 | 13 | 9 | 0.92 | 1.94 | 2.86 | 2.35 | -0.61 | 203 |
| 20261230/21 | 13 | 3 | 0.31 | -0.21 | 0.10 | -0.11 | +0.50 | 202 |
| 20261231/00 | 12 | 10 | 0.81 | 4.63 | 5.43 | 4.87 | +0.49 | 202 |
| 20261231/01 | 12 | 7 | 1.02 | -0.93 | 0.09 | -0.61 | -2.62 | 87 |
| 20261231/02 | 15 | 8 | 1.03 | -0.59 | 0.44 | -0.23 | +0.17 | 172 |
| 20261231/03 | 15 | 1 | 0.76 | 0.99 | 1.75 | 1.24 | +1.00 | 142 |
| 20261231/04 | 14 | 5 | 2.95 | 10.30 | 13.25 | 11.36 | +0.23 | 160 |
| 20261231/05 | 14 | 5 | 2.83 | -8.48 | -5.66 | -7.51 | -0.67 | 205 |
| 20261231/05 | 14 | 0 | 1.96 | 0.91 | 2.87 | 1.62 | +nan | 206 |
| 20261231/06 | 14 | 13 | 5.94 | 2.53 | 8.47 | 4.66 | -1.10 | 263 |
| 20261231/07 | 14 | 16 | 3.95 | -14.03 | -10.08 | -12.67 | -0.60 | 212 |
| 20261231/08 | 16 | 12 | 2.81 | 5.71 | 8.52 | 6.71 | -0.13 | 203 |
| 20261231/09 | 15 | 10 | 3.86 | -5.83 | -1.96 | -4.59 | -1.06 | 168 |
| 20261231/10 | 15 | 5 | 4.75 | -5.03 | -0.28 | -3.34 | -1.11 | 174 |
| 20261231/11 | 16 | 4 | 3.21 | -4.41 | -1.20 | -3.34 | -3.13 | 177 |
| 20261231/12 | 16 | 9 | 2.84 | 1.60 | 4.44 | 2.59 | +1.03 | 154 |
| 20261231/13 | 15 | 7 | 2.93 | 5.12 | 8.05 | 5.96 | -0.36 | 208 |
| 20261231/14 | 15 | 2 | 1.82 | 7.58 | 9.40 | 8.11 | +0.54 | 164 |
| 20261231/15 | 17 | 2 | 1.71 | -1.06 | 0.65 | -0.59 | +1.50 | 206 |
| 20261231/16 | 15 | 0 | 1.40 | 2.09 | 3.48 | 2.50 | +nan | 208 |
| 20261231/16 | 16 | 1 | 0.85 | -1.13 | -0.28 | -0.89 | +0.50 | 227 |
| 20261231/17 | 16 | 7 | 1.93 | 5.59 | 7.52 | 6.22 | +1.09 | 216 |
| 20261231/18 | 16 | 7 | 1.74 | -0.27 | 1.47 | 0.27 | -0.32 | 180 |
| 20261231/19 | 15 | 13 | 6.51 | -2.75 | 3.76 | -0.43 | -1.06 | 209 |
| 20261231/20 | 15 | 27 | 7.33 | 2.78 | 10.12 | 5.41 | +0.52 | 207 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US strike on Cuba by December 31? | 10.65 | -34.39 | -23.74 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.02 | -33.52 | -18.50 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.20 | -20.35 | -16.14 |
| Will Trump veto the chip export bill? | 22.29 | -35.68 | -13.39 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 14.05 | -22.18 | -8.13 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 1.77 | -6.45 | -4.68 |
| US x Cuba effective ceasefire continues through January 22, 2027? | 8.50 | -12.51 | -4.01 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 4.78 | -8.01 | -3.23 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.44 | -3.12 | 15.32 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 20.43 | -2.57 | 17.85 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 25.93 | -4.10 | 21.82 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 12.11 | 11.91 | 24.01 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 16.62 | 15.07 | 31.69 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 13.99 | 20.01 | 34.00 |
| Israel x Iran ceasefire continues through January 31, 2027? | 7.88 | 37.86 | 45.74 |
| O/U 7.5 Rounds | 2.74 | 72.23 | 74.97 |