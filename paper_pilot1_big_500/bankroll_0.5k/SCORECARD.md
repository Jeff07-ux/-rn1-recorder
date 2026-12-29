# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 201 (173.4 h of data).
- **Reward:** $447.60 (pessimistic $179.98, optimistic $632.46).
- **Fill PnL** (marked to mid): $-380.94 on 982 fills, $19,653 traded.
- **Net:** $66.66, pessimistic $-200.96. That is about $9 per day (pessimistic $-28).
- **Hours with a positive net:** 117 of 201.

- **Open inventory now:** $194.87 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $61.18, pessimistic $-206.44. Inventory at liquidation $189.39 against $194.87 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +13.33% (pessimistic -40.19%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $66.22 (pessimistic $26.38, optimistic $97.50).
- **Fill PnL** (marked to mid): $-36.26 on 109 fills, $2,267 traded.
- **Net:** $29.96, pessimistic $-9.88. That is about $34 per day (pessimistic $-11).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/12 | 12 | 12 | 4.70 | 10.44 | 15.15 | 12.30 | -0.15 | 247 |
| 20261227/13 | 11 | 3 | 1.76 | 5.44 | 7.21 | 6.03 | -1.37 | 236 |
| 20261227/14 | 11 | 30 | 6.12 | 3.83 | 9.96 | 6.36 | +0.23 | 185 |
| 20261227/15 | 12 | 8 | 4.90 | 2.98 | 7.88 | 5.34 | +0.00 | 215 |
| 20261227/15 | 12 | 29 | 3.29 | -23.69 | -20.40 | -22.35 | -0.03 | 151 |
| 20261227/16 | 12 | 8 | 1.71 | -12.70 | -10.99 | -12.02 | -0.11 | 170 |
| 20261227/17 | 14 | 10 | 1.95 | -1.57 | 0.38 | -1.06 | +0.21 | 156 |
| 20261227/18 | 13 | 34 | 5.70 | -0.98 | 4.72 | 1.98 | +0.24 | 196 |
| 20261227/19 | 14 | 8 | 1.00 | -2.72 | -1.72 | -2.37 | +0.12 | 193 |
| 20261227/20 | 13 | 2 | 1.06 | 4.08 | 5.15 | 4.47 | +4.00 | 209 |
| 20261227/20 | 11 | 2 | 0.45 | 0.95 | 1.40 | 1.14 | +0.79 | 215 |
| 20261227/21 | 12 | 7 | 1.84 | 7.12 | 8.97 | 7.76 | +1.10 | 212 |
| 20261227/22 | 14 | 6 | 1.20 | 0.34 | 1.54 | 0.61 | +0.25 | 257 |
| 20261227/23 | 12 | 9 | 0.99 | 4.01 | 5.00 | 4.34 | -0.66 | 136 |
| 20261228/00 | 12 | 8 | 0.64 | -11.46 | -10.81 | -11.23 | -1.15 | 144 |
| 20261228/01 | 12 | 8 | 2.44 | 4.76 | 7.20 | 5.72 | +0.94 | 223 |
| 20261228/02 | 10 | 0 | 0.30 | -1.32 | -1.02 | -1.22 | +nan | 222 |
| 20261228/08 | 8 | 26 | 5.43 | -0.95 | 4.48 | 0.82 | -1.34 | 249 |
| 20261228/09 | 9 | 7 | 2.03 | -15.60 | -13.56 | -14.81 | -0.07 | 154 |
| 20261228/10 | 10 | 9 | 3.49 | 9.19 | 12.68 | 10.44 | +1.23 | 215 |
| 20261228/11 | 11 | 10 | 8.03 | -5.50 | 2.53 | -2.38 | -0.66 | 252 |
| 20261228/12 | 10 | 8 | 2.59 | 6.47 | 9.06 | 7.53 | +0.64 | 178 |
| 20261228/13 | 12 | 2 | 0.72 | -3.49 | -2.76 | -3.20 | -4.05 | 121 |
| 20261228/13 | 13 | 1 | 0.21 | -6.74 | -6.52 | -6.65 | -4.50 | 192 |
| 20261228/14 | 13 | 4 | 1.23 | -8.19 | -6.97 | -7.69 | +0.05 | 96 |
| 20261228/15 | 14 | 6 | 1.17 | -3.73 | -2.56 | -3.28 | +0.03 | 125 |
| 20261228/16 | 13 | 6 | 1.49 | -8.58 | -7.08 | -7.95 | -2.25 | 215 |
| 20261228/17 | 12 | 13 | 2.98 | 1.25 | 4.23 | 2.43 | -2.60 | 135 |
| 20261228/18 | 13 | 1 | 1.87 | -0.56 | 1.31 | 0.05 | -0.05 | 136 |
| 20261228/19 | 12 | 0 | 0.39 | -2.47 | -2.08 | -2.31 | +nan | 134 |
| 20261228/19 | 12 | 6 | 6.18 | -0.15 | 6.04 | 2.64 | -1.49 | 192 |
| 20261228/20 | 12 | 3 | 4.46 | 3.39 | 7.84 | 5.29 | +0.53 | 170 |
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
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 10.33 | 5.80 | 16.13 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 14.78 | 5.43 | 20.21 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 15.13 | 6.40 | 21.53 |
| O/U 7.5 Rounds | 18.28 | 3.38 | 21.66 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.51 | 1.84 | 23.35 |
| US strike on Cuba by December 31? | 23.11 | 12.06 | 35.16 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 60.84 | -16.82 | 44.02 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 17.17 | 32.42 | 49.59 |