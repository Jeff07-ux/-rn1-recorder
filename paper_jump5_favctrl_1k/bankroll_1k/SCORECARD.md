# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 17 (15.2 h of data).
- **Reward:** $66.99 (pessimistic $29.82, optimistic $92.96).
- **Fill PnL** (marked to mid): $-81.64 on 152 fills, $2,686 traded.
- **Net:** $-14.65, pessimistic $-51.81. That is about $-23 per day (pessimistic $-82).
- **Hours with a positive net:** 10 of 17.

- **Open inventory now:** $371.67 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-24.23, pessimistic $-61.39. Inventory at liquidation $362.09 against $371.67 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -1.46% (pessimistic -5.18%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 17 (15.2 h of data).
- **Reward:** $66.99 (pessimistic $29.82, optimistic $92.96).
- **Fill PnL** (marked to mid): $-81.64 on 152 fills, $2,686 traded.
- **Net:** $-14.65, pessimistic $-51.81. That is about $-23 per day (pessimistic $-82).
- **Hours with a positive net:** 10 of 17.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 17 | 8.69 | -16.75 | -8.05 | -13.06 | -1.10 | 160 |
| 20261221/01 | 9 | 29 | 6.85 | -27.88 | -21.03 | -25.11 | +0.35 | 139 |
| 20261221/02 | 10 | 9 | 3.38 | -1.68 | 1.70 | -0.34 | -0.84 | 176 |
| 20261221/03 | 11 | 6 | 3.55 | 4.31 | 7.86 | 5.88 | -10.43 | 157 |
| 20261221/04 | 10 | 5 | 3.39 | -4.46 | -1.07 | -2.83 | -5.81 | 146 |
| 20261221/04 | 10 | 3 | 1.85 | -0.40 | 1.45 | 0.42 | -0.49 | 201 |
| 20261221/05 | 8 | 8 | 5.40 | 12.24 | 17.64 | 14.74 | -3.13 | 119 |
| 20261221/06 | 9 | 23 | 4.62 | -42.06 | -37.44 | -39.89 | -4.93 | 357 |
| 20261221/07 | 9 | 8 | 2.71 | -1.37 | 1.34 | -0.10 | -3.41 | 326 |
| 20261221/08 | 8 | 14 | 4.68 | 2.28 | 6.96 | 4.68 | -3.21 | 447 |
| 20261221/09 | 8 | 4 | 5.25 | 2.56 | 7.81 | 5.12 | +0.66 | 424 |
| 20261221/10 | 5 | 0 | 0.39 | 1.32 | 1.71 | 1.49 | +nan | 426 |
| 20261221/10 | 9 | 15 | 3.46 | -4.83 | -1.37 | -3.28 | -1.75 | 491 |
| 20261221/11 | 7 | 0 | 2.32 | 1.31 | 3.62 | 2.35 | +nan | 370 |
| 20261221/12 | 10 | 2 | 3.00 | 2.70 | 5.70 | 3.98 | -1.25 | 229 |
| 20261221/13 | 9 | 3 | 3.59 | -4.73 | -1.15 | -3.19 | -3.00 | 353 |
| 20261221/14 | 10 | 6 | 3.87 | -4.19 | -0.33 | -2.68 | -3.50 | 372 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.96 | -17.15 | -13.19 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 2.05 | -8.05 | -6.00 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.96 | -9.59 | -5.63 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.21 | -1.89 | -1.67 |
| Will India’s Unemployment Rate increase in December? | 1.87 | -3.35 | -1.48 |
| Will Microsoft acquire or acquihire an AI lab before 2028? | 0.91 | -2.10 | -1.19 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 3.55 | -1.45 | 2.09 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 1.91 | 0.18 | 2.10 |
| Will JOLTS Job Openings be at least 8.0M in November? | 2.13 | 0.00 | 2.13 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.13 | 1.40 | 2.53 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.63 | 2.31 | 3.95 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 4.59 | -0.01 | 4.58 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 9.19 | 12.27 | 21.46 |