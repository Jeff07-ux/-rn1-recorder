# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 200 (172.4 h of data).
- **Reward:** $384.82 (pessimistic $161.01, optimistic $546.47).
- **Fill PnL** (marked to mid): $-183.41 on 1,073 fills, $22,402 traded.
- **Net:** $201.41, pessimistic $-22.40. That is about $28 per day (pessimistic $-3).
- **Hours with a positive net:** 123 of 200.

- **Open inventory now:** $154.23 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $198.03, pessimistic $-25.78. Inventory at liquidation $150.85 against $154.23 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +40.28% (pessimistic -4.48%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $36.63 (pessimistic $14.60, optimistic $50.48).
- **Fill PnL** (marked to mid): $-1.26 on 222 fills, $4,197 traded.
- **Net:** $35.37, pessimistic $13.34. That is about $41 per day (pessimistic $15).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/17 | 12 | 2 | 3.39 | -0.09 | 3.30 | 1.38 | -0.73 | 161 |
| 20261226/18 | 8 | 11 | 1.56 | -1.33 | 0.23 | -0.73 | -0.01 | 103 |
| 20261226/19 | 8 | 14 | 2.38 | 8.84 | 11.21 | 9.90 | +0.99 | 109 |
| 20261226/20 | 10 | 1 | 0.90 | -1.09 | -0.19 | -0.75 | +0.00 | 110 |
| 20261226/23 | 11 | 11 | 1.17 | -1.12 | 0.06 | -0.66 | +0.33 | 185 |
| 20261227/00 | 11 | 2 | 1.19 | -2.47 | -1.28 | -2.04 | +1.27 | 119 |
| 20261227/01 | 11 | 1 | 0.92 | 0.51 | 1.43 | 0.83 | +0.50 | 124 |
| 20261227/02 | 11 | 2 | 0.95 | 2.87 | 3.82 | 3.23 | +0.78 | 180 |
| 20261227/03 | 11 | 3 | 0.94 | -2.68 | -1.74 | -2.33 | +0.52 | 142 |
| 20261227/04 | 12 | 3 | 0.47 | -6.52 | -6.05 | -6.36 | -0.28 | 151 |
| 20261227/04 | 13 | 1 | 0.44 | 0.08 | 0.52 | 0.24 | +0.50 | 147 |
| 20261227/05 | 11 | 1 | 0.69 | 2.74 | 3.43 | 3.01 | +1.00 | 169 |
| 20261227/06 | 12 | 0 | 0.81 | -5.45 | -4.63 | -5.12 | +nan | 164 |
| 20261227/07 | 12 | 2 | 1.50 | 1.87 | 3.37 | 2.43 | -0.88 | 190 |
| 20261227/08 | 11 | 1 | 1.56 | -2.41 | -0.85 | -1.90 | +0.50 | 206 |
| 20261227/09 | 9 | 0 | 0.64 | -2.95 | -2.31 | -2.73 | +nan | 203 |
| 20261227/09 | 9 | 0 | 0.03 | 0.00 | 0.03 | 0.01 | +nan | 203 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 203 |
| 20261227/10 | 11 | 9 | 1.05 | 3.59 | 4.64 | 3.97 | +0.18 | 174 |
| 20261227/11 | 12 | 4 | 0.98 | 1.49 | 2.47 | 1.79 | -0.61 | 177 |
| 20261227/12 | 12 | 7 | 3.89 | 1.08 | 4.97 | 2.71 | -0.13 | 251 |
| 20261227/13 | 11 | 33 | 3.25 | 4.48 | 7.73 | 5.74 | +0.25 | 202 |
| 20261227/14 | 11 | 17 | 4.74 | 13.36 | 18.10 | 15.41 | +0.36 | 244 |
| 20261227/15 | 11 | 11 | 2.14 | 2.40 | 4.54 | 3.42 | -0.45 | 215 |
| 20261227/15 | 12 | 29 | 2.07 | -11.67 | -9.60 | -10.85 | +0.33 | 118 |
| 20261227/16 | 12 | 25 | 2.69 | -6.16 | -3.47 | -5.01 | +0.64 | 137 |
| 20261227/17 | 13 | 19 | 5.85 | 9.00 | 14.85 | 12.20 | -0.59 | 130 |
| 20261227/18 | 12 | 19 | 1.75 | -3.53 | -1.79 | -2.94 | -0.17 | 140 |
| 20261227/19 | 11 | 10 | 1.22 | 2.29 | 3.51 | 2.76 | -0.69 | 150 |
| 20261227/20 | 13 | 5 | 1.16 | 3.38 | 4.54 | 3.78 | -2.40 | 154 |
| 20261227/20 | 12 | 2 | 0.53 | 1.78 | 2.30 | 1.99 | +0.79 | 151 |
| 20261227/21 | 13 | 4 | 0.58 | 4.94 | 5.53 | 5.14 | +1.19 | 155 |
| 20261227/22 | 13 | 4 | 1.09 | -5.45 | -4.36 | -5.21 | -1.89 | 120 |
| 20261227/23 | 12 | 10 | 0.85 | 8.83 | 9.68 | 9.09 | -0.78 | 157 |
| 20261228/00 | 12 | 25 | 1.17 | -13.41 | -12.24 | -13.01 | -0.46 | 132 |
| 20261228/01 | 12 | 12 | 3.89 | 7.29 | 11.18 | 8.83 | +0.98 | 216 |
| 20261228/02 | 11 | 0 | 0.51 | -1.55 | -1.04 | -1.37 | +nan | 214 |
| 20261228/08 | 9 | 0 | 1.18 | 10.30 | 11.48 | 10.72 | +nan | 224 |
| 20261228/09 | 10 | 16 | 2.29 | -3.71 | -1.43 | -2.88 | +0.40 | 166 |
| 20261228/10 | 11 | 2 | 2.22 | -2.49 | -0.27 | -1.67 | -0.34 | 160 |
| 20261228/11 | 11 | 2 | 1.39 | 0.62 | 2.01 | 1.08 | +0.50 | 218 |
| 20261228/12 | 10 | 4 | 1.20 | -3.53 | -2.33 | -3.04 | +0.09 | 237 |
| 20261228/13 | 11 | 4 | 0.61 | -2.19 | -1.58 | -1.94 | -3.06 | 176 |
| 20261228/13 | 11 | 1 | 0.20 | 5.86 | 6.05 | 5.93 | -4.50 | 160 |
| 20261228/14 | 12 | 12 | 0.80 | -8.39 | -7.59 | -8.07 | -2.58 | 123 |
| 20261228/15 | 13 | 9 | 0.74 | 2.47 | 3.21 | 2.74 | +0.43 | 131 |
| 20261228/16 | 13 | 2 | 0.60 | 1.91 | 2.50 | 2.14 | +1.22 | 124 |
| 20261228/17 | 13 | 6 | 2.05 | 2.16 | 4.21 | 2.93 | +0.08 | 154 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 26.32 | -47.29 | -20.97 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.55 | -23.00 | -18.45 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 13.73 | -27.38 | -13.65 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.86 | -13.00 | -11.14 |
| Cuban regime falls by June 30, 2027? | 4.04 | -14.73 | -10.69 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 14.66 | -22.87 | -8.21 |
| Will PPI YoY be 5.2% or less in December? | 1.65 | -9.50 | -7.85 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.42 | -13.49 | -7.08 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 22.48 | -5.91 | 16.57 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 14.13 | 5.06 | 19.19 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 6.72 | 12.56 | 19.27 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 10.85 | 10.79 | 21.63 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.21 | 2.15 | 22.36 |
| O/U 7.5 Rounds | 19.92 | 3.38 | 23.29 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.55 | 28.69 | 48.25 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |