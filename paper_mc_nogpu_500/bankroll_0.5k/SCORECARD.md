# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 200 (173.3 h of data).
- **Reward:** $487.79 (pessimistic $195.93, optimistic $658.11).
- **Fill PnL** (marked to mid): $-109.83 on 1,210 fills, $25,295 traded.
- **Net:** $377.96, pessimistic $86.10. That is about $52 per day (pessimistic $12).
- **Hours with a positive net:** 128 of 200.

- **Open inventory now:** $159.42 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $373.70, pessimistic $81.84. Inventory at liquidation $155.16 against $159.42 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +75.59% (pessimistic +17.22%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $57.96 (pessimistic $22.89, optimistic $81.82).
- **Fill PnL** (marked to mid): $-58.10 on 149 fills, $3,469 traded.
- **Net:** $-0.14, pessimistic $-35.21. That is about $-0 per day (pessimistic $-40).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/00 | 12 | 0 | 1.44 | -9.65 | -8.21 | -8.98 | +nan | 149 |
| 20261230/01 | 12 | 3 | 1.40 | -0.54 | 0.86 | -0.01 | -0.00 | 180 |
| 20261230/02 | 12 | 1 | 1.51 | 1.39 | 2.91 | 1.83 | -2.50 | 94 |
| 20261230/03 | 13 | 0 | 2.05 | -1.15 | 0.90 | -0.38 | +nan | 92 |
| 20261230/04 | 14 | 7 | 3.54 | 3.54 | 7.08 | 4.91 | -2.25 | 85 |
| 20261230/04 | 13 | 0 | 0.12 | 0.00 | 0.12 | 0.04 | +nan | 85 |
| 20261230/05 | 13 | 4 | 1.95 | -1.31 | 0.63 | -0.54 | -1.60 | 85 |
| 20261230/06 | 13 | 0 | 1.09 | -0.59 | 0.50 | -0.19 | +nan | 85 |
| 20261230/07 | 13 | 2 | 1.05 | 0.82 | 1.87 | 1.15 | +1.00 | 81 |
| 20261230/08 | 13 | 5 | 0.96 | 0.50 | 1.46 | 0.78 | -0.41 | 117 |
| 20261230/09 | 12 | 1 | 1.34 | -2.84 | -1.50 | -2.43 | -1.50 | 170 |
| 20261230/10 | 12 | 0 | 0.48 | -3.47 | -2.99 | -3.31 | +nan | 167 |
| 20261230/10 | 12 | 0 | 1.06 | 4.58 | 5.64 | 4.95 | +nan | 172 |
| 20261230/11 | 12 | 1 | 1.80 | 1.86 | 3.66 | 2.48 | -6.50 | 131 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 5.19 | -45.11 | -39.93 |
| US x Iran effective ceasefire continues through January 8, 2027? | 2.26 | -21.13 | -18.87 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 4.15 | -21.00 | -16.85 |
| McEntee's Republican nomination odds dip to 5% by March 31? | 14.69 | -28.58 | -13.89 |
| Will Donald Trump publicly insult Thomas Massie by January 31, 2027? | 0.95 | -14.00 | -13.05 |
| Cuban regime falls by June 30, 2027? | 7.56 | -19.16 | -11.60 |
| O/U 5.5 Rounds | 3.73 | -13.20 | -9.46 |
| Will PPI YoY be 5.2% or less in December? | 2.74 | -12.00 | -9.26 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 16.12 | 9.25 | 25.37 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 11.79 | 13.77 | 25.57 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 17.22 | 8.81 | 26.03 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 14.17 | 19.17 | 33.35 |
| Will Frank Ocean release a new song in 2026? | 2.44 | 33.77 | 36.21 |
| US strike on Cuba by December 31? | 27.26 | 15.84 | 43.10 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.92 | 38.48 | 54.40 |
| O/U 7.5 Rounds | 8.30 | 83.21 | 91.50 |