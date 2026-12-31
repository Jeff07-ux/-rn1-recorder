# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 201 (199.1 h of data).
- **Reward:** $206.40 (pessimistic $61.76, optimistic $225.70).
- **Fill PnL** (marked to mid): $-32.29 on 442 fills, $9,386 traded.
- **Net:** $174.12, pessimistic $29.48. That is about $21 per day (pessimistic $4).
- **Hours with a positive net:** 151 of 201.

- **Open inventory now:** $145.01 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $172.42, pessimistic $27.78. Inventory at liquidation $143.31 against $145.01 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +34.82% (pessimistic +5.90%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (22.3 h of data).
- **Reward:** $30.84 (pessimistic $7.21, optimistic $27.66).
- **Fill PnL** (marked to mid): $-14.63 on 85 fills, $2,016 traded.
- **Net:** $16.21, pessimistic $-7.43. That is about $17 per day (pessimistic $-8).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261230/07 | 6 | 0 | 0.08 | -1.46 | -1.39 | -1.45 | +nan | 119 |
| 20261230/08 | 7 | 1 | 2.57 | -0.48 | 2.09 | 0.58 | +0.65 | 210 |
| 20261230/09 | 6 | 0 | 0.30 | -0.51 | -0.21 | -0.42 | +nan | 210 |
| 20261230/10 | 7 | 0 | 0.20 | 0.25 | 0.45 | 0.28 | +nan | 210 |
| 20261230/11 | 7 | 2 | 0.71 | -8.28 | -7.57 | -8.12 | -2.25 | 292 |
| 20261230/12 | 7 | 5 | 0.58 | 1.24 | 1.81 | 1.38 | -0.47 | 317 |
| 20261230/13 | 7 | 0 | 0.17 | -0.91 | -0.75 | -0.84 | +nan | 316 |
| 20261230/14 | 7 | 0 | 0.93 | -1.65 | -0.71 | -1.36 | +nan | 314 |
| 20261230/15 | 7 | 4 | 1.40 | 3.54 | 4.94 | 3.76 | +0.77 | 340 |
| 20261230/16 | 7 | 3 | 0.41 | 2.59 | 3.01 | 2.65 | -0.11 | 118 |
| 20261230/17 | 8 | 8 | 3.99 | -1.64 | 2.35 | -1.01 | -1.83 | 148 |
| 20261230/18 | 7 | 5 | 1.06 | -2.57 | -1.51 | -2.40 | -1.03 | 175 |
| 20261230/19 | 7 | 0 | 1.12 | -1.55 | -0.43 | -1.16 | +nan | 149 |
| 20261230/20 | 7 | 7 | 1.82 | -1.29 | 0.53 | -0.83 | -0.51 | 133 |
| 20261230/21 | 7 | 1 | 0.21 | -1.33 | -1.12 | -1.29 | +0.50 | 131 |
| 20261231/00 | 5 | 3 | 1.15 | 6.19 | 7.34 | 6.53 | +0.13 | 119 |
| 20261231/01 | 6 | 3 | 1.14 | 1.83 | 2.97 | 2.22 | -0.15 | 112 |
| 20261231/02 | 6 | 11 | 1.20 | 4.53 | 5.73 | 4.96 | +0.64 | 122 |
| 20261231/03 | 6 | 8 | 3.73 | -2.69 | 1.04 | -2.28 | +0.19 | 207 |
| 20261231/04 | 6 | 14 | 2.57 | -6.71 | -4.14 | -5.89 | +0.21 | 198 |
| 20261231/05 | 6 | 3 | 2.16 | -4.56 | -2.40 | -4.30 | +0.52 | 77 |
| 20261231/06 | 6 | 5 | 0.97 | 3.47 | 4.45 | 3.66 | +0.77 | 168 |
| 20261231/07 | 6 | 0 | 1.21 | 0.16 | 1.37 | 0.43 | +nan | 168 |
| 20261231/08 | 6 | 2 | 1.17 | -2.81 | -1.65 | -2.53 | -0.56 | 145 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 4.22 | -21.27 | -17.04 |
| Will Artemis III launch by June 30, 2027? | 0.22 | -6.00 | -5.78 |
| US x Cuba effective ceasefire continues through December 31, 2026? | 4.34 | -9.98 | -5.65 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 3.84 | -9.44 | -5.59 |
| US x Cuba effective ceasefire continues through December 30, 2026? | 8.86 | -12.60 | -3.74 |
| Will the average Ornn H200 rental price in January 2027 be above $4.00? | 1.21 | -4.72 | -3.51 |
| Pete Hegseth out as Secretary of Defense by January 31, 2027? | 0.62 | -3.50 | -2.88 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 0.90 | -3.40 | -2.50 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 8.28 | 0.00 | 8.28 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 8.62 | 0.00 | 8.62 |
| US x Iran effective ceasefire continues through December 31, 2026? | 0.90 | 8.10 | 8.99 |
| Miguel Díaz-Canel out as President of Cuba by December 31? | 5.10 | 4.65 | 9.76 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.69 | 0.54 | 12.23 |
| Cuba leader Miguel Diaz-Canel in US custody by December 31? | 4.54 | 12.34 | 16.88 |
| Will the U.S. invade Cuba in 2026? | 3.18 | 22.65 | 25.83 |
| US x Cuba effective ceasefire continues through December 29, 2026? | 14.77 | 17.87 | 32.65 |