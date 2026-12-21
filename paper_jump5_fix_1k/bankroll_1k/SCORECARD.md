# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 27 (23.3 h of data).
- **Reward:** $108.27 (pessimistic $49.17, optimistic $146.87).
- **Fill PnL** (marked to mid): $-127.00 on 155 fills, $2,945 traded.
- **Net:** $-18.73, pessimistic $-77.83. That is about $-19 per day (pessimistic $-80).
- **Hours with a positive net:** 16 of 27.

- **Open inventory now:** $580.54 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-32.20, pessimistic $-91.30. Inventory at liquidation $567.07 against $580.54 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -1.87% (pessimistic -7.78%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $98.08 (pessimistic $44.83, optimistic $134.08).
- **Fill PnL** (marked to mid): $-127.40 on 134 fills, $2,600 traded.
- **Net:** $-29.32, pessimistic $-82.57. That is about $-33 per day (pessimistic $-93).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 10 | 9 | 6.80 | -3.69 | 3.11 | -0.94 | -2.40 | 158 |
| 20261220/13 | 9 | 12 | 3.03 | 3.08 | 6.11 | 4.52 | +0.60 | 217 |
| 20261220/17 | 7 | 0 | 0.36 | 1.00 | 1.36 | 1.16 | +nan | 218 |
| 20261220/18 | 7 | 8 | 5.59 | -14.19 | -8.60 | -11.04 | -4.46 | 152 |
| 20261220/19 | 8 | 3 | 5.89 | 2.32 | 8.21 | 4.56 | -1.73 | 95 |
| 20261220/20 | 9 | 6 | 6.69 | -20.16 | -13.47 | -17.22 | -1.04 | 256 |
| 20261220/21 | 8 | 6 | 5.36 | -6.10 | -0.74 | -3.63 | +0.51 | 318 |
| 20261220/22 | 7 | 3 | 3.82 | -33.95 | -30.13 | -32.12 | -0.56 | 290 |
| 20261220/23 | 8 | 0 | 1.95 | -9.95 | -8.00 | -9.02 | +nan | 280 |
| 20261220/23 | 9 | 4 | 5.59 | -15.56 | -9.97 | -12.44 | -8.88 | 337 |
| 20261221/00 | 8 | 9 | 6.53 | 22.05 | 28.58 | 24.54 | -0.30 | 153 |
| 20261221/01 | 11 | 8 | 8.71 | -2.61 | 6.09 | 1.22 | -0.50 | 202 |
| 20261221/02 | 9 | 3 | 3.26 | 1.35 | 4.60 | 2.63 | -1.32 | 221 |
| 20261221/03 | 10 | 2 | 3.50 | 4.91 | 8.41 | 6.51 | +1.50 | 202 |
| 20261221/04 | 9 | 4 | 3.42 | -4.20 | -0.78 | -2.55 | -6.00 | 198 |
| 20261221/04 | 10 | 3 | 1.73 | 0.69 | 2.42 | 1.45 | -0.49 | 255 |
| 20261221/05 | 9 | 8 | 5.53 | -11.45 | -5.92 | -8.88 | -3.13 | 206 |
| 20261221/06 | 9 | 19 | 4.34 | -32.98 | -28.64 | -30.94 | -5.62 | 435 |
| 20261221/07 | 8 | 8 | 2.42 | 0.36 | 2.77 | 1.52 | -3.41 | 406 |
| 20261221/08 | 9 | 14 | 4.70 | 0.78 | 5.48 | 3.18 | -3.21 | 525 |
| 20261221/09 | 8 | 4 | 4.53 | 1.06 | 5.59 | 3.21 | +0.66 | 501 |
| 20261221/10 | 5 | 0 | 0.34 | 2.82 | 3.16 | 2.98 | +nan | 504 |
| 20261221/10 | 7 | 8 | 2.87 | 4.93 | 7.80 | 6.24 | -1.28 | 457 |
| 20261221/11 | 7 | 0 | 2.16 | 1.80 | 3.96 | 2.79 | +nan | 336 |
| 20261221/12 | 8 | 1 | 2.38 | 1.04 | 3.42 | 2.04 | +0.50 | 265 |
| 20261221/13 | 8 | 3 | 3.37 | -5.03 | -1.66 | -3.59 | -3.00 | 389 |
| 20261221/14 | 8 | 10 | 3.39 | -15.31 | -11.92 | -14.02 | -1.51 | 581 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 14.76 | -32.27 | -17.52 |
| Anthropic announces its own chip before 2028? | 4.12 | -21.50 | -17.38 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.96 | -17.15 | -13.19 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.35 | -12.57 | -10.21 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 2.19 | -12.05 | -9.86 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.36 | -4.65 | -3.29 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.00 | -3.56 | -2.56 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.21 | -1.89 | -1.67 |
| Will Mexico GDP growth in Q4 2026 be between 2.0% and 2.5%? | 2.15 | 0.64 | 2.79 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.99 | 0.00 | 2.99 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.10 | 0.00 | 3.10 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 4.42 | -0.01 | 4.41 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.96 | 0.80 | 4.76 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 5.32 | 0.00 | 5.32 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 3.77 | 1.57 | 5.34 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 9.13 | 12.27 | 21.40 |