# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 213 (183.8 h of data).
- **Reward:** $467.37 (pessimistic $187.41, optimistic $662.89).
- **Fill PnL** (marked to mid): $-383.48 on 1,022 fills, $20,875 traded.
- **Net:** $83.89, pessimistic $-196.07. That is about $11 per day (pessimistic $-26).
- **Hours with a positive net:** 126 of 213.

- **Open inventory now:** $188.74 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $78.20, pessimistic $-201.76. Inventory at liquidation $183.05 against $188.74 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +16.78% (pessimistic -39.21%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $53.78 (pessimistic $20.39, optimistic $80.98).
- **Fill PnL** (marked to mid): $-14.29 on 91 fills, $2,581 traded.
- **Net:** $39.49, pessimistic $6.10. That is about $45 per day (pessimistic $7).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 11.64 | 7.02 | 18.66 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 15.13 | 6.40 | 21.53 |
| O/U 7.5 Rounds | 18.28 | 3.38 | 21.66 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 14.96 | 7.18 | 22.14 |
| Will 4 Jensen Huang affairs be reported by December 31? | 22.55 | 2.17 | 24.73 |
| US strike on Cuba by December 31? | 23.11 | 12.06 | 35.16 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 60.84 | -18.61 | 42.23 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 17.17 | 32.42 | 49.59 |