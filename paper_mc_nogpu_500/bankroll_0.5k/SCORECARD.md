# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 174 (150.1 h of data).
- **Reward:** $426.61 (pessimistic $171.58, optimistic $571.63).
- **Fill PnL** (marked to mid): $-35.05 on 1,054 fills, $21,746 traded.
- **Net:** $391.57, pessimistic $136.53. That is about $63 per day (pessimistic $22).
- **Hours with a positive net:** 114 of 174.

- **Open inventory now:** $256.77 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $389.00, pessimistic $133.96. Inventory at liquidation $254.20 against $256.77 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +78.31% (pessimistic +27.31%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $27.03 (pessimistic $9.71, optimistic $40.21).
- **Fill PnL** (marked to mid): $-20.89 on 55 fills, $1,350 traded.
- **Net:** $6.14, pessimistic $-11.18. That is about $7 per day (pessimistic $-13).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261228/19 | 13 | 21 | 4.42 | -3.15 | 1.27 | -1.38 | -1.09 | 179 |
| 20261228/20 | 13 | 7 | 5.14 | 11.51 | 16.65 | 13.70 | +1.19 | 148 |
| 20261228/21 | 14 | 5 | 3.51 | -1.88 | 1.63 | -0.33 | +0.67 | 144 |
| 20261228/22 | 12 | 9 | 5.52 | 1.99 | 7.51 | 4.51 | +0.36 | 184 |
| 20261228/23 | 12 | 17 | 5.12 | 21.96 | 27.08 | 24.11 | -0.39 | 171 |
| 20261229/00 | 11 | 10 | 2.38 | 4.95 | 7.33 | 5.88 | +0.02 | 236 |
| 20261229/00 | 11 | 2 | 0.70 | 4.00 | 4.70 | 4.27 | -0.25 | 211 |
| 20261229/01 | 10 | 5 | 1.18 | -5.13 | -3.94 | -4.68 | -0.88 | 153 |
| 20261229/02 | 11 | 9 | 2.75 | -1.91 | 0.83 | -0.88 | +0.81 | 185 |
| 20261229/03 | 12 | 2 | 1.85 | 0.56 | 2.41 | 1.21 | -0.67 | 210 |
| 20261229/04 | 11 | 11 | 11.50 | -3.18 | 8.32 | 1.35 | -0.06 | 234 |
| 20261229/05 | 11 | 6 | 5.60 | -1.49 | 4.11 | 0.51 | +0.43 | 255 |
| 20261229/05 | 11 | 0 | 0.12 | 0.00 | 0.12 | 0.04 | +nan | 255 |
| 20261229/06 | 11 | 6 | 1.58 | 0.15 | 1.73 | 0.69 | +0.24 | 204 |
| 20261229/07 | 11 | 5 | 2.18 | 0.24 | 2.42 | 0.92 | +0.50 | 240 |
| 20261229/08 | 12 | 0 | 1.05 | 0.93 | 1.98 | 1.27 | +nan | 241 |
| 20261229/09 | 13 | 9 | 1.42 | -14.16 | -12.74 | -13.69 | +0.22 | 150 |
| 20261229/10 | 13 | 1 | 1.26 | 1.50 | 2.76 | 1.96 | +0.50 | 196 |
| 20261229/11 | 13 | 2 | 0.99 | 3.21 | 4.20 | 3.46 | -1.00 | 174 |
| 20261229/18 | 12 | 4 | 0.77 | -3.64 | -2.87 | -3.39 | +1.35 | 185 |
| 20261229/19 | 14 | 3 | 1.34 | 0.05 | 1.39 | 0.55 | -0.33 | 172 |
| 20261229/20 | 13 | 0 | 0.80 | -2.28 | -1.48 | -1.96 | +nan | 170 |
| 20261229/21 | 13 | 3 | 1.37 | -3.28 | -1.90 | -2.78 | -2.00 | 177 |
| 20261229/22 | 13 | 0 | 1.90 | 0.78 | 2.68 | 1.49 | +nan | 178 |
| 20261229/23 | 13 | 2 | 0.64 | -3.94 | -3.30 | -3.70 | +0.00 | 246 |
| 20261229/23 | 12 | 3 | 0.68 | 1.34 | 2.02 | 1.61 | +0.15 | 171 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 5.19 | -45.11 | -39.93 |
| McEntee's Republican nomination odds dip to 5% by March 31? | 14.69 | -28.58 | -13.89 |
| Cuban regime falls by June 30, 2027? | 7.13 | -19.21 | -12.08 |
| O/U 5.5 Rounds | 3.73 | -13.20 | -9.46 |
| Will PPI YoY be 5.2% or less in December? | 2.74 | -12.00 | -9.26 |
| McEntee's Republican nomination odds hit 12% by March 31? | 5.29 | -11.40 | -6.11 |
| Will India’s Unemployment Rate increase in December? | 2.76 | -5.50 | -2.74 |
| Trump tries to fire Warsh by December 31, 2027? | 1.78 | -4.00 | -2.22 |
| Will Trump veto the chip export bill? | 21.87 | 3.07 | 24.94 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 15.75 | 9.25 | 25.00 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 17.22 | 8.81 | 26.03 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 14.17 | 18.20 | 32.37 |
| Will Frank Ocean release a new song in 2026? | 2.44 | 33.77 | 36.21 |
| US strike on Cuba by December 31? | 27.26 | 15.84 | 43.10 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.92 | 38.48 | 54.40 |
| O/U 7.5 Rounds | 8.30 | 83.21 | 91.50 |