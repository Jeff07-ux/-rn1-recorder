# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 164 (142.0 h of data).
- **Reward:** $540.88 (pessimistic $225.50, optimistic $774.49).
- **Fill PnL** (marked to mid): $-472.70 on 1,314 fills, $25,095 traded.
- **Net:** $68.18, pessimistic $-247.21. That is about $12 per day (pessimistic $-42).
- **Hours with a positive net:** 94 of 164.

- **Open inventory now:** $255.10 across 21 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $62.67, pessimistic $-252.72. Inventory at liquidation $249.59 against $255.10 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +6.82% (pessimistic -24.72%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 25 markets with about $2,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $51.84 (pessimistic $20.76, optimistic $72.64).
- **Fill PnL** (marked to mid): $-23.94 on 195 fills, $3,530 traded.
- **Net:** $27.90, pessimistic $-3.18. That is about $32 per day (pessimistic $-4).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/09 | 13 | 6 | 2.45 | -8.84 | -6.38 | -7.85 | -1.51 | 386 |
| 20261225/10 | 15 | 2 | 2.96 | -0.70 | 2.25 | 0.43 | -1.92 | 407 |
| 20261225/11 | 15 | 1 | 4.37 | 1.43 | 5.79 | 3.10 | -2.00 | 400 |
| 20261225/12 | 14 | 8 | 4.09 | 4.93 | 9.02 | 6.59 | -3.15 | 417 |
| 20261225/13 | 15 | 0 | 1.96 | 2.67 | 4.63 | 3.43 | +nan | 420 |
| 20261225/17 | 15 | 0 | 1.62 | -7.69 | -6.07 | -7.09 | +nan | 412 |
| 20261225/18 | 16 | 0 | 3.91 | -4.29 | -0.38 | -2.77 | +nan | 404 |
| 20261225/19 | 16 | 4 | 2.84 | -2.30 | 0.54 | -1.20 | -0.67 | 415 |
| 20261225/20 | 16 | 1 | 2.78 | 2.02 | 4.80 | 3.18 | +2.00 | 390 |
| 20261225/21 | 16 | 2 | 3.35 | -29.21 | -25.86 | -27.02 | -8.75 | 424 |
| 20261225/22 | 16 | 21 | 2.60 | -1.39 | 1.20 | -0.25 | +0.34 | 411 |
| 20261225/22 | 15 | 12 | 0.88 | 3.80 | 4.68 | 4.15 | +0.56 | 487 |
| 20261225/23 | 15 | 20 | 3.00 | 7.10 | 10.10 | 8.37 | -0.35 | 513 |
| 20261226/00 | 17 | 40 | 3.64 | -12.62 | -8.98 | -10.96 | -0.66 | 505 |
| 20261226/01 | 17 | 30 | 5.03 | 5.76 | 10.79 | 8.36 | -0.03 | 410 |
| 20261226/02 | 16 | 31 | 7.03 | -2.94 | 4.09 | 0.38 | +0.16 | 375 |
| 20261226/03 | 17 | 27 | 4.64 | 3.31 | 7.95 | 5.33 | -0.01 | 416 |
| 20261226/04 | 20 | 1 | 1.16 | -0.64 | 0.52 | -0.17 | -2.50 | 427 |
| 20261226/04 | 20 | 15 | 2.72 | -4.15 | -1.43 | -3.04 | -0.34 | 454 |
| 20261226/05 | 20 | 16 | 4.33 | -1.70 | 2.63 | 0.06 | -1.32 | 410 |
| 20261226/06 | 21 | 13 | 4.08 | 5.76 | 9.85 | 7.42 | -0.15 | 453 |
| 20261226/07 | 20 | 37 | 4.39 | -7.46 | -3.07 | -5.67 | -1.55 | 346 |
| 20261226/08 | 22 | 17 | 1.88 | 6.80 | 8.68 | 7.54 | -1.24 | 328 |
| 20261226/09 | 19 | 7 | 1.93 | 1.60 | 3.54 | 2.31 | -0.39 | 455 |
| 20261226/09 | 20 | 3 | 0.77 | -0.05 | 0.71 | 0.22 | -0.11 | 306 |
| 20261226/10 | 20 | 12 | 2.85 | -5.11 | -2.26 | -3.93 | -1.09 | 446 |
| 20261226/11 | 21 | 5 | 1.98 | 13.15 | 15.12 | 13.88 | +0.80 | 430 |
| 20261226/12 | 22 | 9 | 1.83 | -47.07 | -45.23 | -46.39 | -7.37 | 529 |
| 20261226/13 | 21 | 23 | 2.68 | -1.02 | 1.66 | 0.11 | -2.67 | 300 |
| 20261226/14 | 24 | 14 | 3.23 | 9.02 | 12.24 | 10.46 | +1.15 | 260 |
| 20261226/15 | 23 | 0 | 0.42 | -6.47 | -6.04 | -6.30 | +nan | 254 |
| 20261226/15 | 23 | 3 | 2.79 | -0.18 | 2.61 | 0.97 | -0.60 | 277 |
| 20261226/16 | 24 | 14 | 2.17 | 9.90 | 12.06 | 10.83 | -1.72 | 383 |
| 20261226/17 | 25 | 19 | 3.40 | 7.38 | 10.78 | 8.83 | -0.16 | 491 |
| 20261226/18 | 22 | 9 | 2.37 | -12.95 | -10.58 | -11.88 | -0.20 | 529 |
| 20261226/19 | 21 | 24 | 2.66 | 9.28 | 11.94 | 10.38 | +0.12 | 204 |
| 20261226/20 | 23 | 2 | 1.15 | -0.07 | 1.08 | 0.41 | +0.25 | 247 |
| 20261226/23 | 25 | 8 | 1.38 | 0.94 | 2.32 | 1.50 | +0.30 | 329 |
| 20261227/00 | 24 | 12 | 1.98 | -0.92 | 1.06 | -0.21 | -2.39 | 332 |
| 20261227/01 | 24 | 1 | 2.31 | 5.30 | 7.61 | 5.89 | +0.50 | 341 |
| 20261227/02 | 25 | 5 | 1.93 | -3.40 | -1.46 | -2.50 | -0.89 | 276 |
| 20261227/03 | 25 | 12 | 2.96 | 3.82 | 6.77 | 4.97 | -0.94 | 280 |
| 20261227/04 | 24 | 3 | 1.89 | -1.59 | 0.31 | -1.07 | +0.50 | 267 |
| 20261227/04 | 25 | 1 | 1.04 | 1.07 | 2.11 | 1.48 | +0.50 | 265 |
| 20261227/05 | 24 | 7 | 2.24 | -2.02 | 0.23 | -1.16 | -0.06 | 211 |
| 20261227/06 | 25 | 2 | 2.16 | -2.93 | -0.78 | -2.25 | -1.38 | 191 |
| 20261227/07 | 25 | 2 | 2.09 | 1.46 | 3.54 | 2.39 | +1.77 | 215 |
| 20261227/08 | 25 | 5 | 3.57 | -1.48 | 2.08 | 0.21 | -0.75 | 255 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.62 | -32.00 | -29.38 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.94 | -30.40 | -26.46 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.38 | -28.28 | -24.90 |
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 7.21 | -28.65 | -21.44 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.37 | -34.76 | -20.39 |
| Will Trump veto the chip export bill? | 14.94 | -34.37 | -19.44 |
| US strike on Cuba by December 31? | 6.13 | -25.48 | -19.35 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 9.31 | 5.09 | 14.41 |
| US x Iran effective ceasefire continues through December 25, 2026? | 4.44 | 10.41 | 14.86 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 8.22 | 10.12 | 18.34 |
| US x Cuba military clash in 2026? | 6.31 | 15.49 | 21.80 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.58 | 32.14 | 36.73 |
| O/U 7.5 Rounds | 26.34 | 17.40 | 43.74 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 31.73 | 15.05 | 46.78 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.34 | 46.28 | 65.62 |