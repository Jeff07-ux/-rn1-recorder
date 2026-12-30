# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 151 (130.3 h of data).
- **Reward:** $400.22 (pessimistic $162.11, optimistic $532.45).
- **Fill PnL** (marked to mid): $-18.10 on 1,001 fills, $20,468 traded.
- **Net:** $382.12, pessimistic $144.01. That is about $70 per day (pessimistic $27).
- **Hours with a positive net:** 98 of 151.

- **Open inventory now:** $246.37 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $371.18, pessimistic $133.07. Inventory at liquidation $235.43 against $246.37 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +76.42% (pessimistic +28.80%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $60.66 (pessimistic $23.59, optimistic $88.01).
- **Fill PnL** (marked to mid): $10.93 on 118 fills, $3,223 traded.
- **Net:** $71.59, pessimistic $34.52. That is about $82 per day (pessimistic $39).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/18 | 11 | 23 | 2.86 | -8.82 | -5.96 | -7.74 | -0.52 | 188 |
| 20261227/19 | 10 | 10 | 24.34 | -0.88 | 23.47 | 3.46 | -1.20 | 185 |
| 20261227/20 | 12 | 10 | 0.63 | 10.13 | 10.76 | 10.32 | -2.25 | 221 |
| 20261227/20 | 10 | 1 | 0.40 | 1.17 | 1.57 | 1.33 | +0.50 | 222 |
| 20261227/21 | 10 | 7 | 1.91 | 1.99 | 3.89 | 2.60 | +1.10 | 179 |
| 20261227/22 | 12 | 4 | 0.58 | -0.60 | -0.02 | -0.40 | +0.50 | 189 |
| 20261227/23 | 12 | 6 | 0.59 | -2.34 | -1.75 | -2.12 | -2.00 | 185 |
| 20261228/00 | 11 | 21 | 1.67 | -0.02 | 1.65 | 0.44 | -0.16 | 183 |
| 20261228/01 | 11 | 4 | 2.62 | 5.25 | 7.87 | 6.31 | +1.25 | 182 |
| 20261228/02 | 11 | 2 | 0.32 | 0.57 | 0.89 | 0.68 | -2.00 | 149 |
| 20261228/08 | 10 | 26 | 5.80 | 1.03 | 6.83 | 3.10 | -1.14 | 203 |
| 20261228/09 | 11 | 10 | 3.67 | -7.53 | -3.87 | -6.44 | +0.04 | 116 |
| 20261228/10 | 12 | 8 | 3.78 | 9.82 | 13.59 | 10.96 | +1.98 | 149 |
| 20261228/11 | 13 | 13 | 7.20 | -3.15 | 4.04 | -0.80 | -0.24 | 222 |
| 20261228/12 | 11 | 7 | 4.62 | 0.86 | 5.48 | 2.71 | -0.60 | 230 |
| 20261228/13 | 13 | 4 | 2.12 | 2.46 | 4.57 | 2.85 | -2.17 | 183 |
| 20261228/13 | 13 | 2 | 0.29 | -3.83 | -3.54 | -3.72 | +0.00 | 285 |
| 20261228/14 | 14 | 24 | 1.38 | 1.22 | 2.60 | 1.81 | -0.37 | 236 |
| 20261228/15 | 15 | 21 | 0.98 | 18.31 | 19.29 | 18.68 | -0.50 | 205 |
| 20261228/16 | 14 | 3 | 1.01 | -6.05 | -5.04 | -5.64 | +0.29 | 230 |
| 20261228/17 | 14 | 19 | 2.88 | -8.46 | -5.59 | -7.41 | -0.68 | 201 |
| 20261228/18 | 15 | 3 | 1.71 | 7.28 | 8.98 | 7.91 | -0.47 | 228 |
| 20261228/19 | 13 | 0 | 0.25 | -1.07 | -0.82 | -0.99 | +nan | 227 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 5.19 | -45.11 | -39.93 |
| McEntee's Republican nomination odds dip to 5% by March 31? | 14.69 | -28.58 | -13.89 |
| Cuban regime falls by June 30, 2027? | 6.92 | -19.06 | -12.14 |
| O/U 5.5 Rounds | 3.73 | -13.20 | -9.46 |
| Will PPI YoY be 5.2% or less in December? | 2.74 | -12.00 | -9.26 |
| McEntee's Republican nomination odds hit 12% by March 31? | 5.29 | -11.40 | -6.11 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 4.98 | -7.88 | -2.90 |
| Will India’s Unemployment Rate increase in December? | 2.76 | -5.50 | -2.74 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 28.99 | -6.06 | 22.94 |
| Will Trump veto the chip export bill? | 21.87 | 3.07 | 24.94 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 17.22 | 8.81 | 26.03 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 14.08 | 17.10 | 31.17 |
| Will Frank Ocean release a new song in 2026? | 2.43 | 33.77 | 36.20 |
| US strike on Cuba by December 31? | 27.26 | 15.84 | 43.10 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.92 | 38.48 | 54.40 |
| O/U 7.5 Rounds | 8.30 | 83.21 | 91.50 |