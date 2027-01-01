# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 209 (180.8 h of data).
- **Reward:** $493.85 (pessimistic $191.35, optimistic $660.44).
- **Fill PnL** (marked to mid): $-122.16 on 1,216 fills, $25,549 traded.
- **Net:** $371.69, pessimistic $69.18. That is about $49 per day (pessimistic $9).
- **Hours with a positive net:** 132 of 209.

- **Open inventory now:** $208.50 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $368.27, pessimistic $65.76. Inventory at liquidation $205.08 against $208.50 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +74.34% (pessimistic +13.84%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.5 h of data).
- **Reward:** $95.07 (pessimistic $32.30, optimistic $128.97).
- **Fill PnL** (marked to mid): $-2.19 on 216 fills, $5,585 traded.
- **Net:** $92.88, pessimistic $30.11. That is about $104 per day (pessimistic $34).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/21 | 14 | 22 | 6.52 | -6.83 | -0.31 | -4.52 | -0.27 | 204 |
| 20261231/21 | 14 | 2 | 1.05 | -3.84 | -2.78 | -3.46 | +0.37 | 205 |
| 20261231/22 | 14 | 4 | 4.61 | -4.44 | 0.16 | -2.92 | -0.10 | 122 |
| 20261231/23 | 14 | 28 | 15.17 | 15.74 | 30.91 | 21.00 | +0.33 | 155 |
| 20270101/00 | 14 | 9 | 5.06 | 3.53 | 8.59 | 5.26 | -0.28 | 100 |
| 20270101/01 | 15 | 6 | 4.96 | -1.20 | 3.75 | 0.39 | +0.08 | 96 |
| 20270101/02 | 16 | 4 | 2.11 | -0.16 | 1.95 | 0.53 | -1.70 | 111 |
| 20270101/03 | 14 | 6 | 2.01 | -3.47 | -1.47 | -2.76 | -2.00 | 208 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US strike on Cuba by December 31? | 10.65 | -34.39 | -23.74 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.02 | -33.52 | -18.50 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.20 | -20.35 | -16.14 |
| Will Trump veto the chip export bill? | 22.29 | -35.68 | -13.39 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 14.05 | -22.18 | -8.13 |
| Next Grok Model (4.8+) released by January 7, 2027? | 4.91 | -10.86 | -5.95 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 1.77 | -6.45 | -4.68 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 4.78 | -8.01 | -3.23 |
| Israel x Iran ceasefire continues through January 1, 2027? | 14.62 | 5.19 | 19.81 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 12.15 | 9.63 | 21.79 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 25.93 | -4.10 | 21.82 |
| Israel x Iran ceasefire continues through January 2, 2027? | 27.01 | -0.24 | 26.77 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 16.62 | 15.07 | 31.69 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 13.99 | 20.01 | 34.00 |
| Israel x Iran ceasefire continues through January 31, 2027? | 12.99 | 39.31 | 52.30 |
| O/U 7.5 Rounds | 2.74 | 72.23 | 74.97 |