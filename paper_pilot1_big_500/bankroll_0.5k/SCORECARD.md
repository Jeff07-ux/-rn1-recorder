# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 233 (201.1 h of data).
- **Reward:** $501.37 (pessimistic $200.10, optimistic $710.55).
- **Fill PnL** (marked to mid): $-408.62 on 1,122 fills, $23,375 traded.
- **Net:** $92.75, pessimistic $-208.53. That is about $11 per day (pessimistic $-25).
- **Hours with a positive net:** 139 of 233.

- **Open inventory now:** $302.54 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $79.72, pessimistic $-221.56. Inventory at liquidation $289.51 against $302.54 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +18.55% (pessimistic -41.71%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $42.83 (pessimistic $15.99, optimistic $61.29).
- **Fill PnL** (marked to mid): $-30.23 on 118 fills, $2,971 traded.
- **Net:** $12.60, pessimistic $-14.24. That is about $14 per day (pessimistic $-16).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261228/21 | 13 | 1 | 2.11 | -3.57 | -1.46 | -2.73 | -1.00 | 173 |
| 20261228/22 | 12 | 5 | 3.95 | -0.79 | 3.16 | 0.83 | +0.55 | 226 |
| 20261228/23 | 11 | 5 | 5.27 | 1.21 | 6.48 | 3.55 | -2.00 | 244 |
| 20261229/00 | 11 | 8 | 1.12 | -2.33 | -1.22 | -1.92 | +0.52 | 391 |
| 20261229/00 | 11 | 3 | 0.70 | 1.88 | 2.58 | 2.14 | -0.62 | 374 |
| 20261229/01 | 9 | 5 | 0.59 | 0.21 | 0.80 | 0.41 | -0.07 | 177 |
| 20261229/02 | 11 | 0 | 0.32 | 0.80 | 1.12 | 0.92 | +nan | 178 |
| 20261229/03 | 11 | 0 | 1.61 | -0.82 | 0.79 | -0.27 | +nan | 177 |
| 20261229/04 | 12 | 10 | 13.09 | 2.07 | 15.15 | 7.35 | -0.17 | 202 |
| 20261229/05 | 11 | 11 | 7.35 | -12.20 | -4.85 | -9.45 | +0.01 | 319 |
| 20261229/05 | 11 | 0 | 0.14 | 0.00 | 0.14 | 0.05 | +nan | 319 |
| 20261229/06 | 11 | 10 | 2.95 | -1.80 | 1.15 | -0.70 | +0.15 | 249 |
| 20261229/07 | 10 | 8 | 2.23 | 3.84 | 6.07 | 4.55 | +0.31 | 118 |
| 20261229/08 | 11 | 0 | 2.13 | -1.12 | 1.01 | -0.28 | +nan | 117 |
| 20261229/09 | 12 | 3 | 1.24 | -2.06 | -0.82 | -1.63 | +0.89 | 153 |
| 20261229/10 | 12 | 1 | 1.69 | -2.56 | -0.87 | -1.89 | +0.50 | 195 |
| 20261229/11 | 12 | 1 | 0.99 | 0.79 | 1.78 | 1.01 | -1.00 | 209 |
| 20261229/18 | 11 | 10 | 1.31 | -3.48 | -2.18 | -2.97 | +0.18 | 163 |
| 20261229/19 | 14 | 1 | 1.81 | 2.29 | 4.10 | 2.95 | +1.00 | 153 |
| 20261229/20 | 13 | 4 | 1.10 | 2.89 | 3.98 | 3.36 | -0.80 | 133 |
| 20261229/21 | 13 | 1 | 1.28 | -1.35 | -0.07 | -0.88 | +0.50 | 116 |
| 20261229/22 | 13 | 0 | 2.19 | 0.86 | 3.05 | 1.75 | +nan | 117 |
| 20261229/23 | 13 | 3 | 1.61 | -1.24 | 0.37 | -0.57 | +0.00 | 164 |
| 20261229/23 | 12 | 2 | 0.67 | 1.78 | 2.45 | 2.03 | +0.71 | 151 |
| 20261230/00 | 12 | 2 | 1.56 | -0.71 | 0.85 | 0.01 | +0.79 | 149 |
| 20261230/01 | 12 | 11 | 1.85 | -4.60 | -2.76 | -3.88 | -0.53 | 203 |
| 20261230/02 | 12 | 2 | 2.40 | 1.82 | 4.22 | 2.57 | -0.62 | 186 |
| 20261230/03 | 13 | 3 | 3.01 | -1.59 | 1.42 | -0.48 | +0.11 | 189 |
| 20261230/04 | 13 | 8 | 3.07 | 9.15 | 12.21 | 10.36 | -2.00 | 161 |
| 20261230/04 | 12 | 0 | 0.12 | 0.00 | 0.12 | 0.05 | +nan | 161 |
| 20261230/05 | 12 | 5 | 2.55 | -2.44 | 0.10 | -1.50 | -1.60 | 160 |
| 20261230/06 | 12 | 1 | 1.29 | 0.03 | 1.32 | 0.54 | +0.50 | 208 |
| 20261230/07 | 11 | 2 | 1.08 | 2.19 | 3.27 | 2.60 | +1.00 | 185 |
| 20261230/08 | 13 | 9 | 2.71 | -3.98 | -1.27 | -2.85 | -0.38 | 172 |
| 20261230/09 | 13 | 0 | 1.48 | -3.02 | -1.53 | -2.53 | +nan | 169 |
| 20261230/10 | 12 | 1 | 0.84 | -3.11 | -2.28 | -2.84 | -0.00 | 217 |
| 20261230/10 | 11 | 0 | 1.17 | 2.63 | 3.80 | 3.03 | +nan | 220 |
| 20261230/11 | 11 | 4 | 2.03 | -0.23 | 1.79 | 0.53 | -4.25 | 142 |
| 20261230/12 | 10 | 7 | 1.26 | -1.93 | -0.68 | -1.64 | +0.43 | 193 |
| 20261230/13 | 9 | 5 | 1.28 | -4.30 | -3.02 | -3.86 | -2.70 | 255 |
| 20261230/14 | 10 | 3 | 1.59 | 3.60 | 5.19 | 4.17 | +0.28 | 235 |
| 20261230/15 | 11 | 6 | 1.44 | 0.46 | 1.91 | 0.99 | -0.04 | 260 |
| 20261230/15 | 12 | 1 | 0.13 | -8.17 | -8.04 | -8.12 | -0.50 | 294 |
| 20261230/16 | 12 | 15 | 2.10 | -1.84 | 0.26 | -0.95 | +0.13 | 297 |
| 20261230/17 | 13 | 11 | 2.47 | -1.95 | 0.52 | -0.90 | -0.39 | 301 |
| 20261230/18 | 11 | 8 | 3.61 | -0.04 | 3.56 | 0.97 | -0.70 | 271 |
| 20261230/19 | 12 | 4 | 2.18 | 2.11 | 4.29 | 3.10 | -0.60 | 270 |
| 20261230/20 | 11 | 10 | 1.61 | -14.29 | -12.68 | -13.59 | -2.35 | 303 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.27 | -26.28 | -18.01 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 6.69 | -23.54 | -16.86 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 15.13 | 6.40 | 21.53 |
| O/U 7.5 Rounds | 18.28 | 3.38 | 21.66 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 15.11 | 9.16 | 24.26 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 13.50 | 11.01 | 24.51 |
| Will 4 Jensen Huang affairs be reported by December 31? | 23.06 | 3.75 | 26.81 |
| US strike on Cuba by December 31? | 23.11 | 12.06 | 35.16 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 60.84 | -18.61 | 42.23 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 17.17 | 32.42 | 49.59 |