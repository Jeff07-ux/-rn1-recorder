# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 57 (49.3 h of data).
- **Reward:** $72.74 (pessimistic $29.20, optimistic $116.35).
- **Fill PnL** (marked to mid): $-101.88 on 155 fills, $3,133 traded.
- **Net:** $-29.14, pessimistic $-72.68. That is about $-14 per day (pessimistic $-35).
- **Hours with a positive net:** 32 of 57.

- **Open inventory now:** $461.11 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-45.43, pessimistic $-88.97. Inventory at liquidation $444.82 against $461.11 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.91% (pessimistic -7.27%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $34.77 (pessimistic $13.59, optimistic $54.36).
- **Fill PnL** (marked to mid): $-13.92 on 91 fills, $1,811 traded.
- **Net:** $20.85, pessimistic $-0.33. That is about $24 per day (pessimistic $-0).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/02 | 9 | 0 | 0.01 | -7.22 | -7.22 | -7.22 | +nan | 107 |
| 20261220/03 | 9 | 2 | 1.97 | 0.66 | 2.63 | 1.45 | -2.10 | 146 |
| 20261220/04 | 11 | 10 | 1.87 | -5.54 | -3.67 | -4.77 | -3.72 | 185 |
| 20261220/05 | 11 | 4 | 1.28 | 0.30 | 1.58 | 0.81 | +0.83 | 143 |
| 20261220/06 | 11 | 9 | 1.36 | 0.08 | 1.44 | 0.61 | -2.86 | 155 |
| 20261220/07 | 10 | 0 | 1.16 | -0.18 | 0.98 | 0.27 | +nan | 155 |
| 20261220/08 | 10 | 0 | 0.63 | 0.00 | 0.63 | 0.27 | +nan | 155 |
| 20261220/08 | 10 | 0 | 1.11 | -0.18 | 0.93 | 0.33 | +nan | 155 |
| 20261220/09 | 12 | 0 | 3.60 | -4.39 | -0.80 | -2.80 | +nan | 151 |
| 20261220/10 | 11 | 3 | 0.67 | 2.04 | 2.71 | 2.32 | +2.00 | 259 |
| 20261220/11 | 10 | 1 | 0.94 | 2.56 | 3.50 | 2.90 | -1.00 | 191 |
| 20261220/12 | 11 | 0 | 1.56 | 0.00 | 1.56 | 0.62 | +nan | 191 |
| 20261220/13 | 12 | 0 | 0.66 | -1.06 | -0.41 | -0.80 | +nan | 190 |
| 20261220/17 | 10 | 0 | 0.07 | -0.20 | -0.13 | -0.17 | +nan | 189 |
| 20261220/18 | 11 | 0 | 0.27 | -19.12 | -18.86 | -19.01 | +nan | 170 |
| 20261220/19 | 10 | 0 | 0.50 | 0.00 | 0.50 | 0.16 | +nan | 170 |
| 20261220/20 | 12 | 1 | 1.65 | -14.50 | -12.84 | -13.90 | +1.50 | 214 |
| 20261220/21 | 11 | 1 | 1.49 | -0.03 | 1.46 | 0.59 | +0.50 | 265 |
| 20261220/22 | 10 | 8 | 3.08 | -9.76 | -6.67 | -8.29 | -3.88 | 220 |
| 20261220/23 | 8 | 0 | 0.72 | 0.14 | 0.87 | 0.46 | +nan | 220 |
| 20261220/23 | 9 | 2 | 1.58 | -11.38 | -9.81 | -10.70 | -10.39 | 255 |
| 20261221/00 | 10 | 2 | 0.83 | 1.30 | 2.13 | 1.63 | -1.50 | 215 |
| 20261221/01 | 10 | 5 | 1.54 | 0.17 | 1.72 | 0.76 | -0.66 | 256 |
| 20261221/02 | 12 | 6 | 1.84 | 6.65 | 8.49 | 7.34 | -0.33 | 277 |
| 20261221/03 | 12 | 8 | 1.64 | -9.12 | -7.48 | -8.46 | -4.34 | 392 |
| 20261221/04 | 10 | 5 | 0.71 | -8.74 | -8.02 | -8.42 | -4.67 | 298 |
| 20261221/04 | 11 | 0 | 0.38 | 1.87 | 2.25 | 2.01 | +nan | 300 |
| 20261221/05 | 12 | 6 | 1.44 | 8.32 | 9.77 | 8.90 | -1.91 | 289 |
| 20261221/06 | 11 | 4 | 1.53 | -12.19 | -10.65 | -11.53 | -2.60 | 300 |
| 20261221/07 | 7 | 4 | 0.88 | -7.79 | -6.91 | -7.39 | -5.35 | 322 |
| 20261221/08 | 9 | 4 | 0.82 | 4.02 | 4.84 | 4.36 | -3.59 | 245 |
| 20261221/09 | 9 | 4 | 0.64 | -0.78 | -0.14 | -0.52 | +0.66 | 262 |
| 20261221/10 | 8 | 0 | 0.10 | 1.07 | 1.17 | 1.11 | +nan | 263 |
| 20261221/10 | 10 | 7 | 1.16 | -5.64 | -4.49 | -5.16 | -1.08 | 296 |
| 20261221/11 | 9 | 2 | 0.53 | -1.98 | -1.45 | -1.78 | -0.00 | 316 |
| 20261221/12 | 11 | 1 | 0.94 | 2.50 | 3.45 | 2.83 | -0.50 | 302 |
| 20261221/13 | 9 | 1 | 1.91 | 1.75 | 3.66 | 2.46 | +2.00 | 325 |
| 20261221/14 | 11 | 4 | 2.83 | -7.83 | -4.99 | -6.77 | -1.43 | 502 |
| 20261221/15 | 10 | 4 | 2.08 | -2.78 | -0.69 | -1.99 | -5.23 | 564 |
| 20261221/15 | 10 | 0 | 1.55 | -0.34 | 1.21 | 0.21 | +nan | 563 |
| 20261221/16 | 12 | 1 | 2.44 | 6.12 | 8.56 | 7.06 | +2.00 | 554 |
| 20261221/17 | 12 | 0 | 1.72 | -7.44 | -5.72 | -6.71 | +nan | 546 |
| 20261221/18 | 10 | 3 | 1.78 | 17.00 | 18.78 | 17.71 | +2.32 | 410 |
| 20261221/19 | 11 | 7 | 2.35 | 4.56 | 6.91 | 5.47 | +2.96 | 449 |
| 20261221/20 | 12 | 13 | 1.57 | 2.01 | 3.58 | 2.64 | -1.22 | 395 |
| 20261221/23 | 14 | 3 | 1.74 | 16.63 | 18.37 | 17.26 | +0.12 | 424 |
| 20261222/00 | 12 | 3 | 1.48 | -8.15 | -6.66 | -7.63 | -0.93 | 438 |
| 20261222/01 | 11 | 7 | 2.53 | -7.01 | -4.48 | -5.99 | +0.65 | 461 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 3.71 | -32.00 | -28.29 |
| Democratic 2028 presidential odds 66-68% on December 25? | 0.20 | -14.94 | -14.74 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.50 | -13.74 | -11.24 |
| Anthropic announces its own chip before 2028? | 4.45 | -15.00 | -10.55 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 10.47 | -20.52 | -10.05 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 2.90 | -10.69 | -7.79 |
| Will PPI YoY be 5.2% or less in December? | 0.19 | -7.60 | -7.41 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 0.85 | -8.13 | -7.28 |
| Will India’s Unemployment Rate increase in December? | 1.75 | 0.00 | 1.75 |
| Will the median home value in the US be less than $403,000 on December 31? | 2.08 | 0.00 | 2.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.35 | 2.95 | 4.30 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 0.42 | 4.95 | 5.36 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 3.20 | 4.83 | 8.03 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.76 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 4.73 | 15.01 | 19.75 |