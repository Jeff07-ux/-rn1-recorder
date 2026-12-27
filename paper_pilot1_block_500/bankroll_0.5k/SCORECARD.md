# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 180 (155.2 h of data).
- **Reward:** $360.55 (pessimistic $152.17, optimistic $510.70).
- **Fill PnL** (marked to mid): $-194.52 on 943 fills, $19,521 traded.
- **Net:** $166.03, pessimistic $-42.34. That is about $26 per day (pessimistic $-7).
- **Hours with a positive net:** 111 of 180.

- **Open inventory now:** $140.16 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $161.21, pessimistic $-47.16. Inventory at liquidation $135.34 against $140.16 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +33.21% (pessimistic -8.47%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $39.74 (pessimistic $16.55, optimistic $52.56).
- **Fill PnL** (marked to mid): $-1.50 on 200 fills, $3,294 traded.
- **Net:** $38.24, pessimistic $15.05. That is about $44 per day (pessimistic $17).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/00 | 10 | 2 | 0.73 | -0.41 | 0.32 | -0.12 | -1.56 | 155 |
| 20261226/01 | 9 | 2 | 1.49 | -2.77 | -1.29 | -2.25 | -1.75 | 167 |
| 20261226/02 | 9 | 6 | 4.65 | -6.14 | -1.49 | -4.09 | -0.62 | 246 |
| 20261226/03 | 9 | 11 | 3.11 | -11.52 | -8.41 | -10.25 | -1.27 | 230 |
| 20261226/04 | 9 | 4 | 1.12 | 0.39 | 1.51 | 0.74 | -5.01 | 198 |
| 20261226/04 | 10 | 6 | 1.84 | -17.47 | -15.63 | -16.73 | -3.83 | 210 |
| 20261226/05 | 9 | 13 | 3.93 | 3.48 | 7.41 | 5.11 | +0.27 | 173 |
| 20261226/06 | 10 | 11 | 4.15 | 3.08 | 7.23 | 4.73 | +0.18 | 221 |
| 20261226/07 | 9 | 23 | 3.39 | -1.49 | 1.90 | -0.24 | -0.81 | 132 |
| 20261226/08 | 10 | 4 | 3.25 | 0.23 | 3.48 | 1.68 | -2.98 | 117 |
| 20261226/09 | 8 | 4 | 1.17 | -0.61 | 0.56 | -0.17 | -0.19 | 123 |
| 20261226/09 | 10 | 4 | 0.70 | 4.15 | 4.85 | 4.40 | +0.78 | 120 |
| 20261226/10 | 9 | 1 | 1.22 | 0.13 | 1.35 | 0.56 | -1.00 | 115 |
| 20261226/11 | 9 | 3 | 1.24 | -0.57 | 0.67 | -0.11 | +1.09 | 175 |
| 20261226/12 | 9 | 0 | 2.21 | -1.21 | 1.00 | -0.20 | +nan | 174 |
| 20261226/13 | 8 | 3 | 1.13 | 1.57 | 2.70 | 2.04 | +0.99 | 96 |
| 20261226/14 | 10 | 10 | 1.85 | 4.75 | 6.60 | 5.43 | +0.32 | 83 |
| 20261226/15 | 11 | 0 | 0.42 | -0.06 | 0.36 | 0.10 | +nan | 83 |
| 20261226/15 | 9 | 7 | 1.47 | 0.37 | 1.84 | 1.01 | -2.01 | 128 |
| 20261226/16 | 11 | 11 | 2.41 | 6.58 | 8.99 | 7.69 | -0.94 | 97 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 26.32 | -47.29 | -20.97 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.55 | -23.00 | -18.45 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 13.73 | -27.38 | -13.65 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.86 | -13.00 | -11.14 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 14.66 | -22.87 | -8.21 |
| Will PPI YoY be 5.2% or less in December? | 1.65 | -9.50 | -7.85 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.42 | -13.49 | -7.08 |
| Will Paul win by KO/TKO/DQ? | 6.45 | -13.51 | -7.06 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.39 | 3.34 | 5.73 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 14.13 | 5.06 | 19.19 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 6.71 | 12.86 | 19.56 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 20.90 | -0.53 | 20.38 |
| O/U 7.5 Rounds | 19.92 | 3.38 | 23.29 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.27 | 6.80 | 26.07 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.99 | 14.86 | 30.85 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |