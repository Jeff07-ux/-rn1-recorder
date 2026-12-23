# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/16.

## Since start
- **Hours replayed:** 45 (45.2 h of data).
- **Reward:** $169.55 (pessimistic $78.03, optimistic $237.49).
- **Fill PnL** (marked to mid): $-161.52 on 145 fills, $2,194 traded.
- **Net:** $8.03, pessimistic $-83.48. That is about $4 per day (pessimistic $-44).
- **Hours with a positive net:** 32 of 45.

- **Open inventory now:** $510.51 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-12.22, pessimistic $-103.73. Inventory at liquidation $490.26 against $510.51 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +0.80% (pessimistic -8.35%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $93.94 (pessimistic $42.79, optimistic $134.94).
- **Fill PnL** (marked to mid): $-79.71 on 92 fills, $1,390 traded.
- **Net:** $14.24, pessimistic $-36.91. That is about $14 per day (pessimistic $-37).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 10 | 1 | 2.38 | -1.80 | 0.58 | -0.71 | -5.50 | 20 |
| 20261221/17 | 10 | 4 | 4.56 | -4.20 | 0.36 | -2.15 | -6.91 | 35 |
| 20261221/18 | 11 | 0 | 2.64 | -1.60 | 1.04 | -0.45 | +nan | 33 |
| 20261221/19 | 11 | 1 | 2.65 | 0.95 | 3.60 | 2.21 | -11.00 | 37 |
| 20261221/20 | 9 | 4 | 3.62 | 0.51 | 4.13 | 2.05 | +1.00 | 68 |
| 20261221/23 | 12 | 2 | 1.88 | -14.38 | -12.50 | -13.56 | -8.50 | 82 |
| 20261222/00 | 12 | 4 | 3.90 | -0.17 | 3.73 | 1.59 | -0.33 | 131 |
| 20261222/01 | 13 | 1 | 4.19 | -4.20 | -0.01 | -2.38 | -1.00 | 135 |
| 20261222/02 | 11 | 0 | 3.71 | 0.70 | 4.41 | 2.52 | +nan | 135 |
| 20261222/03 | 12 | 5 | 5.25 | -0.92 | 4.33 | 1.75 | -2.98 | 111 |
| 20261222/04 | 13 | 0 | 3.90 | -0.34 | 3.56 | 1.11 | +nan | 111 |
| 20261222/05 | 13 | 7 | 3.72 | -11.62 | -7.91 | -10.02 | -5.32 | 232 |
| 20261222/06 | 11 | 6 | 5.04 | 3.82 | 8.86 | 6.84 | -0.00 | 268 |
| 20261222/07 | 11 | 0 | 2.36 | -1.82 | 0.54 | -0.96 | +nan | 266 |
| 20261222/08 | 12 | 0 | 3.36 | -2.79 | 0.58 | -1.70 | +nan | 263 |
| 20261222/09 | 11 | 5 | 2.68 | -24.84 | -22.17 | -23.80 | +0.09 | 327 |
| 20261222/10 | 12 | 3 | 3.02 | 4.87 | 7.89 | 6.27 | -6.50 | 379 |
| 20261222/11 | 11 | 0 | 2.40 | -9.78 | -7.38 | -8.62 | +nan | 300 |
| 20261222/12 | 12 | 0 | 5.74 | -30.30 | -24.56 | -27.41 | +nan | 270 |
| 20261222/13 | 12 | 5 | 4.03 | 13.51 | 17.54 | 15.81 | +1.13 | 302 |
| 20261222/14 | 12 | 5 | 4.57 | 2.60 | 7.16 | 5.04 | -6.49 | 371 |
| 20261222/15 | 11 | 4 | 2.40 | 1.03 | 3.44 | 2.27 | -1.00 | 368 |
| 20261222/16 | 10 | 2 | 7.80 | 16.78 | 24.58 | 20.92 | +0.33 | 340 |
| 20261222/17 | 14 | 1 | 6.52 | -3.42 | 3.11 | -0.00 | -0.00 | 324 |
| 20261222/18 | 13 | 4 | 6.82 | 3.04 | 9.87 | 6.49 | -3.65 | 260 |
| 20261222/19 | 14 | 8 | 5.10 | 4.36 | 9.46 | 6.90 | -2.06 | 244 |
| 20261222/20 | 13 | 0 | 4.40 | -3.13 | 1.27 | -1.12 | +nan | 185 |
| 20261222/21 | 14 | 2 | 2.86 | 3.25 | 6.11 | 4.45 | -0.00 | 204 |
| 20261222/22 | 13 | 2 | 2.59 | 0.84 | 3.42 | 1.85 | +0.46 | 241 |
| 20261222/23 | 16 | 5 | 2.97 | 4.17 | 7.14 | 5.27 | -0.25 | 358 |
| 20261223/00 | 15 | 0 | 3.37 | -12.96 | -9.59 | -11.54 | +nan | 345 |
| 20261223/01 | 14 | 3 | 3.30 | -0.57 | 2.74 | 0.81 | -0.36 | 307 |
| 20261223/02 | 13 | 8 | 1.74 | -12.26 | -10.52 | -11.54 | -9.83 | 317 |
| 20261223/03 | 14 | 0 | 1.02 | 2.49 | 3.51 | 3.00 | +nan | 320 |
| 20261223/04 | 15 | 1 | 2.34 | 2.80 | 5.14 | 3.73 | +1.50 | 361 |
| 20261223/05 | 14 | 1 | 3.41 | -8.94 | -5.53 | -7.52 | -9.50 | 362 |
| 20261223/06 | 13 | 0 | 4.66 | 1.09 | 5.75 | 3.25 | +nan | 363 |
| 20261223/07 | 13 | 9 | 4.78 | 1.18 | 5.96 | 3.27 | -4.37 | 324 |
| 20261223/08 | 13 | 11 | 3.73 | -35.80 | -32.07 | -34.11 | -4.14 | 418 |
| 20261223/09 | 13 | 5 | 3.77 | -8.11 | -4.34 | -6.35 | -0.71 | 495 |
| 20261223/10 | 13 | 4 | 3.76 | -4.80 | -1.04 | -3.41 | -1.82 | 508 |
| 20261223/11 | 14 | 5 | 5.39 | -2.39 | 3.00 | -0.02 | -2.30 | 518 |
| 20261223/12 | 14 | 6 | 3.93 | 2.39 | 6.32 | 4.05 | +0.28 | 483 |
| 20261223/13 | 15 | 11 | 4.45 | -34.85 | -30.40 | -32.98 | -4.38 | 506 |
| 20261223/14 | 14 | 0 | 2.82 | 4.09 | 6.91 | 5.40 | +nan | 511 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Democratic 2028 presidential odds 68-70% on December 25? | 6.13 | -22.95 | -16.83 |
| Will SpaceX have between 100-119 launches in 2027? | 0.90 | -16.50 | -15.60 |
| Will Argentina's monthly inflation in December 2026 be between 1.7% and 1.9%? | 4.39 | -15.60 | -11.21 |
| Will Trump not sign the chip export bill by January 8? | 2.25 | -13.45 | -11.20 |
| Will Artemis III launch by December 31, 2027? | 4.53 | -12.80 | -8.27 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.98 | -9.50 | -6.52 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 8.14 | -12.01 | -3.87 |
| Will Anthropic be the best AI lab on the Vals RSI Index at the end of December 2 | 2.15 | -5.57 | -3.42 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.88 | 0.00 | 2.88 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 3.04 | 0.00 | 3.04 |
| Will Anthropic (ANT) hit (LOW) $60 before 2028? | 3.24 | 0.00 | 3.24 |
| Will "How to Fish" win Better With Friends at the 2026 Steam Awards? | 3.45 | 0.00 | 3.45 |
| O/U 7.5 Rounds | 5.10 | 0.00 | 5.10 |
| O/U 5.5 Rounds | 16.37 | -7.65 | 8.72 |
| Will Jake Paul win by decision? | 8.79 | 1.12 | 9.91 |
| Will Paul vs. Doumbe go the distance? | 11.18 | -0.12 | 11.06 |