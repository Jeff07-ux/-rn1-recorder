# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 301 (259.3 h of data).
- **Reward:** $676.03 (pessimistic $270.66, optimistic $972.35).
- **Fill PnL** (marked to mid): $-335.54 on 2,031 fills, $45,525 traded.
- **Net:** $340.50, pessimistic $-64.88. That is about $32 per day (pessimistic $-6).
- **Hours with a positive net:** 192 of 301.

- **Open inventory now:** $89.27 across 19 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $336.69, pessimistic $-68.69. Inventory at liquidation $85.46 against $89.27 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +68.10% (pessimistic -12.98%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.8 h of data).
- **Reward:** $108.71 (pessimistic $39.00, optimistic $155.36).
- **Fill PnL** (marked to mid): $-11.02 on 476 fills, $11,807 traded.
- **Net:** $97.69, pessimistic $27.97. That is about $118 per day (pessimistic $34).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/21 | 13 | 18 | 10.21 | -20.76 | -10.55 | -17.07 | +0.12 | 194 |
| 20261231/21 | 14 | 0 | 0.73 | -5.34 | -4.62 | -5.09 | +nan | 189 |
| 20261231/22 | 14 | 7 | 3.13 | 5.17 | 8.31 | 6.26 | +0.27 | 129 |
| 20261231/23 | 15 | 40 | 20.25 | 22.23 | 42.49 | 29.31 | +1.36 | 83 |
| 20270101/00 | 16 | 13 | 5.88 | -27.31 | -21.44 | -25.17 | -0.06 | 146 |
| 20270101/01 | 16 | 6 | 3.84 | -0.22 | 3.62 | 0.96 | -0.41 | 108 |
| 20270101/02 | 17 | 3 | 2.17 | 1.84 | 4.02 | 2.59 | +0.28 | 140 |
| 20270101/03 | 16 | 6 | 1.64 | -1.30 | 0.33 | -0.74 | -2.00 | 183 |
| 20270101/09 | 15 | 4 | 0.23 | -9.03 | -8.80 | -8.95 | -0.94 | 236 |
| 20270101/10 | 14 | 8 | 1.59 | 1.54 | 3.14 | 2.08 | +0.19 | 203 |
| 20270101/11 | 14 | 10 | 2.12 | 6.14 | 8.25 | 6.85 | -0.04 | 166 |
| 20270101/12 | 15 | 6 | 3.12 | 4.45 | 7.58 | 5.56 | +1.01 | 180 |
| 20270101/13 | 16 | 11 | 5.94 | -10.95 | -5.01 | -8.75 | -1.95 | 176 |
| 20270101/14 | 15 | 6 | 5.53 | -5.62 | -0.09 | -3.66 | -1.71 | 173 |
| 20270101/15 | 15 | 2 | 2.10 | 2.48 | 4.58 | 3.24 | +0.49 | 120 |
| 20270101/15 | 16 | 3 | 3.02 | 1.32 | 4.35 | 2.43 | +0.12 | 140 |
| 20270101/16 | 16 | 14 | 7.01 | -0.75 | 6.27 | 1.72 | +0.37 | 130 |
| 20270101/17 | 16 | 17 | 5.26 | -2.18 | 3.08 | -0.33 | +0.55 | 157 |
| 20270101/18 | 18 | 43 | 7.99 | 7.78 | 15.77 | 11.13 | +0.22 | 231 |
| 20270101/19 | 17 | 38 | 5.37 | 0.83 | 6.21 | 2.79 | +0.09 | 166 |
| 20270101/20 | 19 | 43 | 4.77 | -4.68 | 0.09 | -3.02 | +0.54 | 116 |
| 20270101/20 | 20 | 29 | 2.31 | 1.71 | 4.02 | 2.51 | +0.26 | 185 |
| 20270101/21 | 20 | 100 | 9.30 | 23.85 | 33.15 | 27.24 | -0.20 | 161 |
| 20270101/22 | 18 | 65 | 3.50 | -25.65 | -22.15 | -24.36 | -0.15 | 110 |
| 20270101/23 | 12 | 2 | 1.91 | 2.64 | 4.55 | 3.36 | -2.41 | 89 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Next Grok Model (4.8+) released by January 7, 2027? | 4.10 | -56.25 | -52.15 |
| Will Trump veto the chip export bill? | 26.32 | -47.29 | -20.97 |
| US x Iran effective ceasefire continues through January 2, 2027? | 2.93 | -22.60 | -19.67 |
| US x Iran effective ceasefire continues through January 8, 2027? | 6.52 | -25.07 | -18.55 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.55 | -23.00 | -18.45 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 13.73 | -27.38 | -13.65 |
| Will Donald Trump publicly insult Thomas Massie by January 31, 2027? | 1.00 | -14.00 | -13.00 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.86 | -13.00 | -11.14 |
| O/U 7.5 Rounds | 19.92 | 3.38 | 23.29 |
| Israel x Iran ceasefire continues through January 1, 2027? | 15.64 | 19.50 | 35.14 |
| Will Frank Ocean release a new song in 2026? | 2.29 | 33.79 | 36.07 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 22.56 | 20.51 | 43.07 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.55 | 28.69 | 48.25 |
| Israel x Iran ceasefire continues through January 31, 2027? | 18.89 | 30.66 | 49.55 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |
| Israel x Iran ceasefire continues through January 2, 2027? | 43.00 | 35.71 | 78.71 |