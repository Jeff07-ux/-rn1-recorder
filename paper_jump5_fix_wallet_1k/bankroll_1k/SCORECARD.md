# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 210 (180.6 h of data).
- **Reward:** $808.97 (pessimistic $335.82, optimistic $1,146.76).
- **Fill PnL** (marked to mid): $-435.88 on 2,068 fills, $39,631 traded.
- **Net:** $373.10, pessimistic $-100.06. That is about $50 per day (pessimistic $-13).
- **Hours with a positive net:** 126 of 210.

- **Open inventory now:** $306.14 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $364.48, pessimistic $-108.68. Inventory at liquidation $297.52 against $306.14 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +37.31% (pessimistic -10.01%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $111.53 (pessimistic $44.19, optimistic $158.66).
- **Fill PnL** (marked to mid): $-38.11 on 280 fills, $5,065 traded.
- **Net:** $73.41, pessimistic $6.07. That is about $87 per day (pessimistic $7).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/05 | 23 | 5 | 1.81 | -2.35 | -0.54 | -1.68 | -0.91 | 244 |
| 20261227/06 | 26 | 7 | 2.72 | -4.23 | -1.50 | -3.36 | -0.05 | 319 |
| 20261227/07 | 26 | 5 | 3.54 | 0.75 | 4.29 | 2.23 | +0.15 | 407 |
| 20261227/08 | 25 | 6 | 3.69 | -10.07 | -6.38 | -8.60 | -2.13 | 366 |
| 20261227/09 | 25 | 5 | 3.71 | 8.68 | 12.39 | 10.21 | +0.14 | 367 |
| 20261227/09 | 24 | 0 | 0.13 | -0.03 | 0.11 | 0.03 | +nan | 367 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 367 |
| 20261227/10 | 24 | 20 | 3.86 | -14.88 | -11.02 | -13.16 | +0.04 | 440 |
| 20261227/11 | 23 | 22 | 3.69 | 10.01 | 13.70 | 11.49 | -1.36 | 414 |
| 20261227/12 | 23 | 21 | 4.60 | 10.44 | 15.05 | 12.22 | +0.62 | 403 |
| 20261227/13 | 25 | 25 | 5.19 | 11.05 | 16.23 | 12.75 | +0.87 | 485 |
| 20261227/14 | 25 | 25 | 5.49 | 0.07 | 5.56 | 2.14 | +0.93 | 588 |
| 20261227/15 | 23 | 17 | 5.12 | -4.63 | 0.49 | -2.41 | +1.39 | 427 |
| 20261227/15 | 24 | 19 | 3.12 | -24.04 | -20.92 | -22.71 | -0.65 | 502 |
| 20261227/16 | 24 | 65 | 9.56 | 20.07 | 29.63 | 25.05 | -0.25 | 361 |
| 20261227/17 | 26 | 30 | 9.86 | 18.82 | 28.69 | 22.96 | -0.84 | 347 |
| 20261227/18 | 25 | 43 | 7.09 | -1.02 | 6.06 | 2.17 | +0.51 | 322 |
| 20261227/19 | 25 | 25 | 2.78 | -3.21 | -0.42 | -2.12 | -1.39 | 322 |
| 20261227/20 | 26 | 13 | 3.14 | 3.40 | 6.55 | 4.58 | -0.99 | 374 |
| 20261227/20 | 24 | 2 | 0.72 | 5.10 | 5.82 | 5.39 | +0.79 | 340 |
| 20261227/21 | 27 | 6 | 2.37 | -1.05 | 1.32 | -0.16 | -0.22 | 291 |
| 20261227/22 | 28 | 11 | 3.80 | -6.29 | -2.48 | -5.08 | -1.77 | 372 |
| 20261227/23 | 25 | 10 | 3.25 | 5.07 | 8.32 | 6.24 | -1.80 | 409 |
| 20261228/00 | 23 | 41 | 2.90 | -0.71 | 2.20 | 0.37 | -0.59 | 249 |
| 20261228/01 | 22 | 12 | 5.64 | 9.48 | 15.12 | 11.64 | +1.18 | 260 |
| 20261228/02 | 21 | 7 | 0.87 | 0.52 | 1.39 | 0.83 | -0.66 | 343 |
| 20261228/08 | 18 | 51 | 8.60 | -18.84 | -10.24 | -15.81 | -0.98 | 459 |
| 20261228/09 | 19 | 12 | 4.99 | -13.78 | -8.79 | -12.18 | +0.17 | 379 |
| 20261228/10 | 21 | 22 | 6.04 | 16.40 | 22.44 | 18.56 | +0.23 | 521 |
| 20261228/11 | 22 | 27 | 5.00 | -7.19 | -2.19 | -5.42 | -0.01 | 451 |
| 20261228/12 | 22 | 30 | 9.57 | 21.83 | 31.40 | 25.71 | +0.07 | 546 |
| 20261228/13 | 22 | 12 | 2.55 | -0.60 | 1.95 | 0.28 | -0.83 | 424 |
| 20261228/13 | 23 | 1 | 0.25 | 1.24 | 1.48 | 1.33 | +0.50 | 505 |
| 20261228/14 | 24 | 5 | 1.19 | -6.76 | -5.57 | -6.30 | -0.42 | 464 |
| 20261228/15 | 25 | 4 | 1.98 | 5.20 | 7.17 | 5.93 | +0.80 | 382 |
| 20261228/16 | 25 | 10 | 2.46 | -14.70 | -12.24 | -13.64 | -5.39 | 549 |
| 20261228/17 | 24 | 21 | 5.70 | -9.84 | -4.14 | -7.49 | -2.29 | 550 |
| 20261228/18 | 26 | 10 | 10.30 | -1.29 | 9.01 | 3.46 | -1.26 | 567 |
| 20261228/19 | 25 | 1 | 1.19 | 1.41 | 2.60 | 1.86 | -2.50 | 611 |
| 20261228/19 | 23 | 9 | 8.14 | 1.61 | 9.75 | 5.34 | -1.39 | 518 |
| 20261228/20 | 21 | 3 | 5.86 | -2.67 | 3.18 | -0.30 | +0.49 | 464 |
| 20261228/21 | 24 | 9 | 5.94 | -4.54 | 1.40 | -2.12 | -1.84 | 356 |
| 20261228/22 | 19 | 5 | 7.16 | -2.84 | 4.32 | 0.25 | -0.38 | 303 |
| 20261228/23 | 19 | 5 | 6.11 | -0.20 | 5.91 | 2.29 | -3.50 | 314 |
| 20261229/00 | 20 | 8 | 4.73 | -2.03 | 2.70 | -0.24 | +0.54 | 477 |
| 20261229/00 | 20 | 1 | 1.21 | 1.71 | 2.92 | 2.15 | -0.00 | 469 |
| 20261229/01 | 19 | 7 | 2.14 | -14.88 | -12.74 | -14.19 | -2.98 | 440 |
| 20261229/02 | 18 | 8 | 3.93 | 2.66 | 6.59 | 4.14 | +1.07 | 306 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -35.88 | -34.65 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.87 | -46.86 | -33.99 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.93 | -28.28 | -24.35 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.57 | -31.68 | -24.11 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.42 | -23.50 | -20.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.09 | -25.64 | -17.55 |
| Will SpaceX have between 100-119 launches in 2027? | 0.83 | -16.50 | -15.67 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.52 | -19.93 | -15.41 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 14.66 | 10.79 | 25.45 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 14.19 | 13.06 | 27.26 |
| O/U 7.5 Rounds | 28.06 | 17.40 | 45.47 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 13.26 | 34.07 | 47.34 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 34.65 | 13.15 | 47.81 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.53 | 36.83 | 56.36 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.31 | 55.67 | 76.97 |