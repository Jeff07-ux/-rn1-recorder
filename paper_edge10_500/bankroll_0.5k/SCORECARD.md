# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 133 (133.8 h of data).
- **Reward:** $116.36 (pessimistic $35.64, optimistic $125.47).
- **Fill PnL** (marked to mid): $-25.35 on 233 fills, $4,795 traded.
- **Net:** $91.00, pessimistic $10.29. That is about $16 per day (pessimistic $2).
- **Hours with a positive net:** 101 of 133.

- **Open inventory now:** $250.34 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $90.12, pessimistic $9.41. Inventory at liquidation $249.46 against $250.34 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +18.20% (pessimistic +2.06%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.2 h of data).
- **Reward:** $15.77 (pessimistic $3.55, optimistic $11.20).
- **Fill PnL** (marked to mid): $-1.02 on 38 fills, $637 traded.
- **Net:** $14.75, pessimistic $2.53. That is about $15 per day (pessimistic $3).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/22 | 4 | 8 | 0.79 | -18.80 | -18.01 | -18.58 | -0.78 | 207 |
| 20261225/23 | 4 | 2 | 0.16 | 0.92 | 1.07 | 0.95 | +0.85 | 184 |
| 20261226/00 | 4 | 6 | 2.35 | -8.47 | -6.12 | -7.74 | -1.86 | 353 |
| 20261226/01 | 4 | 10 | 1.26 | 2.93 | 4.19 | 3.45 | -2.48 | 219 |
| 20261226/02 | 5 | 0 | 4.76 | -0.58 | 4.18 | 1.62 | +nan | 219 |
| 20261226/03 | 5 | 3 | 1.25 | 0.38 | 1.63 | 1.04 | -0.94 | 196 |
| 20261226/04 | 7 | 4 | 0.76 | 0.07 | 0.83 | 0.31 | -0.25 | 286 |
| 20261226/05 | 7 | 7 | 0.32 | -1.05 | -0.73 | -0.90 | -0.41 | 195 |
| 20261226/06 | 8 | 1 | 2.39 | 2.68 | 5.07 | 3.30 | -0.10 | 191 |
| 20261226/07 | 7 | 1 | 0.53 | 2.40 | 2.93 | 2.60 | -2.20 | 188 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 4.22 | -21.27 | -17.04 |
| Will Artemis III launch by June 30, 2027? | 0.22 | -6.00 | -5.78 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 3.84 | -9.44 | -5.59 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.76 | -3.00 | -2.24 |
| Will the Houthis successfully target shipping by December 31, 2026? | 0.65 | -2.27 | -1.62 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 0.04 | -1.66 | -1.62 |
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 1.44 | -2.51 | -1.07 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.02 | -0.08 | -0.06 |
| Will the median home value in the US be less than $403,000 on December 31? | 4.21 | 0.00 | 4.21 |
| Will Take-Two report between 30 million and 33 million GTA VI units sold before  | 4.48 | 0.00 | 4.48 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 5.06 | 0.00 | 5.06 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 4.76 | 0.70 | 5.46 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.38 | 0.49 | 5.87 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 8.62 | 0.00 | 8.62 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.69 | 0.54 | 12.23 |
| Will the U.S. invade Cuba in 2026? | 0.70 | 21.22 | 21.92 |