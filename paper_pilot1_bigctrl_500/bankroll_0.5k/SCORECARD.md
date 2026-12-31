# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 239 (206.2 h of data).
- **Reward:** $518.31 (pessimistic $206.91, optimistic $735.03).
- **Fill PnL** (marked to mid): $-365.11 on 1,261 fills, $25,998 traded.
- **Net:** $153.20, pessimistic $-158.20. That is about $18 per day (pessimistic $-18).
- **Hours with a positive net:** 142 of 239.

- **Open inventory now:** $252.15 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $146.24, pessimistic $-165.16. Inventory at liquidation $245.19 against $252.15 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +30.64% (pessimistic -31.64%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $37.42 (pessimistic $13.78, optimistic $51.68).
- **Fill PnL** (marked to mid): $-24.29 on 145 fills, $3,538 traded.
- **Net:** $13.13, pessimistic $-10.51. That is about $15 per day (pessimistic $-12).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/02 | 11 | 0 | 0.38 | 4.11 | 4.49 | 4.25 | +nan | 242 |
| 20261229/03 | 11 | 0 | 0.87 | 0.56 | 1.43 | 0.85 | +nan | 242 |
| 20261229/04 | 11 | 11 | 10.85 | 1.43 | 12.29 | 5.74 | -0.33 | 260 |
| 20261229/05 | 11 | 6 | 3.86 | -11.34 | -7.48 | -9.77 | +0.05 | 324 |
| 20261229/05 | 10 | 0 | 0.03 | 0.00 | 0.03 | 0.01 | +nan | 324 |
| 20261229/06 | 10 | 5 | 0.67 | -3.10 | -2.43 | -2.87 | -0.23 | 280 |
| 20261229/07 | 11 | 10 | 3.42 | 4.89 | 8.31 | 6.00 | +0.28 | 126 |
| 20261229/08 | 12 | 0 | 2.84 | -1.15 | 1.69 | -0.08 | +nan | 125 |
| 20261229/09 | 13 | 5 | 1.16 | 1.35 | 2.50 | 1.75 | +1.41 | 176 |
| 20261229/10 | 13 | 1 | 1.60 | -2.53 | -0.92 | -1.88 | +0.50 | 217 |
| 20261229/11 | 12 | 1 | 1.21 | -1.72 | -0.51 | -1.39 | -0.50 | 263 |
| 20261229/18 | 10 | 10 | 1.28 | 12.29 | 13.57 | 12.76 | +0.07 | 119 |
| 20261229/19 | 13 | 1 | 1.93 | 3.28 | 5.21 | 3.99 | -1.00 | 99 |
| 20261229/20 | 14 | 5 | 2.03 | 5.20 | 7.23 | 5.97 | -0.82 | 82 |
| 20261229/21 | 14 | 5 | 2.16 | -5.03 | -2.87 | -4.24 | -1.67 | 101 |
| 20261229/22 | 13 | 0 | 2.00 | -0.91 | 1.09 | -0.18 | +nan | 100 |
| 20261229/23 | 13 | 3 | 1.79 | -2.88 | -1.09 | -2.17 | +0.00 | 186 |
| 20261229/23 | 12 | 2 | 0.51 | 2.92 | 3.43 | 3.10 | +0.75 | 118 |
| 20261230/00 | 12 | 2 | 1.71 | -9.45 | -7.73 | -8.67 | +0.93 | 103 |
| 20261230/01 | 12 | 10 | 2.36 | -8.16 | -5.81 | -7.32 | -0.68 | 160 |
| 20261230/02 | 13 | 2 | 2.46 | 2.76 | 5.22 | 3.63 | -0.49 | 141 |
| 20261230/03 | 13 | 5 | 2.96 | 0.58 | 3.54 | 1.68 | -0.27 | 140 |
| 20261230/04 | 13 | 6 | 2.38 | 4.40 | 6.78 | 5.31 | -1.85 | 128 |
| 20261230/04 | 12 | 0 | 0.12 | 0.00 | 0.12 | 0.05 | +nan | 128 |
| 20261230/05 | 12 | 4 | 2.52 | -2.05 | 0.47 | -1.11 | -1.60 | 128 |
| 20261230/06 | 12 | 1 | 1.42 | -0.55 | 0.87 | -0.00 | +0.50 | 165 |
| 20261230/07 | 12 | 2 | 1.48 | 3.19 | 4.67 | 3.70 | +1.00 | 157 |
| 20261230/08 | 13 | 8 | 2.50 | -0.80 | 1.69 | 0.27 | -0.44 | 152 |
| 20261230/09 | 13 | 3 | 1.66 | -3.75 | -2.09 | -3.23 | -0.33 | 207 |
| 20261230/10 | 12 | 0 | 0.57 | -4.93 | -4.36 | -4.77 | +nan | 202 |
| 20261230/10 | 11 | 0 | 1.26 | 3.07 | 4.33 | 3.49 | +nan | 205 |
| 20261230/11 | 11 | 5 | 2.20 | 8.60 | 10.80 | 9.37 | -2.50 | 162 |
| 20261230/12 | 10 | 8 | 1.58 | -0.75 | 0.83 | -0.40 | +0.51 | 204 |
| 20261230/13 | 8 | 5 | 1.50 | -1.38 | 0.11 | -0.90 | -2.16 | 198 |
| 20261230/14 | 10 | 3 | 0.92 | 5.34 | 6.25 | 5.66 | +0.10 | 164 |
| 20261230/15 | 11 | 8 | 1.39 | -0.44 | 0.95 | 0.11 | -0.18 | 235 |
| 20261230/15 | 11 | 1 | 0.07 | -8.93 | -8.87 | -8.92 | -0.50 | 268 |
| 20261230/16 | 11 | 19 | 2.30 | -3.81 | -1.51 | -2.78 | +0.08 | 266 |
| 20261230/17 | 12 | 10 | 2.51 | -2.10 | 0.41 | -1.04 | -0.36 | 263 |
| 20261230/18 | 11 | 4 | 2.11 | 0.97 | 3.09 | 1.76 | -0.76 | 226 |
| 20261230/19 | 11 | 0 | 1.57 | 1.34 | 2.92 | 2.01 | +nan | 227 |
| 20261230/20 | 10 | 8 | 1.42 | -14.00 | -12.58 | -13.42 | -2.15 | 285 |
| 20261230/21 | 11 | 5 | 0.56 | 3.33 | 3.89 | 3.58 | +0.06 | 261 |
| 20261231/00 | 9 | 11 | 0.58 | 4.72 | 5.30 | 4.92 | +0.97 | 261 |
| 20261231/01 | 10 | 6 | 0.63 | -10.38 | -9.74 | -10.20 | -0.88 | 61 |
| 20261231/02 | 12 | 7 | 1.99 | -0.63 | 1.36 | 0.05 | +0.15 | 130 |
| 20261231/03 | 12 | 3 | 1.94 | -5.19 | -3.25 | -4.47 | -0.05 | 158 |
| 20261231/04 | 11 | 24 | 2.75 | 4.84 | 7.59 | 5.82 | +0.50 | 252 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.55 | -26.28 | -17.73 |
| Will Trump veto the chip export bill? | 11.23 | -25.36 | -14.13 |
| Israel x Iran ceasefire continues through January 31, 2027? | 3.20 | 19.78 | 22.99 |
| Will Magnus Carlsen win the 2026 FIDE World Blitz Open Championship? | 3.24 | 23.58 | 26.82 |
| Will 4 Jensen Huang affairs be reported by December 31? | 24.42 | 2.92 | 27.34 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 17.46 | 11.27 | 28.73 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 15.10 | 17.44 | 32.54 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 60.07 | -20.54 | 39.53 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.76 | 25.50 | 44.27 |
| US strike on Cuba by December 31? | 28.13 | 17.39 | 45.52 |