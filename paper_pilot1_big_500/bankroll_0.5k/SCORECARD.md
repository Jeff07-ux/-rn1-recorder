# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 181 (156.2 h of data).
- **Reward:** $388.25 (pessimistic $156.36, optimistic $544.78).
- **Fill PnL** (marked to mid): $-363.93 on 902 fills, $17,760 traded.
- **Net:** $24.33, pessimistic $-207.57. That is about $4 per day (pessimistic $-32).
- **Hours with a positive net:** 103 of 181.

- **Open inventory now:** $134.68 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $19.54, pessimistic $-212.36. Inventory at liquidation $129.89 against $134.68 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +4.87% (pessimistic -41.51%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $51.96 (pessimistic $20.07, optimistic $72.66).
- **Fill PnL** (marked to mid): $-69.02 on 223 fills, $4,245 traded.
- **Net:** $-17.06, pessimistic $-48.96. That is about $-20 per day (pessimistic $-56).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/17 | 12 | 8 | 3.13 | 1.22 | 4.36 | 2.53 | -0.45 | 207 |
| 20261226/18 | 10 | 4 | 1.13 | -0.02 | 1.10 | 0.38 | -0.20 | 204 |
| 20261226/19 | 10 | 19 | 3.08 | 9.39 | 12.47 | 10.90 | +0.53 | 190 |
| 20261226/20 | 11 | 2 | 1.09 | -1.92 | -0.83 | -1.51 | +0.48 | 189 |
| 20261226/23 | 12 | 1 | 1.19 | -2.08 | -0.90 | -1.67 | -0.00 | 263 |
| 20261227/00 | 12 | 2 | 1.41 | -11.83 | -10.41 | -11.31 | -2.81 | 178 |
| 20261227/01 | 13 | 1 | 1.59 | 1.62 | 3.21 | 2.16 | -0.45 | 212 |
| 20261227/02 | 11 | 1 | 1.58 | 0.02 | 1.60 | 0.61 | +1.65 | 183 |
| 20261227/03 | 10 | 0 | 0.68 | 1.09 | 1.77 | 1.33 | +nan | 184 |
| 20261227/04 | 12 | 2 | 0.43 | -1.57 | -1.15 | -1.43 | +0.50 | 165 |
| 20261227/04 | 12 | 0 | 0.66 | -0.03 | 0.63 | 0.21 | +nan | 165 |
| 20261227/05 | 10 | 6 | 0.84 | -4.77 | -3.94 | -4.45 | -0.08 | 136 |
| 20261227/06 | 12 | 0 | 0.75 | 2.57 | 3.32 | 2.87 | +nan | 139 |
| 20261227/07 | 12 | 2 | 0.92 | -2.36 | -1.45 | -2.05 | -0.88 | 166 |
| 20261227/08 | 11 | 1 | 1.55 | -4.11 | -2.56 | -3.61 | +0.50 | 180 |
| 20261227/09 | 10 | 2 | 0.71 | -1.46 | -0.76 | -1.24 | -0.60 | 209 |
| 20261227/09 | 9 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 209 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 209 |
| 20261227/10 | 11 | 1 | 1.16 | 3.36 | 4.52 | 3.76 | +1.00 | 186 |
| 20261227/11 | 12 | 6 | 1.25 | 0.34 | 1.59 | 0.71 | +0.17 | 174 |
| 20261227/12 | 12 | 12 | 4.70 | 10.44 | 15.15 | 12.30 | -0.15 | 247 |
| 20261227/13 | 11 | 3 | 1.76 | 5.44 | 7.21 | 6.03 | -1.37 | 236 |
| 20261227/14 | 11 | 30 | 6.12 | 3.83 | 9.96 | 6.36 | +0.23 | 185 |
| 20261227/15 | 12 | 8 | 4.90 | 2.98 | 7.88 | 5.34 | +0.00 | 215 |
| 20261227/15 | 12 | 29 | 3.29 | -23.69 | -20.40 | -22.35 | -0.03 | 151 |
| 20261227/16 | 12 | 8 | 1.71 | -12.70 | -10.99 | -12.02 | -0.11 | 170 |
| 20261227/17 | 14 | 10 | 1.95 | -1.57 | 0.38 | -1.06 | +0.21 | 156 |
| 20261227/18 | 13 | 34 | 5.70 | -0.98 | 4.72 | 1.98 | +0.24 | 196 |
| 20261227/19 | 14 | 8 | 1.00 | -2.72 | -1.72 | -2.37 | +0.12 | 193 |
| 20261227/20 | 13 | 2 | 1.06 | 4.08 | 5.15 | 4.47 | +4.00 | 209 |
| 20261227/20 | 11 | 2 | 0.45 | 0.95 | 1.40 | 1.14 | +0.79 | 215 |
| 20261227/21 | 12 | 7 | 1.84 | 7.12 | 8.97 | 7.76 | +1.10 | 212 |
| 20261227/22 | 14 | 6 | 1.20 | 0.34 | 1.54 | 0.61 | +0.25 | 257 |
| 20261227/23 | 12 | 9 | 0.99 | 4.01 | 5.00 | 4.34 | -0.66 | 136 |
| 20261228/00 | 12 | 8 | 0.64 | -11.46 | -10.81 | -11.23 | -1.15 | 144 |
| 20261228/01 | 12 | 8 | 2.44 | 4.76 | 7.20 | 5.72 | +0.94 | 223 |
| 20261228/02 | 10 | 0 | 0.30 | -1.32 | -1.02 | -1.22 | +nan | 222 |
| 20261228/08 | 8 | 26 | 5.43 | -0.95 | 4.48 | 0.82 | -1.34 | 249 |
| 20261228/09 | 9 | 7 | 2.03 | -15.60 | -13.56 | -14.81 | -0.07 | 154 |
| 20261228/10 | 10 | 9 | 3.49 | 9.19 | 12.68 | 10.44 | +1.23 | 215 |
| 20261228/11 | 11 | 10 | 8.03 | -5.50 | 2.53 | -2.38 | -0.66 | 252 |
| 20261228/12 | 10 | 8 | 2.59 | 6.47 | 9.06 | 7.53 | +0.64 | 178 |
| 20261228/13 | 12 | 2 | 0.72 | -3.49 | -2.76 | -3.20 | -4.05 | 121 |
| 20261228/13 | 13 | 1 | 0.21 | -6.74 | -6.52 | -6.65 | -4.50 | 192 |
| 20261228/14 | 13 | 4 | 1.23 | -8.19 | -6.97 | -7.69 | +0.05 | 96 |
| 20261228/15 | 14 | 6 | 1.17 | -3.73 | -2.56 | -3.28 | +0.03 | 125 |
| 20261228/16 | 13 | 6 | 1.49 | -8.58 | -7.08 | -7.95 | -2.25 | 215 |
| 20261228/17 | 12 | 13 | 2.98 | 1.25 | 4.23 | 2.43 | -2.60 | 135 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.27 | -26.28 | -18.01 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 6.69 | -23.54 | -16.86 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 8.96 | 2.46 | 11.42 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 14.35 | 2.28 | 16.63 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 15.13 | 6.40 | 21.53 |
| O/U 7.5 Rounds | 18.28 | 3.38 | 21.66 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.15 | 3.92 | 24.08 |
| US strike on Cuba by December 31? | 23.11 | 12.06 | 35.16 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 17.17 | 32.42 | 49.59 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 60.84 | -9.50 | 51.35 |