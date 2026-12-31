# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 276 (238.6 h of data).
- **Reward:** $557.11 (pessimistic $227.97, optimistic $802.21).
- **Fill PnL** (marked to mid): $-303.75 on 1,537 fills, $33,215 traded.
- **Net:** $253.36, pessimistic $-75.78. That is about $25 per day (pessimistic $-8).
- **Hours with a positive net:** 174 of 276.

- **Open inventory now:** $234.61 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $243.47, pessimistic $-85.67. Inventory at liquidation $224.72 against $234.61 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +50.67% (pessimistic -15.16%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $74.88 (pessimistic $28.91, optimistic $106.60).
- **Fill PnL** (marked to mid): $-100.45 on 263 fills, $6,018 traded.
- **Net:** $-25.58, pessimistic $-71.54. That is about $-29 per day (pessimistic $-81).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/00 | 11 | 0 | 1.65 | -3.19 | -1.54 | -2.43 | +nan | 165 |
| 20261230/01 | 11 | 6 | 1.32 | -2.79 | -1.47 | -2.26 | -0.70 | 252 |
| 20261230/02 | 10 | 1 | 1.52 | 1.94 | 3.46 | 2.45 | +0.50 | 243 |
| 20261230/03 | 11 | 2 | 0.58 | -0.10 | 0.47 | 0.10 | +0.01 | 243 |
| 20261230/04 | 11 | 5 | 2.75 | 0.02 | 2.77 | 1.11 | -1.67 | 177 |
| 20261230/04 | 11 | 0 | 0.09 | 0.00 | 0.09 | 0.04 | +nan | 177 |
| 20261230/05 | 11 | 2 | 2.52 | -0.02 | 2.51 | 0.91 | -1.75 | 161 |
| 20261230/06 | 11 | 0 | 0.81 | -0.05 | 0.76 | 0.25 | +nan | 161 |
| 20261230/07 | 11 | 1 | 1.28 | 2.65 | 3.94 | 3.10 | +1.00 | 81 |
| 20261230/08 | 12 | 0 | 1.39 | 0.23 | 1.61 | 0.73 | +nan | 82 |
| 20261230/09 | 12 | 0 | 0.88 | 0.06 | 0.94 | 0.31 | +nan | 82 |
| 20261230/10 | 12 | 0 | 0.41 | 0.42 | 0.84 | 0.52 | +nan | 82 |
| 20261230/10 | 12 | 0 | 0.51 | 0.50 | 1.01 | 0.65 | +nan | 83 |
| 20261230/11 | 12 | 3 | 2.04 | 2.50 | 4.54 | 3.28 | -2.00 | 42 |
| 20261230/12 | 11 | 9 | 1.55 | 2.99 | 4.54 | 3.46 | -0.17 | 99 |
| 20261230/13 | 10 | 4 | 0.96 | -6.64 | -5.68 | -6.34 | -2.17 | 110 |
| 20261230/14 | 10 | 5 | 1.07 | 8.60 | 9.67 | 9.01 | +0.40 | 145 |
| 20261230/15 | 11 | 4 | 0.57 | -1.29 | -0.72 | -1.09 | -0.16 | 215 |
| 20261230/15 | 11 | 2 | 0.42 | -9.20 | -8.78 | -9.03 | -0.47 | 252 |
| 20261230/16 | 12 | 20 | 2.89 | -3.15 | -0.26 | -1.85 | +0.18 | 232 |
| 20261230/17 | 12 | 8 | 3.08 | -9.02 | -5.94 | -7.65 | -0.83 | 219 |
| 20261230/18 | 11 | 1 | 1.11 | 1.23 | 2.35 | 1.72 | +1.00 | 137 |
| 20261230/19 | 12 | 2 | 2.11 | 5.10 | 7.21 | 6.00 | -0.50 | 166 |
| 20261230/20 | 11 | 6 | 0.90 | -13.62 | -12.72 | -13.27 | -4.34 | 188 |
| 20261230/21 | 12 | 2 | 0.97 | 1.70 | 2.67 | 2.14 | +0.47 | 201 |
| 20261231/00 | 10 | 1 | 0.60 | 3.60 | 4.20 | 3.79 | +1.45 | 207 |
| 20261231/01 | 11 | 9 | 0.78 | -14.24 | -13.46 | -14.00 | -2.10 | 153 |
| 20261231/02 | 12 | 10 | 1.76 | 3.39 | 5.15 | 4.05 | -0.27 | 249 |
| 20261231/03 | 11 | 7 | 1.17 | 0.44 | 1.61 | 0.74 | +0.73 | 266 |
| 20261231/04 | 10 | 23 | 5.78 | 8.27 | 14.05 | 10.60 | +0.33 | 216 |
| 20261231/05 | 10 | 6 | 1.38 | -10.06 | -8.68 | -9.60 | +0.46 | 195 |
| 20261231/05 | 12 | 5 | 1.33 | -2.80 | -1.47 | -2.27 | -3.15 | 226 |
| 20261231/06 | 11 | 13 | 9.90 | 9.93 | 19.84 | 14.84 | -0.62 | 192 |
| 20261231/07 | 12 | 10 | 7.99 | -20.94 | -12.95 | -17.63 | -0.12 | 215 |
| 20261231/08 | 13 | 12 | 2.86 | 5.52 | 8.37 | 6.48 | -0.12 | 191 |
| 20261231/09 | 13 | 11 | 5.12 | -6.97 | -1.85 | -5.08 | -0.60 | 274 |
| 20261231/10 | 12 | 18 | 2.06 | -2.42 | -0.36 | -1.66 | +0.27 | 166 |
| 20261231/11 | 13 | 15 | 3.19 | -1.68 | 1.51 | -0.47 | -0.52 | 163 |
| 20261231/12 | 14 | 14 | 2.61 | 1.37 | 3.98 | 2.40 | -0.50 | 214 |
| 20261231/13 | 14 | 10 | 3.09 | 4.17 | 7.26 | 5.24 | -1.18 | 124 |
| 20261231/14 | 14 | 0 | 1.77 | 2.48 | 4.25 | 3.04 | +nan | 126 |
| 20261231/15 | 15 | 1 | 1.16 | 1.20 | 2.35 | 1.58 | +1.00 | 138 |
| 20261231/16 | 14 | 0 | 1.11 | 0.80 | 1.91 | 1.13 | +nan | 139 |
| 20261231/16 | 16 | 1 | 0.73 | -0.75 | -0.02 | -0.51 | +0.50 | 158 |
| 20261231/17 | 16 | 15 | 1.56 | 0.09 | 1.65 | 0.69 | -1.00 | 225 |
| 20261231/18 | 16 | 23 | 2.66 | -5.74 | -3.08 | -4.74 | -1.15 | 236 |
| 20261231/19 | 13 | 27 | 7.40 | -8.47 | -1.07 | -5.79 | -1.48 | 276 |
| 20261231/20 | 14 | 30 | 7.91 | -69.35 | -61.44 | -66.53 | -1.17 | 235 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Next Grok Model (4.8+) released by January 7, 2027? | 3.82 | -39.10 | -35.28 |
| US x Iran effective ceasefire continues through January 8, 2027? | 2.82 | -26.07 | -23.24 |
| Will Trump veto the chip export bill? | 26.32 | -47.29 | -20.97 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.55 | -23.00 | -18.45 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 13.73 | -27.38 | -13.65 |
| Will Donald Trump publicly insult Thomas Massie by January 31, 2027? | 1.00 | -14.00 | -13.00 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.86 | -13.00 | -11.14 |
| Cuban regime falls by June 30, 2027? | 4.88 | -16.02 | -11.14 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 14.13 | 5.06 | 19.19 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 6.72 | 12.56 | 19.27 |
| O/U 7.5 Rounds | 19.92 | 3.38 | 23.29 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 20.17 | 14.41 | 34.59 |
| Will Frank Ocean release a new song in 2026? | 2.29 | 33.79 | 36.07 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.55 | 28.69 | 48.25 |
| Israel x Iran ceasefire continues through January 31, 2027? | 7.84 | 40.43 | 48.27 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |