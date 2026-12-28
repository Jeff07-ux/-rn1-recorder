# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 195 (168.3 h of data).
- **Reward:** $373.50 (pessimistic $155.34, optimistic $531.70).
- **Fill PnL** (marked to mid): $-406.82 on 1,133 fills, $22,299 traded.
- **Net:** $-33.32, pessimistic $-251.48. That is about $-5 per day (pessimistic $-36).
- **Hours with a positive net:** 115 of 195.

- **Open inventory now:** $235.64 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-38.55, pessimistic $-256.71. Inventory at liquidation $230.41 against $235.64 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -6.66% (pessimistic -50.30%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $45.22 (pessimistic $19.11, optimistic $64.49).
- **Fill PnL** (marked to mid): $-59.99 on 291 fills, $4,892 traded.
- **Net:** $-14.77, pessimistic $-40.87. That is about $-17 per day (pessimistic $-48).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/16 | 12 | 8 | 1.91 | -0.17 | 1.74 | 0.83 | -2.67 | 103 |
| 20261226/17 | 12 | 4 | 3.08 | 0.53 | 3.61 | 1.79 | -0.27 | 240 |
| 20261226/18 | 10 | 17 | 0.61 | -3.50 | -2.88 | -3.29 | -1.31 | 166 |
| 20261226/19 | 11 | 13 | 1.89 | 9.64 | 11.52 | 10.53 | +1.19 | 153 |
| 20261226/20 | 11 | 1 | 0.75 | 1.17 | 1.91 | 1.46 | +0.00 | 123 |
| 20261226/23 | 12 | 1 | 0.57 | -1.84 | -1.27 | -1.63 | -0.00 | 197 |
| 20261227/00 | 13 | 1 | 0.46 | -0.42 | 0.04 | -0.28 | +1.50 | 146 |
| 20261227/01 | 13 | 0 | 0.55 | 0.45 | 1.00 | 0.63 | +nan | 147 |
| 20261227/02 | 12 | 5 | 0.97 | 2.13 | 3.10 | 2.50 | +0.50 | 218 |
| 20261227/03 | 13 | 4 | 0.79 | -4.05 | -3.26 | -3.75 | -0.59 | 240 |
| 20261227/04 | 13 | 2 | 0.23 | -3.11 | -2.88 | -3.02 | +0.50 | 234 |
| 20261227/04 | 13 | 0 | 0.61 | -0.51 | 0.10 | -0.28 | +nan | 234 |
| 20261227/05 | 13 | 6 | 0.78 | -14.54 | -13.76 | -14.27 | -0.57 | 215 |
| 20261227/06 | 14 | 5 | 0.72 | 1.54 | 2.26 | 1.83 | -0.48 | 203 |
| 20261227/07 | 14 | 0 | 0.68 | 1.47 | 2.15 | 1.74 | +nan | 204 |
| 20261227/08 | 14 | 3 | 0.73 | -1.59 | -0.86 | -1.31 | +0.60 | 221 |
| 20261227/09 | 13 | 1 | 0.63 | -2.39 | -1.77 | -2.20 | -1.50 | 290 |
| 20261227/09 | 13 | 0 | 0.03 | -0.47 | -0.43 | -0.46 | +nan | 290 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 290 |
| 20261227/10 | 13 | 6 | 0.70 | 2.09 | 2.78 | 2.33 | +0.46 | 168 |
| 20261227/11 | 13 | 4 | 1.03 | -0.15 | 0.89 | 0.16 | +0.00 | 162 |
| 20261227/12 | 13 | 17 | 3.84 | 5.49 | 9.33 | 7.10 | +0.57 | 128 |
| 20261227/13 | 12 | 21 | 3.91 | -24.23 | -20.32 | -22.71 | +0.17 | 221 |
| 20261227/14 | 13 | 36 | 4.19 | 31.27 | 35.46 | 33.02 | -0.35 | 173 |
| 20261227/15 | 13 | 12 | 4.86 | 5.86 | 10.72 | 8.12 | +0.49 | 158 |
| 20261227/15 | 13 | 34 | 3.07 | -17.74 | -14.67 | -16.45 | +0.67 | 143 |
| 20261227/16 | 12 | 37 | 4.24 | -8.60 | -4.36 | -6.17 | +0.25 | 176 |
| 20261227/17 | 13 | 13 | 0.80 | 10.56 | 11.36 | 10.84 | -0.86 | 155 |
| 20261227/18 | 12 | 49 | 2.51 | -40.26 | -37.76 | -39.05 | +0.19 | 180 |
| 20261227/19 | 11 | 0 | 0.53 | 0.00 | 0.53 | 0.19 | +nan | 180 |
| 20261227/20 | 13 | 9 | 1.88 | 0.18 | 2.06 | 0.89 | -1.83 | 196 |
| 20261227/20 | 12 | 2 | 0.64 | 0.81 | 1.44 | 1.07 | +0.79 | 196 |
| 20261227/21 | 12 | 5 | 0.58 | 2.38 | 2.96 | 2.58 | +1.17 | 197 |
| 20261227/22 | 13 | 8 | 0.59 | 0.63 | 1.22 | 0.78 | -0.44 | 235 |
| 20261227/23 | 12 | 6 | 0.79 | 0.40 | 1.19 | 0.72 | -0.11 | 142 |
| 20261228/00 | 12 | 12 | 0.76 | -9.81 | -9.05 | -9.55 | -0.22 | 217 |
| 20261228/01 | 11 | 6 | 2.24 | 12.92 | 15.16 | 13.95 | +1.50 | 233 |
| 20261228/02 | 11 | 0 | 0.12 | -2.44 | -2.32 | -2.39 | +nan | 230 |
| 20261228/08 | 10 | 1 | 0.33 | 1.36 | 1.69 | 1.46 | +0.50 | 207 |
| 20261228/09 | 9 | 8 | 2.41 | -6.77 | -4.36 | -5.82 | +0.25 | 138 |
| 20261228/10 | 11 | 9 | 2.29 | 13.35 | 15.64 | 14.18 | +0.79 | 143 |
| 20261228/11 | 12 | 9 | 8.21 | -1.44 | 6.76 | 1.74 | -0.44 | 213 |
| 20261228/12 | 11 | 2 | 4.41 | 3.20 | 7.62 | 4.97 | +0.69 | 213 |
| 20261228/13 | 12 | 2 | 0.32 | 0.83 | 1.15 | 0.93 | +0.50 | 217 |
| 20261228/13 | 13 | 1 | 0.13 | -7.43 | -7.30 | -7.39 | -4.50 | 288 |
| 20261228/14 | 13 | 45 | 1.26 | -17.04 | -15.78 | -16.48 | -0.49 | 251 |
| 20261228/15 | 14 | 15 | 1.02 | 2.56 | 3.58 | 2.95 | -0.15 | 223 |
| 20261228/16 | 14 | 6 | 1.24 | -3.51 | -2.27 | -2.94 | -0.33 | 236 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.13 | -51.92 | -35.78 |
| Will the Houthis successfully target shipping by December 31, 2026? | 7.88 | -39.43 | -31.56 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 11.87 | -34.91 | -23.04 |
| US strike on Cuba by December 31? | 7.38 | -27.14 | -19.75 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 16.33 | -29.31 | -12.98 |
| Will Trump veto the chip export bill? | 22.59 | -35.09 | -12.50 |
| Israel x Iran ceasefire continues through January 31, 2027? | 0.91 | -11.44 | -10.53 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 21.37 | -31.39 | -10.02 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.92 | -1.83 | 11.09 |
| Will Magnus Carlsen win the 2026 FIDE World Rapid Open Championship? | 0.29 | 11.27 | 11.57 |
| Will Spider-Man die in Avengers: Doomsday? | 5.04 | 7.81 | 12.85 |
| O/U 7.5 Rounds | 19.22 | -3.00 | 16.22 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 12.55 | 6.22 | 18.77 |
| Will Jake Paul win by decision? | 6.05 | 18.37 | 24.42 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.34 | 10.03 | 25.36 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.41 | 24.33 | 45.74 |