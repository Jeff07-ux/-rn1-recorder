# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 222 (191.0 h of data).
- **Reward:** $440.66 (pessimistic $182.86, optimistic $633.45).
- **Fill PnL** (marked to mid): $-185.33 on 1,179 fills, $24,585 traded.
- **Net:** $255.33, pessimistic $-2.47. That is about $32 per day (pessimistic $-0).
- **Hours with a positive net:** 139 of 222.

- **Open inventory now:** $168.20 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $249.23, pessimistic $-8.57. Inventory at liquidation $162.10 against $168.20 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +51.07% (pessimistic -0.49%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $58.48 (pessimistic $22.86, optimistic $90.97).
- **Fill PnL** (marked to mid): $2.15 on 114 fills, $2,389 traded.
- **Net:** $60.63, pessimistic $25.01. That is about $71 per day (pessimistic $29).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261228/18 | 13 | 3 | 3.09 | -2.16 | 0.93 | -0.96 | -6.62 | 125 |
| 20261228/19 | 13 | 0 | 0.38 | -2.09 | -1.71 | -1.93 | +nan | 123 |
| 20261228/19 | 13 | 7 | 4.10 | 2.75 | 6.86 | 4.49 | -1.25 | 234 |
| 20261228/20 | 12 | 3 | 2.87 | 0.99 | 3.86 | 2.27 | +0.28 | 210 |
| 20261228/21 | 13 | 4 | 2.29 | -1.56 | 0.73 | -0.54 | +1.39 | 199 |
| 20261228/22 | 13 | 9 | 3.96 | 0.01 | 3.97 | 1.67 | +0.71 | 284 |
| 20261228/23 | 12 | 20 | 3.24 | 19.01 | 22.25 | 20.29 | -1.08 | 263 |
| 20261229/00 | 12 | 5 | 1.72 | 0.27 | 1.98 | 0.91 | -0.50 | 270 |
| 20261229/00 | 12 | 2 | 0.56 | 0.53 | 1.09 | 0.74 | -1.11 | 244 |
| 20261229/01 | 11 | 4 | 1.85 | 1.18 | 3.04 | 1.90 | -0.83 | 169 |
| 20261229/02 | 12 | 6 | 2.03 | 3.72 | 5.76 | 4.54 | -0.73 | 177 |
| 20261229/03 | 13 | 2 | 1.39 | -1.88 | -0.49 | -1.35 | -0.19 | 170 |
| 20261229/04 | 14 | 9 | 11.50 | -1.10 | 10.41 | 3.39 | -0.28 | 204 |
| 20261229/05 | 13 | 6 | 4.91 | -17.81 | -12.90 | -15.91 | -0.50 | 300 |
| 20261229/05 | 13 | 0 | 0.11 | 0.00 | 0.11 | 0.04 | +nan | 300 |
| 20261229/06 | 13 | 7 | 1.52 | -2.24 | -0.72 | -1.69 | +0.26 | 248 |
| 20261229/07 | 12 | 8 | 2.80 | 2.19 | 4.99 | 3.19 | +0.05 | 93 |
| 20261229/08 | 14 | 0 | 2.45 | 0.19 | 2.64 | 1.06 | +nan | 94 |
| 20261229/09 | 14 | 2 | 1.17 | -2.37 | -1.20 | -1.96 | +0.83 | 117 |
| 20261229/10 | 14 | 1 | 1.99 | -0.23 | 1.76 | 0.58 | +0.50 | 161 |
| 20261229/11 | 14 | 1 | 1.14 | 0.27 | 1.42 | 0.58 | -1.00 | 174 |
| 20261229/18 | 12 | 7 | 0.74 | -1.59 | -0.85 | -1.36 | +0.99 | 168 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 26.32 | -47.29 | -20.97 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.55 | -23.00 | -18.45 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 13.73 | -27.38 | -13.65 |
| Cuban regime falls by June 30, 2027? | 4.47 | -15.97 | -11.50 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.86 | -13.00 | -11.14 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 14.66 | -22.87 | -8.21 |
| Will PPI YoY be 5.2% or less in December? | 1.65 | -9.50 | -7.85 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.42 | -13.49 | -7.08 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 14.13 | 5.06 | 19.19 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 6.72 | 12.56 | 19.27 |
| O/U 7.5 Rounds | 19.92 | 3.38 | 23.29 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.59 | 5.89 | 27.48 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 12.88 | 17.67 | 30.54 |
| Will Frank Ocean release a new song in 2026? | 1.91 | 36.66 | 38.57 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.55 | 28.69 | 48.25 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |