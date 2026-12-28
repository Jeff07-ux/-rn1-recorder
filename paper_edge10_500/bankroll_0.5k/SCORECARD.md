# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 143 (143.8 h of data).
- **Reward:** $125.01 (pessimistic $38.60, optimistic $135.66).
- **Fill PnL** (marked to mid): $-18.42 on 300 fills, $6,266 traded.
- **Net:** $106.59, pessimistic $20.18. That is about $18 per day (pessimistic $3).
- **Hours with a positive net:** 108 of 143.

- **Open inventory now:** $257.51 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $105.89, pessimistic $19.48. Inventory at liquidation $256.81 against $257.51 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +21.32% (pessimistic +4.04%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $17.75 (pessimistic $5.26, optimistic $18.09).
- **Fill PnL** (marked to mid): $3.29 on 93 fills, $1,812 traded.
- **Net:** $21.03, pessimistic $8.54. That is about $21 per day (pessimistic $8).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/08 | 7 | 2 | 1.21 | 3.28 | 4.49 | 3.62 | +0.22 | 146 |
| 20261226/09 | 6 | 23 | 0.15 | 5.09 | 5.23 | 5.14 | -1.04 | 147 |
| 20261226/10 | 7 | 1 | 0.97 | 0.16 | 1.13 | 0.53 | +2.00 | 153 |
| 20261226/11 | 7 | 0 | 1.11 | -0.16 | 0.95 | 0.25 | +nan | 153 |
| 20261226/12 | 8 | 3 | 0.40 | -1.70 | -1.30 | -1.56 | -1.29 | 247 |
| 20261226/13 | 6 | 0 | 0.25 | 2.28 | 2.53 | 2.37 | +nan | 249 |
| 20261226/14 | 7 | 6 | 0.54 | 2.96 | 3.50 | 3.10 | +0.19 | 243 |
| 20261226/15 | 7 | 3 | 0.14 | 1.27 | 1.41 | 1.33 | +0.04 | 154 |
| 20261226/16 | 8 | 1 | 0.43 | 0.87 | 1.30 | 1.05 | -0.15 | 159 |
| 20261226/17 | 8 | 0 | 1.93 | -0.17 | 1.76 | 0.60 | +nan | 159 |
| 20261226/18 | 8 | 2 | 0.43 | 0.48 | 0.91 | 0.63 | +0.23 | 216 |
| 20261226/19 | 8 | 1 | 0.21 | 1.69 | 1.90 | 1.78 | +0.15 | 161 |
| 20261226/20 | 8 | 4 | 0.25 | 2.52 | 2.76 | 2.61 | +0.17 | 259 |
| 20261226/23 | 7 | 0 | 0.26 | 1.20 | 1.46 | 1.27 | +nan | 260 |
| 20261227/00 | 8 | 1 | 0.14 | 0.19 | 0.33 | 0.24 | +0.00 | 253 |
| 20261227/01 | 7 | 3 | 2.79 | 0.70 | 3.49 | 0.91 | -0.84 | 151 |
| 20261227/02 | 8 | 0 | 0.07 | -0.17 | -0.10 | -0.15 | +nan | 151 |
| 20261227/03 | 7 | 1 | 0.04 | 0.04 | 0.08 | 0.06 | -0.05 | 244 |
| 20261227/04 | 7 | 0 | 0.03 | 0.76 | 0.80 | 0.77 | +nan | 245 |
| 20261227/05 | 7 | 0 | 0.05 | -0.26 | -0.20 | -0.24 | +nan | 245 |
| 20261227/06 | 7 | 0 | 0.57 | 0.79 | 1.36 | 0.85 | +nan | 245 |
| 20261227/07 | 7 | 3 | 0.48 | 0.77 | 1.25 | 0.83 | +0.62 | 245 |
| 20261227/08 | 7 | 4 | 1.55 | 0.49 | 2.04 | 1.17 | +0.12 | 151 |
| 20261227/09 | 8 | 0 | 0.94 | -0.68 | 0.26 | -0.56 | +nan | 150 |
| 20261227/10 | 8 | 0 | 0.27 | -0.41 | -0.14 | -0.30 | +nan | 150 |
| 20261227/11 | 8 | 3 | 0.58 | -0.07 | 0.51 | 0.04 | -0.95 | 153 |
| 20261227/12 | 8 | 0 | 0.63 | 2.85 | 3.48 | 2.99 | +nan | 156 |
| 20261227/13 | 8 | 0 | 0.20 | -0.73 | -0.53 | -0.66 | +nan | 155 |
| 20261227/14 | 7 | 0 | 0.23 | -0.08 | 0.15 | 0.01 | +nan | 155 |
| 20261227/15 | 7 | 0 | 0.61 | -0.05 | 0.56 | 0.13 | +nan | 155 |
| 20261227/16 | 8 | 0 | 0.23 | 0.38 | 0.61 | 0.45 | +nan | 156 |
| 20261227/17 | 8 | 1 | 1.35 | -0.06 | 1.29 | 0.30 | +0.20 | 158 |
| 20261227/18 | 8 | 5 | 1.46 | -2.39 | -0.94 | -2.03 | -0.19 | 251 |
| 20261227/19 | 8 | 0 | 0.07 | -1.69 | -1.62 | -1.67 | +nan | 249 |
| 20261227/20 | 7 | 17 | 0.04 | -0.96 | -0.92 | -0.96 | -2.26 | 315 |
| 20261227/21 | 7 | 0 | 0.72 | -0.50 | 0.22 | -0.42 | +nan | 315 |
| 20261227/22 | 7 | 0 | 1.24 | -1.08 | 0.15 | -0.67 | +nan | 249 |
| 20261227/23 | 8 | 0 | 1.47 | 1.15 | 2.62 | 1.42 | +nan | 250 |
| 20261228/00 | 8 | 3 | 1.42 | -3.17 | -1.75 | -2.95 | -0.33 | 157 |
| 20261228/01 | 9 | 2 | 1.40 | -0.44 | 0.96 | 0.17 | -0.05 | 250 |
| 20261228/02 | 7 | 0 | 0.21 | -2.90 | -2.69 | -2.84 | +nan | 244 |
| 20261228/08 | 8 | 22 | 2.45 | 1.56 | 4.02 | 2.53 | -1.06 | 248 |
| 20261228/09 | 8 | 10 | 0.61 | 1.19 | 1.80 | 1.35 | +0.17 | 323 |
| 20261228/10 | 8 | 6 | 0.05 | 5.15 | 5.19 | 5.16 | +0.09 | 412 |
| 20261228/11 | 7 | 6 | 0.89 | -5.16 | -4.26 | -4.80 | -0.48 | 264 |
| 20261228/12 | 8 | 3 | 1.01 | 6.74 | 7.75 | 7.10 | +0.12 | 368 |
| 20261228/13 | 7 | 1 | 0.36 | 2.13 | 2.49 | 2.27 | +1.00 | 357 |
| 20261228/14 | 7 | 14 | 0.25 | 1.83 | 2.07 | 1.91 | +0.38 | 258 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 4.22 | -21.27 | -17.04 |
| Will Artemis III launch by June 30, 2027? | 0.22 | -6.00 | -5.78 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 3.84 | -9.44 | -5.59 |
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 1.44 | -5.67 | -4.23 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 0.90 | -3.40 | -2.50 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.76 | -3.00 | -2.24 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 0.04 | -1.66 | -1.62 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.02 | -0.08 | -0.06 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 5.06 | 0.00 | 5.06 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 4.76 | 0.70 | 5.46 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.38 | 0.49 | 5.87 |
| Miguel Díaz-Canel out as President of Cuba by December 31? | 3.79 | 3.26 | 7.05 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 8.62 | 0.00 | 8.62 |
| Cuba leader Miguel Diaz-Canel in US custody by December 31? | 3.12 | 8.15 | 11.27 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.69 | 0.54 | 12.23 |
| Will the U.S. invade Cuba in 2026? | 0.87 | 26.11 | 26.98 |