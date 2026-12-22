# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 26 (23.0 h of data).
- **Reward:** $103.34 (pessimistic $43.96, optimistic $146.09).
- **Fill PnL** (marked to mid): $-25.33 on 208 fills, $4,099 traded.
- **Net:** $78.01, pessimistic $18.63. That is about $82 per day (pessimistic $19).
- **Hours with a positive net:** 16 of 26.

- **Open inventory now:** $357.94 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $66.06, pessimistic $6.68. Inventory at liquidation $345.99 against $357.94 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.80% (pessimistic +1.86%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $92.08 (pessimistic $39.46, optimistic $131.69).
- **Fill PnL** (marked to mid): $-33.41 on 169 fills, $3,335 traded.
- **Net:** $58.67, pessimistic $6.05. That is about $67 per day (pessimistic $7).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 10 | 28 | 7.60 | 7.25 | 14.86 | 10.30 | +0.30 | 79 |
| 20261221/02 | 10 | 11 | 3.65 | 0.83 | 4.48 | 2.28 | -0.73 | 132 |
| 20261221/03 | 11 | 7 | 3.84 | 5.02 | 8.86 | 6.70 | -5.79 | 183 |
| 20261221/04 | 10 | 6 | 3.51 | -2.02 | 1.49 | -0.35 | -4.67 | 101 |
| 20261221/04 | 11 | 3 | 1.95 | 0.39 | 2.34 | 1.25 | -0.49 | 158 |
| 20261221/05 | 10 | 17 | 6.13 | -17.34 | -11.21 | -14.57 | -1.91 | 182 |
| 20261221/06 | 9 | 18 | 4.55 | -11.43 | -6.89 | -9.33 | -5.64 | 379 |
| 20261221/07 | 10 | 8 | 3.14 | -4.13 | -0.99 | -2.73 | -3.41 | 345 |
| 20261221/08 | 9 | 14 | 4.88 | 3.16 | 8.04 | 5.62 | -3.21 | 477 |
| 20261221/09 | 9 | 4 | 5.54 | 2.12 | 7.66 | 4.79 | +0.66 | 454 |
| 20261221/10 | 5 | 0 | 0.39 | 1.42 | 1.81 | 1.59 | +nan | 456 |
| 20261221/10 | 9 | 11 | 3.38 | -5.98 | -2.60 | -4.49 | -1.27 | 498 |
| 20261221/11 | 8 | 2 | 2.49 | 8.64 | 11.13 | 9.74 | -0.00 | 306 |
| 20261221/12 | 10 | 4 | 2.75 | 2.27 | 5.02 | 3.42 | -0.12 | 217 |
| 20261221/13 | 10 | 4 | 3.77 | -5.03 | -1.26 | -3.44 | -1.34 | 275 |
| 20261221/14 | 10 | 8 | 4.26 | -9.72 | -5.45 | -8.10 | -1.91 | 412 |
| 20261221/15 | 10 | 4 | 3.19 | -2.66 | 0.53 | -1.37 | -5.23 | 386 |
| 20261221/15 | 10 | 0 | 1.64 | 0.13 | 1.78 | 0.80 | +nan | 386 |
| 20261221/16 | 11 | 10 | 5.01 | -15.92 | -10.91 | -13.74 | -2.71 | 362 |
| 20261221/17 | 11 | 2 | 5.06 | -20.49 | -15.42 | -18.41 | -20.83 | 386 |
| 20261221/18 | 10 | 4 | 3.97 | 12.35 | 16.33 | 13.94 | +2.25 | 322 |
| 20261221/19 | 11 | 12 | 3.35 | 2.51 | 5.86 | 3.97 | -3.40 | 439 |
| 20261221/20 | 10 | 15 | 5.16 | 11.24 | 16.40 | 13.30 | -0.91 | 431 |
| 20261221/23 | 10 | 3 | 5.49 | 29.45 | 34.94 | 31.45 | +0.12 | 341 |
| 20261222/00 | 9 | 3 | 3.96 | -10.85 | -6.88 | -9.27 | -0.08 | 331 |
| 20261222/01 | 10 | 10 | 4.64 | -6.53 | -1.89 | -4.72 | -1.97 | 358 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.96 | -17.15 | -13.19 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.15 | -13.00 | -10.85 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 0.47 | -3.60 | -3.13 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 5.79 | -8.71 | -2.92 |
| Will Annalisa represent Italy at Eurovision 2027? | 1.50 | -4.35 | -2.85 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 4.59 | -7.32 | -2.73 |
| Will 4 Jensen Huang affairs be reported by December 31? | 1.97 | -4.23 | -2.26 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.21 | -1.89 | -1.67 |
| Will JOLTS Job Openings be at least 8.0M in November? | 2.13 | 0.00 | 2.13 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 3.83 | -1.27 | 2.56 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.98 | 2.31 | 4.29 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.06 | 0.80 | 4.86 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 5.04 | -0.01 | 5.02 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 10.22 | 8.02 | 18.25 |
| Will Spider-Man die in Avengers: Doomsday? | 5.58 | 30.25 | 35.83 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 12.23 | 29.04 | 41.27 |