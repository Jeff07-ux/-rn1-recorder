# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 239 (206.2 h of data).
- **Reward:** $614.09 (pessimistic $241.36, optimistic $843.58).
- **Fill PnL** (marked to mid): $-249.66 on 1,649 fills, $37,002 traded.
- **Net:** $364.43, pessimistic $-8.30. That is about $42 per day (pessimistic $-1).
- **Hours with a positive net:** 152 of 239.

- **Open inventory now:** $236.85 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $359.81, pessimistic $-12.92. Inventory at liquidation $232.23 against $236.85 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +72.89% (pessimistic -1.66%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $58.91 (pessimistic $21.63, optimistic $89.49).
- **Fill PnL** (marked to mid): $-113.97 on 300 fills, $8,160 traded.
- **Net:** $-55.06, pessimistic $-92.34. That is about $-63 per day (pessimistic $-106).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20270101/15 | 16 | 8 | 2.44 | 2.28 | 4.72 | 3.17 | +0.70 | 198 |
| 20270101/15 | 16 | 17 | 4.41 | -2.01 | 2.40 | -0.30 | -0.55 | 179 |
| 20270101/16 | 17 | 12 | 6.28 | 0.61 | 6.89 | 2.83 | -0.46 | 172 |
| 20270101/17 | 17 | 14 | 6.56 | 2.91 | 9.47 | 5.25 | +0.91 | 149 |
| 20270101/18 | 18 | 14 | 5.08 | -11.11 | -6.03 | -9.17 | -0.28 | 88 |
| 20270101/19 | 18 | 11 | 4.62 | -5.09 | -0.47 | -3.34 | +0.67 | 126 |
| 20270101/20 | 18 | 12 | 3.30 | -23.46 | -20.16 | -22.25 | +0.83 | 129 |
| 20270101/20 | 18 | 13 | 2.93 | -12.51 | -9.58 | -11.50 | -0.68 | 149 |
| 20270101/21 | 19 | 37 | 4.58 | -1.79 | 2.79 | -0.16 | -1.36 | 56 |
| 20270101/22 | 16 | 50 | 2.78 | -71.73 | -68.96 | -70.85 | -0.71 | 96 |
| 20270101/23 | 15 | 3 | 0.87 | 1.84 | 2.71 | 2.18 | +0.85 | 85 |
| 20270102/00 | 13 | 7 | 0.92 | -10.42 | -9.50 | -10.08 | -1.67 | 149 |
| 20270102/01 | 12 | 1 | 1.12 | 9.96 | 11.08 | 10.43 | -0.00 | 161 |
| 20270102/02 | 12 | 0 | 0.11 | -0.00 | 0.11 | 0.04 | +nan | 161 |
| 20270102/02 | 12 | 0 | 0.56 | -0.77 | -0.21 | -0.53 | +nan | 160 |
| 20270102/03 | 12 | 1 | 1.31 | -9.03 | -7.72 | -8.55 | -1.15 | 180 |
| 20270102/04 | 12 | 7 | 1.28 | -2.62 | -1.34 | -2.14 | -1.20 | 185 |
| 20270102/05 | 12 | 6 | 1.64 | 8.71 | 10.35 | 9.31 | -0.59 | 227 |
| 20270102/06 | 12 | 7 | 1.94 | 4.99 | 6.93 | 5.70 | +0.57 | 304 |
| 20270102/07 | 11 | 13 | 1.41 | 2.30 | 3.70 | 2.85 | -0.02 | 193 |
| 20270102/07 | 13 | 0 | 1.41 | -0.66 | 0.75 | -0.12 | +nan | 192 |
| 20270102/08 | 13 | 16 | 1.74 | -6.65 | -4.92 | -5.99 | -0.12 | 302 |
| 20270102/09 | 12 | 9 | 1.63 | -4.00 | -2.37 | -3.40 | -0.13 | 285 |
| 20270102/10 | 13 | 39 | 1.33 | 12.25 | 13.58 | 12.69 | +0.36 | 237 |
| 20270102/11 | 14 | 11 | 1.11 | 4.31 | 5.42 | 4.76 | +0.51 | 237 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 3, 2027? | 10.09 | -63.07 | -52.98 |
| Will the Houthis successfully target shipping by December 31, 2026? | 5.19 | -45.11 | -39.93 |
| US x Iran effective ceasefire continues through January 8, 2027? | 5.28 | -26.63 | -21.35 |
| Cuban regime falls by June 30, 2027? | 8.73 | -26.81 | -18.07 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 4.15 | -21.00 | -16.85 |
| Israel x Iran ceasefire continues through January 4, 2027? | 10.59 | -26.44 | -15.85 |
| US x Iran effective ceasefire continues through January 31, 2027? | 11.14 | -26.14 | -15.00 |
| McEntee's Republican nomination odds dip to 5% by March 31? | 14.69 | -28.58 | -13.89 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 17.22 | 8.81 | 26.03 |
| Iran leadership change by January 31, 2027? | 4.30 | 26.76 | 31.06 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 14.17 | 19.17 | 33.35 |
| Will Frank Ocean release a new song in 2026? | 2.44 | 33.77 | 36.21 |
| US strike on Cuba by December 31? | 27.26 | 15.84 | 43.10 |
| Israel x Iran ceasefire continues through January 2, 2027? | 33.82 | 18.18 | 52.00 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.92 | 38.48 | 54.40 |
| O/U 7.5 Rounds | 8.30 | 83.21 | 91.50 |