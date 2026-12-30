# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 177 (176.8 h of data).
- **Reward:** $175.56 (pessimistic $54.56, optimistic $198.04).
- **Fill PnL** (marked to mid): $-17.65 on 357 fills, $7,370 traded.
- **Net:** $157.91, pessimistic $36.90. That is about $21 per day (pessimistic $5).
- **Hours with a positive net:** 138 of 177.

- **Open inventory now:** $232.57 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $156.03, pessimistic $35.02. Inventory at liquidation $230.69 against $232.57 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +31.58% (pessimistic +7.38%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (23.0 h of data).
- **Reward:** $36.10 (pessimistic $10.54, optimistic $41.68).
- **Fill PnL** (marked to mid): $-2.26 on 38 fills, $971 traded.
- **Net:** $33.83, pessimistic $8.28. That is about $35 per day (pessimistic $9).
- **Hours with a positive net:** 20 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261228/15 | 7 | 4 | 0.25 | 0.69 | 0.94 | 0.78 | -0.07 | 154 |
| 20261228/16 | 8 | 0 | 0.62 | -0.01 | 0.61 | 0.21 | +nan | 154 |
| 20261228/17 | 9 | 1 | 1.36 | 3.66 | 5.01 | 4.15 | -1.70 | 64 |
| 20261228/18 | 11 | 6 | 2.52 | 1.44 | 3.96 | 2.42 | +0.75 | 118 |
| 20261228/19 | 10 | 5 | 3.67 | -2.02 | 1.65 | -0.50 | +0.24 | 108 |
| 20261228/20 | 9 | 0 | 0.92 | 0.39 | 1.31 | 0.77 | +nan | 108 |
| 20261228/21 | 9 | 0 | 0.97 | -0.51 | 0.46 | -0.14 | +nan | 104 |
| 20261228/22 | 8 | 3 | 1.28 | -0.16 | 1.12 | 0.30 | -0.45 | 77 |
| 20261228/23 | 9 | 0 | 1.66 | -0.83 | 0.83 | -0.47 | +nan | 69 |
| 20261229/00 | 10 | 0 | 1.21 | 0.38 | 1.60 | 0.92 | +nan | 69 |
| 20261229/01 | 10 | 1 | 1.53 | -1.59 | -0.05 | -1.12 | +0.00 | 73 |
| 20261229/02 | 10 | 2 | 1.43 | 0.66 | 2.09 | 1.06 | -0.00 | 163 |
| 20261229/03 | 9 | 8 | 9.77 | 2.63 | 12.40 | 5.69 | -1.00 | 191 |
| 20261229/04 | 11 | 19 | 5.58 | 1.75 | 7.33 | 3.90 | -0.66 | 89 |
| 20261229/05 | 8 | 0 | 0.40 | -0.37 | 0.03 | -0.24 | +nan | 89 |
| 20261229/06 | 8 | 2 | 2.83 | -1.93 | 0.90 | -1.24 | +0.35 | 110 |
| 20261229/07 | 9 | 2 | 1.50 | 0.24 | 1.75 | 0.89 | +0.85 | 206 |
| 20261229/08 | 8 | 0 | 1.51 | 0.52 | 2.04 | 1.11 | +nan | 207 |
| 20261229/09 | 8 | 0 | 0.41 | 1.00 | 1.42 | 1.10 | +nan | 208 |
| 20261229/10 | 9 | 0 | 1.43 | -0.44 | 0.99 | -0.21 | +nan | 208 |
| 20261229/11 | 8 | 0 | 0.46 | -0.07 | 0.39 | -0.02 | +nan | 208 |
| 20261229/18 | 7 | 0 | 0.24 | -0.53 | -0.29 | -0.46 | +nan | 207 |
| 20261229/19 | 7 | 0 | 0.73 | -0.14 | 0.59 | 0.11 | +nan | 174 |
| 20261229/20 | 8 | 0 | 1.25 | -0.06 | 1.19 | 0.53 | +nan | 174 |
| 20261229/21 | 8 | 0 | 0.05 | 0.11 | 0.16 | 0.12 | +nan | 174 |
| 20261229/22 | 8 | 0 | 0.58 | 0.18 | 0.75 | 0.31 | +nan | 174 |
| 20261229/23 | 8 | 0 | 0.03 | -0.03 | 0.00 | -0.02 | +nan | 174 |
| 20261230/00 | 7 | 0 | 0.32 | -0.06 | 0.26 | 0.04 | +nan | 174 |
| 20261230/01 | 7 | 0 | 0.41 | -0.18 | 0.23 | -0.14 | +nan | 118 |
| 20261230/02 | 7 | 1 | 2.26 | 0.62 | 2.88 | 0.90 | -1.00 | 208 |
| 20261230/03 | 7 | 0 | 0.36 | -2.22 | -1.86 | -2.12 | +nan | 206 |
| 20261230/04 | 7 | 0 | 2.13 | -2.29 | -0.16 | -2.14 | +nan | 203 |
| 20261230/05 | 7 | 3 | 0.63 | -0.07 | 0.55 | 0.17 | -1.80 | 233 |
| 20261230/06 | 6 | 0 | 0.25 | 0.00 | 0.25 | 0.07 | +nan | 233 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 4.22 | -21.27 | -17.04 |
| Will Artemis III launch by June 30, 2027? | 0.22 | -6.00 | -5.78 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 3.84 | -9.44 | -5.59 |
| US x Cuba effective ceasefire continues through December 30, 2026? | 8.77 | -12.60 | -3.83 |
| Pete Hegseth out as Secretary of Defense by January 31, 2027? | 0.62 | -3.50 | -2.88 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 0.90 | -3.40 | -2.50 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.76 | -3.00 | -2.24 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 0.04 | -1.66 | -1.62 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 4.76 | 0.70 | 5.46 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.38 | 0.49 | 5.87 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 8.62 | 0.00 | 8.62 |
| Miguel Díaz-Canel out as President of Cuba by December 31? | 4.59 | 4.45 | 9.04 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.69 | 0.54 | 12.23 |
| Cuba leader Miguel Diaz-Canel in US custody by December 31? | 4.51 | 12.34 | 16.85 |
| Will the U.S. invade Cuba in 2026? | 3.05 | 23.60 | 26.65 |
| US x Cuba effective ceasefire continues through December 29, 2026? | 14.77 | 17.87 | 32.65 |