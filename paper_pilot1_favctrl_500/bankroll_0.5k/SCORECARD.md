# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 189 (163.3 h of data).
- **Reward:** $400.32 (pessimistic $162.22, optimistic $558.61).
- **Fill PnL** (marked to mid): $-372.22 on 1,054 fills, $20,823 traded.
- **Net:** $28.10, pessimistic $-210.00. That is about $4 per day (pessimistic $-31).
- **Hours with a positive net:** 102 of 189.

- **Open inventory now:** $208.96 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $24.72, pessimistic $-213.38. Inventory at liquidation $205.58 against $208.96 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +5.62% (pessimistic -42.00%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $62.24 (pessimistic $24.74, optimistic $77.56).
- **Fill PnL** (marked to mid): $5.84 on 325 fills, $6,148 traded.
- **Net:** $68.08, pessimistic $30.58. That is about $77 per day (pessimistic $35).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/11 | 10 | 3 | 1.58 | 0.15 | 1.74 | 0.73 | +1.09 | 167 |
| 20261226/12 | 10 | 0 | 1.12 | -2.28 | -1.16 | -1.85 | +nan | 165 |
| 20261226/13 | 9 | 33 | 4.08 | 9.94 | 14.02 | 11.47 | -0.81 | 142 |
| 20261226/14 | 9 | 11 | 2.65 | 4.61 | 7.25 | 5.54 | +0.30 | 106 |
| 20261226/15 | 11 | 0 | 0.42 | 0.00 | 0.42 | 0.15 | +nan | 106 |
| 20261226/15 | 9 | 8 | 1.32 | 2.24 | 3.57 | 2.74 | -1.08 | 116 |
| 20261226/16 | 12 | 9 | 1.80 | 8.88 | 10.68 | 9.64 | -2.26 | 209 |
| 20261226/17 | 12 | 8 | 3.13 | 1.20 | 4.33 | 2.50 | -0.45 | 207 |
| 20261226/18 | 10 | 4 | 1.13 | -0.01 | 1.12 | 0.39 | -0.20 | 204 |
| 20261226/19 | 10 | 19 | 3.17 | 9.38 | 12.55 | 10.94 | +0.53 | 190 |
| 20261226/20 | 11 | 2 | 1.09 | -1.92 | -0.82 | -1.51 | +0.47 | 189 |
| 20261226/23 | 12 | 2 | 0.84 | -1.78 | -0.93 | -1.49 | -0.00 | 267 |
| 20261227/00 | 12 | 2 | 1.37 | -11.97 | -10.60 | -11.47 | -2.81 | 182 |
| 20261227/01 | 13 | 6 | 2.60 | 6.62 | 9.22 | 7.09 | -0.34 | 213 |
| 20261227/02 | 11 | 1 | 1.58 | 0.01 | 1.59 | 0.60 | +1.65 | 183 |
| 20261227/03 | 10 | 0 | 0.68 | 1.05 | 1.73 | 1.30 | +nan | 184 |
| 20261227/04 | 12 | 2 | 0.53 | -1.57 | -1.04 | -1.40 | +0.50 | 164 |
| 20261227/04 | 12 | 0 | 0.66 | -0.02 | 0.64 | 0.22 | +nan | 164 |
| 20261227/05 | 10 | 6 | 0.84 | -4.78 | -3.94 | -4.45 | -0.08 | 136 |
| 20261227/06 | 12 | 0 | 0.75 | 2.51 | 3.26 | 2.81 | +nan | 139 |
| 20261227/07 | 12 | 2 | 1.25 | -2.36 | -1.11 | -1.92 | -0.88 | 167 |
| 20261227/08 | 11 | 1 | 1.58 | -4.13 | -2.55 | -3.63 | +0.50 | 181 |
| 20261227/09 | 10 | 2 | 0.63 | -1.54 | -0.90 | -1.34 | -0.60 | 210 |
| 20261227/09 | 9 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 210 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 210 |
| 20261227/10 | 11 | 1 | 1.16 | 3.46 | 4.61 | 3.85 | +1.00 | 186 |
| 20261227/11 | 12 | 7 | 1.26 | 0.41 | 1.67 | 0.78 | +0.16 | 177 |
| 20261227/12 | 12 | 22 | 7.95 | 23.34 | 31.29 | 27.04 | +0.87 | 274 |
| 20261227/13 | 12 | 34 | 3.38 | -11.95 | -8.57 | -10.61 | +0.31 | 228 |
| 20261227/14 | 12 | 33 | 4.76 | 17.51 | 22.27 | 19.99 | -0.49 | 157 |
| 20261227/15 | 13 | 5 | 5.77 | 0.15 | 5.92 | 2.94 | +0.41 | 233 |
| 20261227/15 | 13 | 29 | 2.69 | -23.04 | -20.34 | -21.97 | -0.18 | 156 |
| 20261227/16 | 13 | 7 | 1.55 | -16.06 | -14.51 | -15.40 | -0.24 | 170 |
| 20261227/17 | 14 | 9 | 1.97 | -3.99 | -2.02 | -3.42 | -0.05 | 175 |
| 20261227/18 | 13 | 37 | 6.55 | -12.76 | -6.21 | -10.14 | +0.15 | 178 |
| 20261227/19 | 14 | 20 | 2.07 | -3.01 | -0.94 | -2.21 | -1.81 | 195 |
| 20261227/20 | 14 | 14 | 2.63 | 15.76 | 18.39 | 16.78 | -2.00 | 215 |
| 20261227/20 | 12 | 1 | 0.46 | 3.24 | 3.70 | 3.42 | +0.50 | 220 |
| 20261227/21 | 14 | 4 | 1.57 | 1.80 | 3.37 | 2.35 | +1.19 | 204 |
| 20261227/22 | 15 | 3 | 1.61 | -3.21 | -1.60 | -2.79 | -1.87 | 222 |
| 20261227/23 | 13 | 17 | 1.68 | 12.82 | 14.50 | 13.42 | -0.72 | 215 |
| 20261228/00 | 13 | 24 | 1.93 | -15.22 | -13.30 | -14.62 | -0.66 | 125 |
| 20261228/01 | 13 | 9 | 1.98 | 6.76 | 8.74 | 7.49 | +1.11 | 177 |
| 20261228/02 | 13 | 1 | 0.29 | 0.43 | 0.71 | 0.53 | +2.00 | 174 |
| 20261228/08 | 10 | 23 | 4.71 | 11.41 | 16.12 | 12.92 | -1.32 | 225 |
| 20261228/09 | 11 | 7 | 1.69 | -0.96 | 0.73 | -0.36 | +0.09 | 114 |
| 20261228/10 | 11 | 7 | 1.99 | 1.30 | 3.28 | 2.00 | +1.51 | 233 |
| 20261228/11 | 12 | 11 | 2.58 | -2.33 | 0.26 | -1.40 | -0.09 | 209 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 13.77 | -54.41 | -40.64 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.20 | -40.48 | -33.28 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.55 | -26.28 | -17.73 |
| Will Trump veto the chip export bill? | 11.23 | -25.36 | -14.13 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 11.87 | 0.66 | 12.53 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.60 | -0.47 | 19.13 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 19.83 | -0.44 | 19.40 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 3.07 | 17.07 | 20.14 |
| O/U 7.5 Rounds | 18.30 | 3.38 | 21.68 |
| US strike on Cuba by December 31? | 26.46 | 16.69 | 43.15 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.77 | 39.50 | 58.27 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 58.51 | 4.02 | 62.53 |