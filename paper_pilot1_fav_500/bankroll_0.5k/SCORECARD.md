# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 244 (210.2 h of data).
- **Reward:** $442.64 (pessimistic $181.90, optimistic $636.97).
- **Fill PnL** (marked to mid): $-377.17 on 1,343 fills, $27,016 traded.
- **Net:** $65.47, pessimistic $-195.27. That is about $7 per day (pessimistic $-22).
- **Hours with a positive net:** 149 of 244.

- **Open inventory now:** $223.57 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $63.62, pessimistic $-197.12. Inventory at liquidation $221.72 against $223.57 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +13.09% (pessimistic -39.05%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $22.33 (pessimistic $8.16, optimistic $34.23).
- **Fill PnL** (marked to mid): $4.06 on 74 fills, $1,793 traded.
- **Net:** $26.39, pessimistic $12.22. That is about $31 per day (pessimistic $14).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261228/18 | 14 | 2 | 1.63 | 3.30 | 4.93 | 3.93 | -5.28 | 178 |
| 20261228/19 | 13 | 0 | 0.54 | -1.15 | -0.61 | -0.94 | +nan | 177 |
| 20261228/19 | 13 | 17 | 6.08 | 4.38 | 10.46 | 7.12 | -0.88 | 260 |
| 20261228/20 | 12 | 14 | 2.30 | 4.60 | 6.90 | 5.60 | +0.06 | 215 |
| 20261228/21 | 13 | 2 | 1.52 | -3.82 | -2.29 | -3.20 | +0.50 | 214 |
| 20261228/22 | 12 | 4 | 2.14 | 2.26 | 4.40 | 3.13 | +0.50 | 213 |
| 20261228/23 | 11 | 15 | 4.02 | 14.64 | 18.66 | 16.45 | -0.43 | 257 |
| 20261229/00 | 12 | 4 | 0.88 | 1.83 | 2.71 | 2.14 | -0.47 | 252 |
| 20261229/00 | 11 | 1 | 0.79 | -3.07 | -2.27 | -2.80 | -3.00 | 236 |
| 20261229/01 | 11 | 3 | 0.46 | -1.81 | -1.35 | -1.65 | -0.83 | 135 |
| 20261229/02 | 12 | 7 | 0.80 | 1.14 | 1.94 | 1.43 | +0.52 | 138 |
| 20261229/03 | 12 | 0 | 1.38 | 0.50 | 1.88 | 0.99 | +nan | 139 |
| 20261229/04 | 13 | 9 | 6.21 | 4.92 | 11.14 | 7.23 | +0.38 | 159 |
| 20261229/05 | 14 | 9 | 5.29 | -1.78 | 3.52 | 0.16 | +0.33 | 229 |
| 20261229/05 | 12 | 0 | 0.21 | 0.00 | 0.21 | 0.09 | +nan | 229 |
| 20261229/06 | 12 | 11 | 1.53 | 1.76 | 3.30 | 2.32 | +0.48 | 213 |
| 20261229/07 | 11 | 3 | 0.96 | -1.65 | -0.69 | -1.32 | +0.44 | 215 |
| 20261229/08 | 12 | 0 | 1.17 | -0.83 | 0.34 | -0.44 | +nan | 214 |
| 20261229/09 | 12 | 0 | 0.74 | -4.25 | -3.51 | -4.02 | +nan | 210 |
| 20261229/10 | 11 | 4 | 1.10 | -4.73 | -3.64 | -4.28 | -0.95 | 320 |
| 20261229/11 | 11 | 2 | 0.77 | 1.65 | 2.41 | 1.83 | -2.00 | 299 |
| 20261229/18 | 10 | 9 | 1.21 | 4.31 | 5.52 | 4.82 | +0.39 | 201 |
| 20261229/19 | 12 | 4 | 1.27 | 1.25 | 2.52 | 1.72 | -0.40 | 219 |
| 20261229/20 | 12 | 2 | 1.09 | -1.39 | -0.30 | -0.94 | -1.50 | 211 |
| 20261229/21 | 12 | 6 | 0.83 | 0.53 | 1.36 | 0.84 | -0.21 | 196 |
| 20261229/22 | 13 | 0 | 1.01 | 0.90 | 1.91 | 1.27 | +nan | 196 |
| 20261229/23 | 13 | 3 | 0.73 | -1.54 | -0.82 | -1.26 | +0.00 | 211 |
| 20261229/23 | 11 | 1 | 0.42 | 0.60 | 1.02 | 0.75 | +0.50 | 213 |
| 20261230/00 | 10 | 2 | 1.07 | 0.23 | 1.30 | 0.71 | +0.75 | 211 |
| 20261230/01 | 10 | 7 | 1.51 | -2.03 | -0.53 | -1.51 | -0.23 | 227 |
| 20261230/02 | 10 | 1 | 1.25 | 0.09 | 1.34 | 0.49 | +0.50 | 217 |
| 20261230/03 | 11 | 2 | 1.14 | -1.50 | -0.36 | -1.12 | +0.00 | 214 |
| 20261230/04 | 11 | 9 | 2.04 | 4.39 | 6.43 | 5.01 | -1.56 | 256 |
| 20261230/04 | 10 | 0 | 0.07 | 0.00 | 0.07 | 0.03 | +nan | 256 |
| 20261230/05 | 10 | 3 | 1.81 | -2.67 | -0.86 | -2.04 | +0.18 | 245 |
| 20261230/06 | 10 | 0 | 0.53 | 0.06 | 0.59 | 0.28 | +nan | 245 |
| 20261230/07 | 10 | 1 | 0.73 | 1.19 | 1.92 | 1.49 | +1.00 | 238 |
| 20261230/08 | 10 | 7 | 0.59 | -0.01 | 0.58 | 0.21 | -0.08 | 264 |
| 20261230/09 | 10 | 1 | 1.00 | 1.21 | 2.21 | 1.58 | +0.50 | 263 |
| 20261230/10 | 10 | 0 | 0.33 | 0.37 | 0.70 | 0.47 | +nan | 263 |
| 20261230/10 | 10 | 1 | 0.96 | 1.76 | 2.72 | 2.13 | -0.50 | 255 |
| 20261230/11 | 10 | 4 | 1.38 | -0.49 | 0.89 | 0.11 | -5.53 | 200 |
| 20261230/12 | 8 | 4 | 0.85 | 2.48 | 3.33 | 2.70 | +1.01 | 195 |
| 20261230/13 | 9 | 7 | 0.81 | -8.00 | -7.19 | -7.68 | -2.38 | 247 |
| 20261230/14 | 10 | 0 | 0.59 | 1.63 | 2.22 | 1.84 | +nan | 248 |
| 20261230/15 | 11 | 6 | 1.62 | -6.18 | -4.57 | -5.50 | -1.35 | 242 |
| 20261230/15 | 11 | 0 | 0.37 | -5.15 | -4.78 | -5.02 | +nan | 237 |
| 20261230/16 | 11 | 9 | 0.69 | 16.19 | 16.89 | 16.46 | -0.45 | 224 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.13 | -51.92 | -35.78 |
| Will the Houthis successfully target shipping by December 31, 2026? | 7.88 | -39.43 | -31.56 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 11.87 | -34.91 | -23.04 |
| US strike on Cuba by December 31? | 7.38 | -27.14 | -19.75 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 16.33 | -29.31 | -12.98 |
| Will Trump veto the chip export bill? | 22.59 | -35.09 | -12.50 |
| Israel x Iran ceasefire continues through January 31, 2027? | 1.61 | -12.05 | -10.45 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 21.37 | -31.39 | -10.02 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 8.44 | 4.81 | 13.24 |
| Will Magnus Carlsen win the 2026 FIDE World Blitz Open Championship? | 2.46 | 10.88 | 13.34 |
| O/U 7.5 Rounds | 19.22 | -3.00 | 16.22 |
| Will Frank Ocean release a new song in 2026? | 1.93 | 21.92 | 23.85 |
| Will Jake Paul win by decision? | 6.05 | 18.37 | 24.42 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.34 | 10.03 | 25.36 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 13.22 | 12.17 | 25.38 |
| Will 4 Jensen Huang affairs be reported by December 31? | 24.07 | 26.49 | 50.57 |