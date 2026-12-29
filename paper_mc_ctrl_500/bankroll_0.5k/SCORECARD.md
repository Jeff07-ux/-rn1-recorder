# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 137 (118.3 h of data).
- **Reward:** $333.71 (pessimistic $135.87, optimistic $437.66).
- **Fill PnL** (marked to mid): $-117.88 on 818 fills, $15,549 traded.
- **Net:** $215.83, pessimistic $17.99. That is about $44 per day (pessimistic $4).
- **Hours with a positive net:** 83 of 137.

- **Open inventory now:** $238.29 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $211.26, pessimistic $13.42. Inventory at liquidation $233.72 against $238.29 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +43.17% (pessimistic +3.60%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $52.31 (pessimistic $20.31, optimistic $79.80).
- **Fill PnL** (marked to mid): $17.28 on 143 fills, $3,014 traded.
- **Net:** $69.59, pessimistic $37.59. That is about $82 per day (pessimistic $44).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/06 | 15 | 4 | 0.84 | -8.81 | -7.97 | -8.47 | -1.43 | 210 |
| 20261227/07 | 15 | 1 | 0.71 | 1.98 | 2.69 | 2.25 | -0.00 | 209 |
| 20261227/08 | 15 | 3 | 1.00 | -3.64 | -2.64 | -3.28 | -0.14 | 225 |
| 20261227/09 | 14 | 2 | 0.60 | -2.48 | -1.87 | -2.28 | +0.25 | 234 |
| 20261227/09 | 13 | 0 | 0.02 | -0.47 | -0.44 | -0.46 | +nan | 234 |
| 20261227/10 | 0 | 0 | 0.00 | -0.28 | -0.28 | -0.28 | +nan | 233 |
| 20261227/10 | 15 | 3 | 1.04 | 3.78 | 4.82 | 4.11 | -2.00 | 235 |
| 20261227/11 | 14 | 8 | 1.08 | -2.76 | -1.67 | -2.38 | -0.80 | 186 |
| 20261227/12 | 15 | 15 | 2.66 | 18.22 | 20.88 | 19.27 | +0.75 | 295 |
| 20261227/13 | 16 | 36 | 3.62 | -8.87 | -5.24 | -7.42 | +0.21 | 244 |
| 20261227/14 | 15 | 42 | 6.67 | -2.71 | 3.96 | 0.12 | -0.00 | 252 |
| 20261227/15 | 15 | 8 | 5.51 | 2.71 | 8.22 | 5.51 | +1.04 | 204 |
| 20261227/15 | 16 | 27 | 4.17 | -15.07 | -10.90 | -12.98 | +0.15 | 140 |
| 20261227/16 | 15 | 22 | 3.06 | -6.41 | -3.36 | -5.22 | +0.61 | 175 |
| 20261227/17 | 16 | 26 | 2.77 | 11.76 | 14.54 | 12.66 | -0.06 | 170 |
| 20261227/18 | 15 | 23 | 2.89 | -7.92 | -5.03 | -6.78 | -0.40 | 147 |
| 20261227/19 | 14 | 16 | 22.03 | -0.63 | 21.39 | 3.15 | -0.41 | 155 |
| 20261227/20 | 16 | 14 | 1.28 | 8.24 | 9.52 | 8.69 | -1.95 | 201 |
| 20261227/20 | 14 | 1 | 0.03 | 0.01 | 0.04 | 0.02 | +3.00 | 196 |
| 20261227/21 | 16 | 5 | 0.31 | 3.81 | 4.12 | 3.93 | +1.10 | 155 |
| 20261227/22 | 16 | 5 | 1.09 | -0.74 | 0.36 | -0.48 | -1.89 | 163 |
| 20261227/23 | 15 | 12 | 0.85 | 14.84 | 15.68 | 15.14 | -0.85 | 164 |
| 20261228/00 | 15 | 10 | 1.01 | -7.15 | -6.14 | -6.79 | +0.50 | 163 |
| 20261228/01 | 15 | 4 | 2.69 | 1.91 | 4.60 | 3.12 | +1.40 | 135 |
| 20261228/02 | 14 | 0 | 0.14 | -1.27 | -1.13 | -1.23 | +nan | 134 |
| 20261228/08 | 12 | 19 | 3.87 | 5.90 | 9.77 | 7.21 | -0.45 | 140 |
| 20261228/09 | 12 | 15 | 2.31 | -6.06 | -3.76 | -5.21 | -0.17 | 117 |
| 20261228/10 | 13 | 7 | 2.95 | 13.72 | 16.67 | 14.77 | +2.07 | 142 |
| 20261228/11 | 14 | 14 | 9.18 | -4.18 | 5.00 | -0.83 | -0.38 | 211 |
| 20261228/12 | 13 | 3 | 4.56 | 0.44 | 5.00 | 2.25 | -0.42 | 214 |
| 20261228/13 | 14 | 0 | 1.32 | 1.33 | 2.65 | 1.76 | +nan | 216 |
| 20261228/13 | 15 | 6 | 0.16 | 12.68 | 12.84 | 12.74 | -2.50 | 231 |
| 20261228/14 | 15 | 5 | 1.02 | -2.96 | -1.94 | -2.57 | -7.33 | 177 |
| 20261228/15 | 16 | 2 | 1.27 | -4.09 | -2.82 | -3.61 | +0.75 | 217 |
| 20261228/16 | 15 | 2 | 1.30 | -6.38 | -5.09 | -5.80 | -1.25 | 228 |
| 20261228/17 | 15 | 5 | 1.77 | -0.16 | 1.61 | 0.46 | -1.11 | 201 |
| 20261228/18 | 16 | 5 | 2.73 | 0.20 | 2.93 | 1.58 | +0.42 | 242 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US strike on Cuba by December 31? | 10.65 | -34.39 | -23.74 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.02 | -33.52 | -18.50 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.20 | -20.35 | -16.14 |
| Will Trump veto the chip export bill? | 22.29 | -35.68 | -13.39 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 14.05 | -22.18 | -8.13 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 1.77 | -6.45 | -4.68 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 3.41 | -7.53 | -4.12 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 4.78 | -8.01 | -3.23 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 7.27 | 1.73 | 9.00 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.44 | -3.12 | 15.32 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 20.43 | -2.57 | 17.85 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 25.93 | -4.10 | 21.82 |
| Israel x Iran ceasefire continues through January 31, 2027? | 1.68 | 25.19 | 26.87 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 16.26 | 11.53 | 27.79 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 13.99 | 20.01 | 34.00 |
| O/U 7.5 Rounds | 2.74 | 72.23 | 74.97 |