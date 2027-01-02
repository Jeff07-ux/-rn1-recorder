# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 226 (195.1 h of data).
- **Reward:** $561.55 (pessimistic $215.48, optimistic $760.60).
- **Fill PnL** (marked to mid): $-231.02 on 1,539 fills, $34,124 traded.
- **Net:** $330.53, pessimistic $-15.54. That is about $41 per day (pessimistic $-2).
- **Hours with a positive net:** 141 of 226.

- **Open inventory now:** $152.73 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $325.78, pessimistic $-20.29. Inventory at liquidation $147.98 against $152.73 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +66.11% (pessimistic -3.11%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.8 h of data).
- **Reward:** $102.66 (pessimistic $36.02, optimistic $146.80).
- **Fill PnL** (marked to mid): $-102.70 on 382 fills, $10,341 traded.
- **Net:** $-0.04, pessimistic $-66.69. That is about $-0 per day (pessimistic $-81).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20270101/09 | 14 | 4 | 0.38 | -9.68 | -9.30 | -9.55 | -0.79 | 196 |
| 20270101/10 | 14 | 9 | 2.65 | 4.03 | 6.68 | 4.88 | -0.61 | 205 |
| 20270101/11 | 13 | 3 | 1.41 | 0.80 | 2.20 | 1.28 | -1.17 | 150 |
| 20270101/12 | 15 | 5 | 2.09 | -1.01 | 1.08 | -0.32 | +0.99 | 147 |
| 20270101/13 | 14 | 3 | 1.12 | -3.97 | -2.85 | -3.61 | -1.23 | 143 |
| 20270101/14 | 14 | 2 | 4.80 | -14.79 | -9.98 | -13.06 | +1.50 | 138 |
| 20270101/15 | 13 | 2 | 1.53 | 1.57 | 3.10 | 2.13 | +0.12 | 221 |
| 20270101/15 | 13 | 9 | 2.01 | 0.47 | 2.48 | 1.18 | +0.04 | 176 |
| 20270101/16 | 15 | 18 | 7.59 | 2.82 | 10.40 | 5.43 | -0.52 | 194 |
| 20270101/17 | 15 | 24 | 4.63 | -3.87 | 0.76 | -2.25 | -0.09 | 188 |
| 20270101/18 | 16 | 28 | 10.92 | -11.99 | -1.07 | -7.81 | -0.02 | 86 |
| 20270101/19 | 16 | 32 | 7.80 | 3.41 | 11.21 | 6.31 | +0.05 | 202 |
| 20270101/20 | 16 | 9 | 3.12 | -23.73 | -20.61 | -22.60 | -0.75 | 178 |
| 20270101/20 | 18 | 27 | 2.29 | -19.70 | -17.41 | -18.92 | -0.16 | 121 |
| 20270101/21 | 19 | 85 | 7.74 | 32.66 | 40.41 | 35.38 | -0.10 | 189 |
| 20270101/22 | 16 | 57 | 5.51 | -54.50 | -48.99 | -52.55 | -0.59 | 130 |
| 20270101/23 | 12 | 6 | 2.10 | -11.37 | -9.27 | -10.64 | +0.39 | 153 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 8, 2027? | 8.20 | -37.58 | -29.38 |
| US strike on Cuba by December 31? | 10.65 | -34.39 | -23.74 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.02 | -33.52 | -18.50 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.20 | -20.35 | -16.14 |
| US x Iran effective ceasefire continues through January 4, 2027? | 4.68 | -18.26 | -13.58 |
| Will Trump veto the chip export bill? | 22.29 | -35.68 | -13.39 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 4.15 | -13.72 | -9.58 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 14.05 | -22.18 | -8.13 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 12.65 | 7.28 | 19.93 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 25.93 | -4.10 | 21.82 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 16.62 | 15.07 | 31.69 |
| Israel x Iran ceasefire continues through January 1, 2027? | 17.12 | 15.57 | 32.69 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 13.99 | 20.01 | 34.00 |
| Israel x Iran ceasefire continues through January 31, 2027? | 20.25 | 13.78 | 34.03 |
| Israel x Iran ceasefire continues through January 2, 2027? | 34.99 | 14.02 | 49.01 |
| O/U 7.5 Rounds | 2.74 | 72.23 | 74.97 |