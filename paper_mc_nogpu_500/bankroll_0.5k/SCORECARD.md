# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 214 (184.9 h of data).
- **Reward:** $552.74 (pessimistic $218.83, optimistic $750.25).
- **Fill PnL** (marked to mid): $-137.96 on 1,341 fills, $28,670 traded.
- **Net:** $414.77, pessimistic $80.87. That is about $54 per day (pessimistic $10).
- **Hours with a positive net:** 138 of 214.

- **Open inventory now:** $166.46 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $409.21, pessimistic $75.31. Inventory at liquidation $160.90 against $166.46 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +82.95% (pessimistic +16.17%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $83.29 (pessimistic $29.21, optimistic $117.64).
- **Fill PnL** (marked to mid): $-54.77 on 190 fills, $4,572 traded.
- **Net:** $28.52, pessimistic $-25.56. That is about $33 per day (pessimistic $-30).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/12 | 11 | 11 | 1.85 | 0.22 | 2.07 | 0.71 | +0.07 | 141 |
| 20261230/13 | 9 | 3 | 0.37 | -7.87 | -7.50 | -7.74 | -4.56 | 143 |
| 20261230/14 | 11 | 2 | 1.21 | 6.53 | 7.74 | 6.90 | -0.50 | 122 |
| 20261230/15 | 11 | 4 | 0.57 | -0.32 | 0.25 | -0.07 | -0.27 | 162 |
| 20261230/15 | 12 | 0 | 0.10 | -4.48 | -4.38 | -4.44 | +nan | 157 |
| 20261230/16 | 12 | 2 | 0.23 | 0.18 | 0.41 | 0.27 | -0.07 | 161 |
| 20261230/17 | 12 | 2 | 0.86 | -4.82 | -3.96 | -4.48 | -2.00 | 219 |
| 20261230/18 | 10 | 2 | 0.72 | -0.85 | -0.13 | -0.54 | +0.38 | 257 |
| 20261230/19 | 10 | 2 | 2.32 | -1.27 | 1.05 | -0.19 | -0.44 | 252 |
| 20261230/20 | 10 | 5 | 0.89 | -15.41 | -14.52 | -15.03 | -6.03 | 254 |
| 20261230/21 | 11 | 4 | 0.65 | 1.10 | 1.75 | 1.38 | -0.17 | 272 |
| 20261231/00 | 9 | 25 | 0.30 | -15.86 | -15.56 | -15.75 | +0.78 | 277 |
| 20261231/01 | 10 | 7 | 0.65 | -1.89 | -1.24 | -1.68 | -0.59 | 86 |
| 20261231/02 | 12 | 3 | 0.90 | -0.99 | -0.08 | -0.64 | +0.00 | 130 |
| 20261231/03 | 12 | 4 | 1.05 | -2.61 | -1.56 | -2.24 | +0.50 | 166 |
| 20261231/04 | 12 | 4 | 3.87 | 2.15 | 6.02 | 3.59 | +0.43 | 213 |
| 20261231/05 | 11 | 7 | 3.84 | -15.51 | -11.67 | -14.13 | -1.11 | 179 |
| 20261231/05 | 12 | 1 | 3.80 | 2.66 | 6.46 | 4.50 | +1.00 | 203 |
| 20261231/06 | 11 | 6 | 9.67 | 4.41 | 14.09 | 9.34 | -1.04 | 199 |
| 20261231/07 | 12 | 5 | 6.70 | -4.98 | 1.72 | -2.22 | -0.78 | 193 |
| 20261231/08 | 12 | 9 | 1.42 | 12.29 | 13.71 | 12.77 | +0.50 | 137 |
| 20261231/09 | 12 | 5 | 1.55 | -0.65 | 0.91 | -0.12 | -1.85 | 101 |
| 20261231/10 | 12 | 3 | 1.87 | -3.99 | -2.12 | -3.29 | -1.04 | 107 |
| 20261231/11 | 13 | 7 | 3.35 | -7.61 | -4.26 | -6.37 | -1.63 | 185 |
| 20261231/12 | 14 | 8 | 2.17 | 6.96 | 9.13 | 7.76 | +0.66 | 109 |
| 20261231/13 | 13 | 5 | 2.28 | 4.21 | 6.49 | 4.98 | -0.03 | 113 |
| 20261231/14 | 13 | 3 | 1.10 | -5.84 | -4.74 | -5.48 | -1.49 | 199 |
| 20261231/15 | 14 | 0 | 1.43 | -0.38 | 1.05 | 0.09 | +nan | 199 |
| 20261231/16 | 14 | 0 | 0.72 | -0.54 | 0.19 | -0.31 | +nan | 198 |
| 20261231/16 | 15 | 1 | 0.60 | -1.44 | -0.85 | -1.26 | +0.50 | 217 |
| 20261231/17 | 14 | 6 | 1.04 | 8.46 | 9.51 | 8.86 | -0.32 | 237 |
| 20261231/18 | 15 | 8 | 1.66 | 0.93 | 2.58 | 1.55 | +0.32 | 235 |
| 20261231/19 | 14 | 21 | 2.22 | -15.91 | -13.70 | -15.12 | -2.25 | 188 |
| 20261231/20 | 15 | 7 | 5.12 | -23.08 | -17.95 | -21.39 | +1.67 | 159 |
| 20261231/21 | 13 | 6 | 4.17 | 3.22 | 7.38 | 4.73 | +0.82 | 159 |
| 20261231/21 | 13 | 1 | 0.39 | 0.85 | 1.24 | 1.01 | +2.00 | 164 |
| 20261231/22 | 13 | 7 | 4.43 | 2.91 | 7.34 | 4.46 | +0.74 | 210 |
| 20261231/23 | 13 | 35 | 17.68 | 14.40 | 32.08 | 20.54 | +0.90 | 99 |
| 20270101/00 | 15 | 20 | 11.54 | -23.43 | -11.89 | -19.16 | -0.70 | 99 |
| 20270101/01 | 15 | 12 | 5.85 | 4.56 | 10.42 | 6.57 | -1.34 | 90 |
| 20270101/02 | 16 | 2 | 3.05 | 2.39 | 5.44 | 3.48 | -0.28 | 102 |
| 20270101/03 | 15 | 1 | 2.11 | -1.35 | 0.76 | -0.57 | -2.00 | 130 |
| 20270101/09 | 16 | 2 | 0.53 | -11.37 | -10.84 | -11.19 | -0.27 | 106 |
| 20270101/10 | 15 | 24 | 4.31 | 0.37 | 4.68 | 1.77 | +0.16 | 147 |
| 20270101/11 | 15 | 7 | 2.85 | -1.33 | 1.52 | -0.32 | -0.01 | 218 |
| 20270101/12 | 16 | 4 | 1.24 | -3.57 | -2.34 | -3.15 | +0.79 | 201 |
| 20270101/13 | 16 | 5 | 2.39 | -0.89 | 1.50 | -0.08 | -1.10 | 139 |
| 20270101/14 | 16 | 5 | 4.44 | -14.90 | -10.46 | -13.30 | +0.55 | 166 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 5.19 | -45.11 | -39.93 |
| US x Iran effective ceasefire continues through January 8, 2027? | 2.53 | -21.13 | -18.60 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 4.15 | -21.00 | -16.85 |
| McEntee's Republican nomination odds dip to 5% by March 31? | 14.69 | -28.58 | -13.89 |
| Will Donald Trump publicly insult Thomas Massie by January 31, 2027? | 0.95 | -14.00 | -13.05 |
| Cuban regime falls by June 30, 2027? | 7.81 | -18.16 | -10.35 |
| O/U 5.5 Rounds | 3.73 | -13.20 | -9.46 |
| Will PPI YoY be 5.2% or less in December? | 2.74 | -12.00 | -9.26 |
| Will Trump veto the chip export bill? | 21.87 | 3.07 | 24.94 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 17.22 | 8.81 | 26.03 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 14.17 | 19.17 | 33.35 |
| Will Frank Ocean release a new song in 2026? | 2.44 | 33.77 | 36.21 |
| US strike on Cuba by December 31? | 27.26 | 15.84 | 43.10 |
| Israel x Iran ceasefire continues through January 2, 2027? | 30.23 | 14.92 | 45.15 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.92 | 38.48 | 54.40 |
| O/U 7.5 Rounds | 8.30 | 83.21 | 91.50 |