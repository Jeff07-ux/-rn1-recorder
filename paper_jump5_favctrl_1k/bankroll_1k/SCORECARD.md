# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 21 (18.2 h of data).
- **Reward:** $83.09 (pessimistic $36.50, optimistic $115.36).
- **Fill PnL** (marked to mid): $-118.67 on 165 fills, $2,903 traded.
- **Net:** $-35.58, pessimistic $-82.17. That is about $-47 per day (pessimistic $-108).
- **Hours with a positive net:** 12 of 21.

- **Open inventory now:** $342.78 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-47.57, pessimistic $-94.16. Inventory at liquidation $330.79 against $342.78 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -3.56% (pessimistic -8.22%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 21 (18.2 h of data).
- **Reward:** $83.09 (pessimistic $36.50, optimistic $115.36).
- **Fill PnL** (marked to mid): $-118.67 on 165 fills, $2,903 traded.
- **Net:** $-35.58, pessimistic $-82.17. That is about $-47 per day (pessimistic $-108).
- **Hours with a positive net:** 12 of 21.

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
| 20261221/15 | 10 | 1 | 3.38 | -2.22 | 1.16 | -0.87 | -12.00 | 329 |
| 20261221/15 | 9 | 0 | 2.01 | 0.60 | 2.61 | 1.38 | +nan | 330 |
| 20261221/16 | 11 | 10 | 5.32 | -19.76 | -14.44 | -17.46 | -2.71 | 314 |
| 20261221/17 | 11 | 2 | 5.38 | -15.65 | -10.26 | -13.41 | -20.83 | 343 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.96 | -17.15 | -13.19 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.88 | -11.80 | -8.92 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 7.08 | -13.29 | -6.20 |
| Will Annalisa represent Italy at Eurovision 2027? | 0.69 | -6.50 | -5.81 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.96 | -9.59 | -5.63 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 3.29 | -7.32 | -4.03 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.71 | 0.00 | 1.71 |
| Will JOLTS Job Openings be at least 8.0M in November? | 2.13 | 0.00 | 2.13 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 3.76 | -1.27 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 2.44 | 1.40 | 3.84 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.63 | 2.31 | 3.95 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 4.91 | 0.00 | 4.91 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 9.96 | 12.24 | 22.20 |