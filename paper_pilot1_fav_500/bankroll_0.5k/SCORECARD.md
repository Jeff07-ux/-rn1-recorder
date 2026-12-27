# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 176 (152.1 h of data).
- **Reward:** $343.77 (pessimistic $143.70, optimistic $485.75).
- **Fill PnL** (marked to mid): $-397.02 on 987 fills, $19,553 traded.
- **Net:** $-53.26, pessimistic $-253.33. That is about $-8 per day (pessimistic $-40).
- **Hours with a positive net:** 102 of 176.

- **Open inventory now:** $179.50 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-55.60, pessimistic $-255.67. Inventory at liquidation $177.16 against $179.50 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -10.65% (pessimistic -50.67%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $36.92 (pessimistic $15.73, optimistic $48.08).
- **Fill PnL** (marked to mid): $-59.06 on 257 fills, $4,435 traded.
- **Net:** $-22.14, pessimistic $-43.33. That is about $-25 per day (pessimistic $-49).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/00 | 10 | 5 | 1.58 | -7.41 | -5.83 | -6.96 | -2.85 | 207 |
| 20261226/01 | 9 | 44 | 4.02 | 6.01 | 10.03 | 7.67 | +0.24 | 121 |
| 20261226/02 | 10 | 23 | 3.32 | 0.27 | 3.59 | 1.69 | +0.33 | 173 |
| 20261226/03 | 10 | 6 | 2.26 | 2.78 | 5.05 | 3.73 | +0.20 | 149 |
| 20261226/04 | 11 | 0 | 0.56 | 1.08 | 1.64 | 1.29 | +nan | 150 |
| 20261226/04 | 12 | 1 | 1.94 | -11.82 | -9.88 | -11.06 | -3.00 | 161 |
| 20261226/05 | 12 | 12 | 3.03 | 2.49 | 5.52 | 3.73 | -0.20 | 114 |
| 20261226/06 | 12 | 6 | 2.58 | 7.40 | 9.98 | 8.46 | +0.53 | 200 |
| 20261226/07 | 11 | 21 | 3.12 | -0.04 | 3.09 | 1.19 | -0.04 | 169 |
| 20261226/08 | 12 | 4 | 2.09 | -7.93 | -5.84 | -7.09 | -3.27 | 237 |
| 20261226/09 | 9 | 8 | 1.45 | -0.92 | 0.53 | -0.41 | -0.35 | 174 |
| 20261226/09 | 10 | 1 | 0.38 | 0.75 | 1.12 | 0.90 | +1.50 | 171 |
| 20261226/10 | 9 | 0 | 0.84 | -1.58 | -0.74 | -1.26 | +nan | 95 |
| 20261226/11 | 12 | 2 | 1.05 | 0.15 | 1.20 | 0.55 | +1.11 | 154 |
| 20261226/12 | 11 | 1 | 1.08 | -43.28 | -42.20 | -42.87 | -16.50 | 274 |
| 20261226/13 | 10 | 13 | 1.50 | 4.38 | 5.88 | 4.97 | -5.42 | 133 |
| 20261226/14 | 11 | 9 | 3.29 | 6.84 | 10.13 | 8.39 | +0.85 | 78 |
| 20261226/15 | 12 | 0 | 0.13 | 0.00 | 0.13 | 0.05 | +nan | 78 |
| 20261226/15 | 12 | 8 | 1.18 | 2.09 | 3.27 | 2.60 | -1.31 | 104 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.13 | -51.92 | -35.78 |
| Will the Houthis successfully target shipping by December 31, 2026? | 7.88 | -39.43 | -31.56 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 11.87 | -34.91 | -23.04 |
| US strike on Cuba by December 31? | 7.38 | -27.14 | -19.75 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 16.33 | -29.31 | -12.98 |
| Will Trump veto the chip export bill? | 22.59 | -35.09 | -12.50 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 21.37 | -31.39 | -10.02 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.08 | -13.00 | -9.92 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Israel x Iran ceasefire continues through January 31, 2027? | 0.56 | 4.81 | 5.37 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.92 | -1.83 | 11.09 |
| Will Spider-Man die in Avengers: Doomsday? | 5.04 | 7.81 | 12.85 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 10.31 | 2.61 | 12.92 |
| O/U 7.5 Rounds | 19.22 | -3.00 | 16.22 |
| Will Jake Paul win by decision? | 6.05 | 18.37 | 24.42 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.93 | 27.51 | 48.44 |