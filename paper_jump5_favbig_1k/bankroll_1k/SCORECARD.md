# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 28 (25.0 h of data).
- **Reward:** $96.50 (pessimistic $41.00, optimistic $137.48).
- **Fill PnL** (marked to mid): $19.72 on 220 fills, $4,290 traded.
- **Net:** $116.23, pessimistic $60.73. That is about $112 per day (pessimistic $58).
- **Hours with a positive net:** 17 of 28.

- **Open inventory now:** $279.13 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $93.58, pessimistic $38.08. Inventory at liquidation $256.48 against $279.13 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +11.62% (pessimistic +6.07%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $80.93 (pessimistic $34.49, optimistic $116.32).
- **Fill PnL** (marked to mid): $2.89 on 169 fills, $3,282 traded.
- **Net:** $83.82, pessimistic $37.38. That is about $95 per day (pessimistic $42).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 10 | 27 | 6.75 | 11.58 | 18.33 | 14.30 | +0.65 | 75 |
| 20261221/02 | 10 | 11 | 2.89 | 2.47 | 5.36 | 3.62 | -0.47 | 138 |
| 20261221/03 | 11 | 7 | 2.98 | 4.52 | 7.49 | 5.78 | -5.79 | 193 |
| 20261221/04 | 10 | 6 | 2.96 | -1.73 | 1.23 | -0.36 | -4.67 | 107 |
| 20261221/04 | 11 | 3 | 1.56 | 0.32 | 1.88 | 0.98 | -0.49 | 163 |
| 20261221/05 | 10 | 15 | 5.54 | -15.38 | -9.84 | -12.89 | -1.83 | 179 |
| 20261221/06 | 9 | 18 | 4.26 | -15.24 | -10.97 | -13.29 | -5.64 | 431 |
| 20261221/07 | 9 | 8 | 3.09 | -4.34 | -1.25 | -2.97 | -3.41 | 396 |
| 20261221/08 | 9 | 14 | 4.42 | 3.30 | 7.72 | 5.52 | -3.21 | 529 |
| 20261221/09 | 8 | 4 | 4.26 | 2.34 | 6.60 | 4.32 | +0.66 | 506 |
| 20261221/10 | 4 | 0 | 0.29 | 1.71 | 2.00 | 1.85 | +nan | 508 |
| 20261221/10 | 8 | 10 | 3.06 | -2.98 | 0.08 | -1.63 | -1.54 | 532 |
| 20261221/11 | 7 | 2 | 2.13 | 8.61 | 10.74 | 9.56 | -0.00 | 340 |
| 20261221/12 | 9 | 4 | 2.17 | 2.93 | 5.10 | 3.82 | -0.12 | 251 |
| 20261221/13 | 9 | 4 | 3.36 | -5.55 | -2.19 | -4.14 | -1.34 | 295 |
| 20261221/14 | 9 | 10 | 4.20 | -9.37 | -5.17 | -7.74 | -1.79 | 443 |
| 20261221/15 | 9 | 3 | 2.95 | -4.33 | -1.38 | -3.16 | -10.00 | 412 |
| 20261221/15 | 8 | 0 | 1.57 | 0.10 | 1.67 | 0.72 | +nan | 412 |
| 20261221/16 | 9 | 10 | 4.19 | -17.99 | -13.80 | -16.17 | -2.71 | 387 |
| 20261221/17 | 10 | 2 | 5.01 | -18.47 | -13.46 | -16.42 | -20.83 | 412 |
| 20261221/18 | 10 | 4 | 2.77 | 9.81 | 12.58 | 10.91 | +2.25 | 439 |
| 20261221/19 | 9 | 16 | 2.92 | 29.36 | 32.27 | 30.64 | -2.52 | 564 |
| 20261221/20 | 8 | 13 | 4.22 | 10.56 | 14.78 | 12.23 | -0.97 | 503 |
| 20261221/23 | 7 | 1 | 2.48 | 40.13 | 42.61 | 41.05 | +0.50 | 407 |
| 20261222/00 | 8 | 7 | 3.14 | -5.74 | -2.60 | -4.57 | -0.03 | 254 |
| 20261222/01 | 10 | 10 | 4.28 | -5.58 | -1.30 | -3.97 | -1.97 | 317 |
| 20261222/02 | 10 | 6 | 3.97 | 4.62 | 8.58 | 6.20 | -0.56 | 326 |
| 20261222/03 | 10 | 5 | 5.10 | -5.92 | -0.82 | -3.48 | -0.90 | 279 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.93 | -17.15 | -13.22 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.99 | -13.00 | -11.01 |
| Will Annalisa represent Italy at Eurovision 2027? | 1.50 | -6.75 | -5.25 |
| Will 4 Jensen Huang affairs be reported by December 31? | 2.00 | -6.82 | -4.81 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 0.47 | -3.60 | -3.13 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 5.48 | -8.07 | -2.60 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 5.87 | -8.21 | -2.34 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 3.53 | -1.27 | 2.27 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 4.24 | -0.30 | 3.94 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.09 | 2.31 | 4.40 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.77 | 0.80 | 4.57 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 5.83 | 3.51 | 9.35 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 10.59 | 12.05 | 22.64 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.08 | 24.64 | 38.71 |
| Will Spider-Man die in Avengers: Doomsday? | 5.25 | 64.31 | 69.56 |