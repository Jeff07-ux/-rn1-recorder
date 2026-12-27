# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 162 (140.0 h of data).
- **Reward:** $359.02 (pessimistic $146.03, optimistic $499.86).
- **Fill PnL** (marked to mid): $-342.32 on 829 fills, $15,865 traded.
- **Net:** $16.70, pessimistic $-196.30. That is about $3 per day (pessimistic $-34).
- **Hours with a positive net:** 90 of 162.

- **Open inventory now:** $193.61 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $4.84, pessimistic $-208.16. Inventory at liquidation $181.75 against $193.61 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +3.34% (pessimistic -39.26%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $51.77 (pessimistic $20.87, optimistic $64.43).
- **Fill PnL** (marked to mid): $-42.16 on 226 fills, $4,014 traded.
- **Net:** $9.61, pessimistic $-21.29. That is about $11 per day (pessimistic $-24).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/01 | 8 | 20 | 2.92 | -3.43 | -0.50 | -2.26 | -0.36 | 109 |
| 20261226/02 | 10 | 12 | 3.70 | -4.21 | -0.51 | -2.64 | -0.48 | 166 |
| 20261226/03 | 9 | 4 | 2.82 | 4.92 | 7.74 | 6.07 | +0.43 | 161 |
| 20261226/04 | 11 | 0 | 0.85 | 0.00 | 0.86 | 0.33 | +nan | 161 |
| 20261226/04 | 11 | 2 | 1.88 | -10.85 | -8.97 | -10.09 | -4.00 | 174 |
| 20261226/05 | 11 | 9 | 4.40 | 2.40 | 6.80 | 4.28 | -0.64 | 129 |
| 20261226/06 | 11 | 7 | 3.47 | 5.00 | 8.46 | 6.42 | +0.53 | 213 |
| 20261226/07 | 10 | 26 | 3.76 | 1.25 | 5.00 | 2.70 | -1.30 | 128 |
| 20261226/08 | 11 | 8 | 2.96 | -2.87 | 0.09 | -1.73 | -0.34 | 116 |
| 20261226/09 | 9 | 7 | 3.08 | 3.00 | 6.08 | 4.11 | -0.10 | 119 |
| 20261226/09 | 10 | 4 | 0.83 | 4.01 | 4.83 | 4.33 | +0.78 | 116 |
| 20261226/10 | 9 | 0 | 1.98 | 1.12 | 3.11 | 1.91 | +nan | 106 |
| 20261226/11 | 10 | 3 | 1.58 | 0.16 | 1.74 | 0.73 | +1.09 | 167 |
| 20261226/12 | 10 | 0 | 1.12 | -2.28 | -1.16 | -1.85 | +nan | 165 |
| 20261226/13 | 9 | 33 | 4.08 | 9.94 | 14.01 | 11.46 | -0.81 | 142 |
| 20261226/14 | 9 | 11 | 2.65 | 4.57 | 7.21 | 5.50 | +0.30 | 105 |
| 20261226/15 | 11 | 0 | 0.42 | 0.00 | 0.42 | 0.15 | +nan | 105 |
| 20261226/15 | 9 | 8 | 1.32 | 2.24 | 3.56 | 2.74 | -1.08 | 115 |
| 20261226/16 | 12 | 9 | 1.80 | 8.88 | 10.68 | 9.63 | -2.26 | 209 |
| 20261226/17 | 12 | 8 | 3.13 | 1.22 | 4.36 | 2.53 | -0.45 | 207 |
| 20261226/18 | 10 | 4 | 1.13 | -0.02 | 1.10 | 0.38 | -0.20 | 204 |
| 20261226/19 | 10 | 19 | 3.17 | 9.39 | 12.56 | 10.94 | +0.53 | 190 |
| 20261226/20 | 11 | 2 | 1.09 | -1.92 | -0.83 | -1.51 | +0.48 | 189 |
| 20261226/23 | 12 | 2 | 0.84 | -1.78 | -0.94 | -1.49 | -0.00 | 266 |
| 20261227/00 | 12 | 2 | 1.37 | -11.95 | -10.58 | -11.45 | -2.81 | 181 |
| 20261227/01 | 13 | 6 | 2.60 | 6.63 | 9.23 | 7.10 | -0.34 | 212 |
| 20261227/02 | 11 | 1 | 1.58 | 0.02 | 1.60 | 0.61 | +1.65 | 183 |
| 20261227/03 | 10 | 0 | 0.68 | 1.09 | 1.77 | 1.33 | +nan | 184 |
| 20261227/04 | 12 | 2 | 0.53 | -1.57 | -1.04 | -1.40 | +0.50 | 165 |
| 20261227/04 | 12 | 0 | 0.66 | -0.03 | 0.63 | 0.21 | +nan | 165 |
| 20261227/05 | 10 | 6 | 0.83 | -4.77 | -3.94 | -4.45 | -0.08 | 136 |
| 20261227/06 | 12 | 0 | 0.75 | 2.57 | 3.32 | 2.87 | +nan | 138 |
| 20261227/07 | 12 | 2 | 1.25 | -2.36 | -1.11 | -1.92 | -0.88 | 166 |
| 20261227/08 | 11 | 1 | 1.57 | -4.10 | -2.53 | -3.60 | +0.50 | 180 |
| 20261227/09 | 10 | 2 | 0.63 | -1.46 | -0.83 | -1.26 | -0.60 | 208 |
| 20261227/09 | 9 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 208 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 208 |
| 20261227/10 | 11 | 1 | 1.16 | 3.36 | 4.51 | 3.75 | +1.00 | 186 |
| 20261227/11 | 12 | 7 | 1.26 | 0.44 | 1.70 | 0.81 | +0.16 | 176 |
| 20261227/12 | 12 | 22 | 7.75 | 23.31 | 31.06 | 26.93 | +0.87 | 274 |
| 20261227/13 | 12 | 34 | 3.38 | -11.99 | -8.60 | -10.64 | +0.31 | 228 |
| 20261227/14 | 12 | 33 | 4.76 | 17.52 | 22.28 | 20.00 | -0.49 | 156 |
| 20261227/15 | 13 | 5 | 5.71 | 0.17 | 5.88 | 2.94 | +0.41 | 232 |
| 20261227/15 | 13 | 29 | 2.69 | -23.04 | -20.34 | -21.97 | -0.18 | 155 |
| 20261227/16 | 13 | 7 | 1.92 | -16.11 | -14.19 | -15.29 | -0.24 | 168 |
| 20261227/17 | 14 | 9 | 1.97 | -4.08 | -2.11 | -3.51 | -0.05 | 174 |
| 20261227/18 | 13 | 37 | 6.57 | -12.80 | -6.23 | -10.18 | +0.15 | 177 |
| 20261227/19 | 14 | 20 | 2.07 | -3.01 | -0.94 | -2.20 | -1.81 | 194 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 8.36 | -33.74 | -25.39 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.55 | -26.28 | -17.73 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.07 | 4.86 | 8.93 |
| Liu Guoliang purged by March 31, 2027? | 3.95 | 6.54 | 10.49 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 19.76 | -0.44 | 19.32 |
| O/U 7.5 Rounds | 18.30 | 3.38 | 21.68 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.19 | 12.50 | 31.68 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.05 | 25.57 | 40.62 |
| US strike on Cuba by December 31? | 23.97 | 17.54 | 41.51 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 58.34 | 4.06 | 62.40 |