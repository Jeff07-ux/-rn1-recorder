# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 45 (39.2 h of data).
- **Reward:** $184.95 (pessimistic $80.32, optimistic $255.35).
- **Fill PnL** (marked to mid): $-130.59 on 301 fills, $6,174 traded.
- **Net:** $54.35, pessimistic $-50.27. That is about $33 per day (pessimistic $-31).
- **Hours with a positive net:** 25 of 45.

- **Open inventory now:** $522.82 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $31.62, pessimistic $-73.00. Inventory at liquidation $500.09 against $522.82 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +5.44% (pessimistic -5.03%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $91.18 (pessimistic $37.33, optimistic $129.55).
- **Fill PnL** (marked to mid): $-13.34 on 168 fills, $3,760 traded.
- **Net:** $77.84, pessimistic $24.00. That is about $89 per day (pessimistic $27).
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
| 20261221/15 | 7 | 3 | 2.38 | -3.70 | -1.32 | -2.76 | -10.53 | 525 |
| 20261221/15 | 7 | 0 | 1.38 | -1.38 | 0.00 | -0.82 | +nan | 524 |
| 20261221/16 | 9 | 15 | 3.56 | -10.15 | -6.59 | -8.70 | -2.47 | 465 |
| 20261221/17 | 10 | 0 | 4.57 | -6.90 | -2.33 | -4.97 | +nan | 458 |
| 20261221/18 | 10 | 2 | 3.11 | 3.92 | 7.02 | 5.19 | +1.48 | 346 |
| 20261221/19 | 10 | 8 | 3.72 | -5.02 | -1.30 | -3.37 | -0.85 | 509 |
| 20261221/20 | 10 | 17 | 4.58 | 9.09 | 13.66 | 10.92 | -0.47 | 415 |
| 20261221/23 | 10 | 3 | 5.91 | 36.27 | 42.18 | 38.52 | +0.12 | 296 |
| 20261222/00 | 10 | 7 | 4.10 | -6.24 | -2.13 | -4.69 | -0.02 | 361 |
| 20261222/01 | 11 | 11 | 4.79 | -7.75 | -2.96 | -5.89 | -1.61 | 418 |
| 20261222/02 | 11 | 9 | 4.56 | -0.24 | 4.32 | 1.65 | -0.00 | 509 |
| 20261222/03 | 10 | 7 | 5.59 | -4.68 | 0.90 | -2.07 | -0.68 | 534 |
| 20261222/04 | 9 | 8 | 4.01 | 17.23 | 21.24 | 18.58 | -1.84 | 581 |
| 20261222/04 | 10 | 5 | 2.05 | 15.90 | 17.96 | 16.75 | +0.35 | 559 |
| 20261222/05 | 10 | 13 | 4.76 | -15.98 | -11.22 | -13.97 | -0.18 | 384 |
| 20261222/06 | 11 | 19 | 6.60 | -0.48 | 6.12 | 2.57 | -0.11 | 312 |
| 20261222/07 | 10 | 8 | 5.75 | -5.93 | -0.17 | -3.82 | -1.89 | 398 |
| 20261222/08 | 12 | 11 | 5.26 | -17.54 | -12.29 | -15.57 | -0.42 | 523 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Anthropic announces its own chip before 2028? | 4.91 | -25.06 | -20.16 |
| Will Spider-Man die in Avengers: Doomsday? | 14.76 | -32.27 | -17.52 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.96 | -17.15 | -13.19 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.35 | -12.57 | -10.21 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 4.38 | -7.93 | -3.56 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 0.47 | -3.60 | -3.13 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.00 | -3.56 | -2.56 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.21 | -1.89 | -1.67 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 4.87 | -0.01 | 4.85 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 5.32 | 0.00 | 5.32 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.64 | 0.80 | 5.44 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.21 | 1.57 | 5.78 |
| Liu Guoliang purged by March 31, 2027? | 3.73 | 3.60 | 7.33 |
| Will 4 Jensen Huang affairs be reported by December 31? | 3.54 | 13.83 | 17.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 14.14 | 5.50 | 19.64 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 13.94 | 13.84 | 27.78 |