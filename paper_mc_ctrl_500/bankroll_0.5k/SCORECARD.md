# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 174 (150.1 h of data).
- **Reward:** $382.35 (pessimistic $153.61, optimistic $510.86).
- **Fill PnL** (marked to mid): $-129.32 on 943 fills, $18,517 traded.
- **Net:** $253.04, pessimistic $24.29. That is about $40 per day (pessimistic $4).
- **Hours with a positive net:** 106 of 174.

- **Open inventory now:** $273.05 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $246.90, pessimistic $18.15. Inventory at liquidation $266.91 against $273.05 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +50.61% (pessimistic +4.86%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $29.35 (pessimistic $10.89, optimistic $43.58).
- **Fill PnL** (marked to mid): $-11.46 on 75 fills, $1,850 traded.
- **Net:** $17.89, pessimistic $-0.57. That is about $21 per day (pessimistic $-1).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261228/19 | 14 | 0 | 0.30 | -2.64 | -2.34 | -2.54 | +nan | 239 |
| 20261228/19 | 14 | 9 | 3.76 | 2.93 | 6.69 | 4.45 | -0.19 | 336 |
| 20261228/20 | 13 | 17 | 1.04 | 7.56 | 8.60 | 7.97 | +0.47 | 307 |
| 20261228/21 | 14 | 2 | 0.98 | -1.99 | -1.01 | -1.54 | -1.20 | 312 |
| 20261228/22 | 14 | 6 | 1.65 | -1.42 | 0.24 | -0.76 | -0.02 | 224 |
| 20261228/23 | 14 | 0 | 2.66 | 2.23 | 4.89 | 3.33 | +nan | 227 |
| 20261229/00 | 14 | 7 | 1.45 | 3.19 | 4.64 | 3.77 | +0.50 | 291 |
| 20261229/00 | 14 | 3 | 1.73 | -2.82 | -1.10 | -2.14 | -0.62 | 269 |
| 20261229/01 | 13 | 8 | 3.03 | 1.01 | 4.04 | 2.26 | -0.38 | 176 |
| 20261229/02 | 14 | 6 | 2.04 | 3.11 | 5.15 | 3.92 | +0.68 | 254 |
| 20261229/03 | 14 | 2 | 1.11 | -3.06 | -1.95 | -2.65 | -1.30 | 238 |
| 20261229/04 | 14 | 1 | 1.87 | 3.89 | 5.76 | 4.60 | +0.60 | 242 |
| 20261229/05 | 14 | 5 | 3.62 | -4.03 | -0.41 | -2.72 | +0.37 | 256 |
| 20261229/05 | 14 | 0 | 0.12 | -0.01 | 0.11 | 0.04 | +nan | 256 |
| 20261229/06 | 14 | 4 | 1.37 | -0.08 | 1.29 | 0.41 | +0.14 | 172 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US strike on Cuba by December 31? | 10.65 | -34.39 | -23.74 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.02 | -33.52 | -18.50 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.20 | -20.35 | -16.14 |
| Will Trump veto the chip export bill? | 22.29 | -35.68 | -13.39 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 14.05 | -22.18 | -8.13 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 1.77 | -6.45 | -4.68 |
| US x Cuba effective ceasefire continues through December 31, 2026? | 2.30 | -6.21 | -3.91 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 4.78 | -8.01 | -3.23 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.44 | -3.12 | 15.32 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 10.03 | 6.84 | 16.87 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 20.43 | -2.57 | 17.85 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 25.93 | -4.10 | 21.82 |
| Israel x Iran ceasefire continues through January 31, 2027? | 2.41 | 28.15 | 30.56 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 16.61 | 14.09 | 30.70 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 13.99 | 20.01 | 34.00 |
| O/U 7.5 Rounds | 2.74 | 72.23 | 74.97 |