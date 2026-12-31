# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 189 (163.3 h of data).
- **Reward:** $415.35 (pessimistic $164.78, optimistic $554.75).
- **Fill PnL** (marked to mid): $-131.59 on 1,051 fills, $21,388 traded.
- **Net:** $283.76, pessimistic $33.19. That is about $42 per day (pessimistic $5).
- **Hours with a positive net:** 118 of 189.

- **Open inventory now:** $167.96 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $280.28, pessimistic $29.71. Inventory at liquidation $164.48 against $167.96 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +56.75% (pessimistic +6.64%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $42.61 (pessimistic $14.64, optimistic $56.84).
- **Fill PnL** (marked to mid): $-4.58 on 148 fills, $3,723 traded.
- **Net:** $38.02, pessimistic $10.06. That is about $44 per day (pessimistic $12).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/07 | 15 | 5 | 1.66 | 1.68 | 3.34 | 2.23 | +1.03 | 163 |
| 20261229/08 | 15 | 1 | 1.77 | -3.42 | -1.65 | -2.82 | -1.50 | 177 |
| 20261229/09 | 15 | 12 | 1.60 | -8.33 | -6.74 | -7.87 | -1.17 | 248 |
| 20261229/10 | 16 | 5 | 1.66 | -1.33 | 0.33 | -0.66 | +0.14 | 298 |
| 20261229/11 | 16 | 5 | 1.07 | -1.80 | -0.73 | -1.53 | -1.88 | 256 |
| 20261229/18 | 12 | 1 | 0.70 | 14.60 | 15.30 | 14.89 | -0.00 | 215 |
| 20261229/19 | 14 | 1 | 1.39 | 1.06 | 2.45 | 1.58 | +1.00 | 162 |
| 20261229/20 | 15 | 6 | 0.82 | 1.79 | 2.62 | 2.12 | +0.50 | 163 |
| 20261229/21 | 15 | 4 | 1.63 | -4.00 | -2.37 | -3.40 | -1.67 | 183 |
| 20261229/22 | 15 | 0 | 1.74 | 0.05 | 1.79 | 0.75 | +nan | 183 |
| 20261229/23 | 15 | 2 | 0.71 | -7.12 | -6.41 | -6.87 | +0.00 | 240 |
| 20261229/23 | 13 | 1 | 0.37 | 1.52 | 1.89 | 1.66 | +0.50 | 178 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US strike on Cuba by December 31? | 10.65 | -34.39 | -23.74 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.02 | -33.52 | -18.50 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.20 | -20.35 | -16.14 |
| Will Trump veto the chip export bill? | 22.29 | -35.68 | -13.39 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 14.05 | -22.18 | -8.13 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 1.77 | -6.45 | -4.68 |
| US x Cuba effective ceasefire continues through January 22, 2027? | 4.32 | -8.00 | -3.68 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 4.78 | -8.01 | -3.23 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.44 | -3.12 | 15.32 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 20.43 | -2.57 | 17.85 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 25.93 | -4.10 | 21.82 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 11.35 | 14.13 | 25.48 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 16.62 | 15.07 | 31.69 |
| Israel x Iran ceasefire continues through January 31, 2027? | 3.49 | 30.07 | 33.56 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 13.99 | 20.01 | 34.00 |
| O/U 7.5 Rounds | 2.74 | 72.23 | 74.97 |