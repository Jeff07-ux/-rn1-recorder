# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 289 (249.2 h of data).
- **Reward:** $556.89 (pessimistic $225.97, optimistic $798.18).
- **Fill PnL** (marked to mid): $-482.15 on 1,776 fills, $36,171 traded.
- **Net:** $74.73, pessimistic $-256.18. That is about $7 per day (pessimistic $-25).
- **Hours with a positive net:** 176 of 289.

- **Open inventory now:** $197.22 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $72.54, pessimistic $-258.37. Inventory at liquidation $195.03 against $197.22 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +14.95% (pessimistic -51.24%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.7 h of data).
- **Reward:** $67.63 (pessimistic $23.92, optimistic $94.72).
- **Fill PnL** (marked to mid): $-69.84 on 263 fills, $5,576 traded.
- **Net:** $-2.21, pessimistic $-45.93. That is about $-3 per day (pessimistic $-56).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/15 | 11 | 6 | 1.62 | -6.18 | -4.57 | -5.50 | -1.35 | 242 |
| 20261230/15 | 11 | 0 | 0.37 | -5.15 | -4.78 | -5.02 | +nan | 237 |
| 20261230/16 | 11 | 9 | 0.69 | 16.19 | 16.89 | 16.46 | -0.45 | 224 |
| 20261230/17 | 11 | 4 | 1.53 | -10.24 | -8.71 | -9.62 | -1.33 | 282 |
| 20261230/18 | 10 | 5 | 1.59 | -9.22 | -7.63 | -8.69 | -10.15 | 323 |
| 20261230/19 | 10 | 0 | 1.82 | -12.83 | -11.01 | -12.09 | +nan | 311 |
| 20261230/20 | 10 | 5 | 0.99 | 0.20 | 1.18 | 0.56 | -0.03 | 387 |
| 20261230/21 | 10 | 1 | 0.20 | 0.70 | 0.90 | 0.78 | -2.50 | 305 |
| 20261231/00 | 8 | 0 | 0.19 | -0.00 | 0.19 | 0.07 | +nan | 305 |
| 20261231/01 | 8 | 5 | 0.60 | 1.97 | 2.57 | 2.19 | -1.03 | 86 |
| 20261231/02 | 11 | 10 | 1.33 | -2.77 | -1.44 | -2.28 | -0.17 | 123 |
| 20261231/03 | 11 | 7 | 2.61 | -3.02 | -0.41 | -2.15 | -0.21 | 218 |
| 20261231/04 | 9 | 12 | 1.61 | 14.49 | 16.10 | 15.11 | +0.49 | 190 |
| 20261231/05 | 10 | 15 | 5.43 | 1.72 | 7.16 | 5.87 | -0.54 | 293 |
| 20261231/05 | 10 | 6 | 0.96 | -5.58 | -4.62 | -5.20 | +2.60 | 226 |
| 20261231/06 | 10 | 24 | 5.86 | 3.39 | 9.25 | 6.03 | -0.35 | 197 |
| 20261231/07 | 11 | 11 | 5.56 | -8.45 | -2.89 | -6.02 | -0.46 | 257 |
| 20261231/08 | 11 | 7 | 3.18 | 2.65 | 5.82 | 3.79 | -1.09 | 264 |
| 20261231/09 | 11 | 14 | 3.30 | 4.43 | 7.73 | 5.63 | -0.39 | 233 |
| 20261231/10 | 11 | 6 | 1.62 | -17.66 | -16.05 | -17.06 | -0.95 | 211 |
| 20261231/11 | 11 | 7 | 2.24 | -8.53 | -6.29 | -7.69 | -0.89 | 202 |
| 20261231/12 | 10 | 23 | 1.64 | 9.99 | 11.63 | 10.62 | +0.74 | 214 |
| 20261231/13 | 9 | 5 | 2.47 | 4.21 | 6.68 | 5.08 | +0.54 | 178 |
| 20261231/14 | 11 | 3 | 1.89 | -0.59 | 1.31 | 0.05 | +1.06 | 240 |
| 20261231/15 | 11 | 4 | 1.64 | -0.29 | 1.35 | 0.29 | +0.27 | 239 |
| 20261231/16 | 10 | 0 | 0.71 | -0.04 | 0.67 | 0.20 | +nan | 239 |
| 20261231/16 | 11 | 0 | 0.35 | -0.99 | -0.64 | -0.89 | +nan | 238 |
| 20261231/17 | 11 | 0 | 1.40 | -1.40 | -0.00 | -0.79 | +nan | 237 |
| 20261231/18 | 11 | 8 | 1.04 | -4.06 | -3.02 | -3.69 | -0.20 | 203 |
| 20261231/19 | 10 | 12 | 2.31 | -0.97 | 1.34 | -0.18 | -0.29 | 196 |
| 20261231/20 | 12 | 37 | 7.18 | -21.83 | -14.66 | -19.41 | -0.93 | 297 |
| 20261231/21 | 12 | 23 | 5.22 | -16.96 | -11.74 | -15.00 | +0.27 | 247 |
| 20261231/21 | 13 | 0 | 0.64 | -4.25 | -3.61 | -4.04 | +nan | 243 |
| 20261231/22 | 12 | 26 | 3.27 | -3.17 | 0.11 | -2.03 | +0.19 | 172 |
| 20261231/23 | 13 | 64 | 9.60 | 16.86 | 26.46 | 20.35 | +0.77 | 175 |
| 20270101/00 | 13 | 14 | 4.92 | -32.40 | -27.48 | -30.21 | +0.15 | 145 |
| 20270101/01 | 14 | 3 | 2.30 | -0.34 | 1.96 | 0.32 | +0.17 | 154 |
| 20270101/02 | 15 | 3 | 2.97 | -0.71 | 2.26 | 0.11 | +0.06 | 174 |
| 20270101/03 | 14 | 1 | 0.86 | -0.83 | 0.03 | -0.59 | -2.50 | 180 |
| 20270101/09 | 12 | 3 | 0.46 | 0.96 | 1.42 | 1.10 | -0.69 | 191 |
| 20270101/10 | 12 | 12 | 1.86 | -1.91 | -0.05 | -1.34 | +0.26 | 204 |
| 20270101/11 | 11 | 8 | 1.52 | -0.48 | 1.04 | 0.01 | -0.69 | 196 |
| 20270101/12 | 12 | 5 | 2.16 | 3.39 | 5.55 | 4.15 | +1.21 | 217 |
| 20270101/13 | 13 | 5 | 3.33 | -4.00 | -0.67 | -2.78 | -1.70 | 176 |
| 20270101/14 | 13 | 8 | 5.55 | 5.99 | 11.55 | 7.90 | -3.63 | 201 |
| 20270101/15 | 13 | 2 | 1.63 | 3.21 | 4.84 | 3.82 | +0.82 | 184 |
| 20270101/15 | 13 | 16 | 3.36 | -3.24 | 0.13 | -1.94 | -0.15 | 166 |
| 20270101/16 | 14 | 9 | 3.34 | -2.42 | 0.92 | -1.29 | +0.22 | 197 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Next Grok Model (4.8+) released by January 7, 2027? | 5.26 | -56.79 | -51.53 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.13 | -51.92 | -35.78 |
| Will the Houthis successfully target shipping by December 31, 2026? | 7.88 | -39.43 | -31.56 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 11.87 | -34.91 | -23.04 |
| US x Iran effective ceasefire continues through January 2, 2027? | 1.75 | -23.26 | -21.51 |
| US strike on Cuba by December 31? | 7.38 | -27.14 | -19.75 |
| Will Donald Trump visit South Carolina in 2027? | 1.96 | -18.21 | -16.25 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 16.33 | -29.31 | -12.98 |
| US x Cuba effective ceasefire continues through January 8, 2027? | 6.79 | 8.70 | 15.49 |
| O/U 7.5 Rounds | 19.22 | -3.00 | 16.22 |
| Israel x Iran ceasefire continues through January 1, 2027? | 12.95 | 10.69 | 23.65 |
| Will Frank Ocean release a new song in 2026? | 1.93 | 21.92 | 23.85 |
| Will Jake Paul win by decision? | 6.05 | 18.37 | 24.42 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.34 | 10.03 | 25.36 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 13.22 | 13.20 | 26.42 |
| Will 4 Jensen Huang affairs be reported by December 31? | 26.77 | 20.78 | 47.56 |