# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 27 (24.0 h of data).
- **Reward:** $112.28 (pessimistic $48.00, optimistic $156.63).
- **Fill PnL** (marked to mid): $-134.21 on 208 fills, $3,763 traded.
- **Net:** $-21.94, pessimistic $-86.21. That is about $-22 per day (pessimistic $-86).
- **Hours with a positive net:** 16 of 27.

- **Open inventory now:** $333.80 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-35.53, pessimistic $-99.80. Inventory at liquidation $320.21 against $333.80 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.19% (pessimistic -8.62%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $93.35 (pessimistic $40.20, optimistic $133.77).
- **Fill PnL** (marked to mid): $-87.91 on 153 fills, $2,713 traded.
- **Net:** $5.44, pessimistic $-47.71. That is about $6 per day (pessimistic $-55).
- **Hours with a positive net:** 15 of 24.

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
| 20261221/18 | 9 | 2 | 4.16 | 0.61 | 4.76 | 2.19 | +1.48 | 253 |
| 20261221/19 | 12 | 5 | 3.33 | -1.82 | 1.51 | -0.35 | -1.73 | 372 |
| 20261221/20 | 11 | 15 | 5.33 | 4.93 | 10.26 | 7.05 | -0.91 | 259 |
| 20261221/23 | 12 | 3 | 5.83 | -0.40 | 5.43 | 1.73 | +0.12 | 201 |
| 20261222/00 | 10 | 7 | 4.97 | -8.53 | -3.56 | -6.56 | -0.02 | 245 |
| 20261222/01 | 12 | 11 | 5.58 | -10.33 | -4.75 | -8.12 | -1.61 | 334 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.96 | -17.15 | -13.19 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.68 | -13.00 | -9.32 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will 4 Jensen Huang affairs be reported by December 31? | 1.61 | -7.00 | -5.39 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.64 | -9.59 | -4.95 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.62 | -5.00 | -4.38 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 0.45 | -3.60 | -3.15 |
| Will JOLTS Job Openings be at least 8.0M in November? | 2.13 | 0.00 | 2.13 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 3.76 | -1.27 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.88 | 2.31 | 4.19 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 4.96 | -0.01 | 4.95 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 8.37 | -2.68 | 5.68 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 13.83 | 3.04 | 16.87 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 11.73 | 8.54 | 20.27 |