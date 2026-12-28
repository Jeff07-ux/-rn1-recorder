# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 188 (162.3 h of data).
- **Reward:** $666.53 (pessimistic $280.10, optimistic $927.57).
- **Fill PnL** (marked to mid): $-511.38 on 1,816 fills, $33,907 traded.
- **Net:** $155.15, pessimistic $-231.27. That is about $23 per day (pessimistic $-34).
- **Hours with a positive net:** 109 of 188.

- **Open inventory now:** $337.62 across 18 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $148.77, pessimistic $-237.65. Inventory at liquidation $331.24 against $337.62 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +15.52% (pessimistic -23.13%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $125.65 (pessimistic $54.61, optimistic $153.08).
- **Fill PnL** (marked to mid): $-38.67 on 502 fills, $8,812 traded.
- **Net:** $86.98, pessimistic $15.93. That is about $103 per day (pessimistic $19).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261227/09 | 24 | 7 | 2.26 | 8.14 | 10.41 | 9.08 | -0.43 | 312 |
| 20261227/09 | 23 | 0 | 0.08 | 0.00 | 0.08 | 0.04 | +nan | 312 |
| 20261227/10 | 0 | 0 | 0.00 | -1.50 | -1.50 | -1.50 | +nan | 264 |
| 20261227/10 | 24 | 36 | 3.50 | -5.15 | -1.65 | -3.49 | -1.42 | 226 |
| 20261227/11 | 24 | 36 | 3.71 | 11.04 | 14.74 | 12.55 | -0.03 | 279 |
| 20261227/12 | 24 | 51 | 12.37 | 21.41 | 33.78 | 27.13 | +0.35 | 465 |
| 20261227/13 | 25 | 34 | 7.66 | -0.19 | 7.47 | 2.29 | +0.32 | 302 |
| 20261227/14 | 24 | 19 | 13.08 | 24.12 | 37.20 | 30.09 | -0.37 | 220 |
| 20261227/15 | 24 | 12 | 5.16 | 0.60 | 5.76 | 2.81 | +0.06 | 255 |
| 20261227/15 | 24 | 35 | 10.22 | -11.35 | -1.13 | -6.19 | +1.47 | 337 |
| 20261227/16 | 25 | 44 | 16.41 | 17.76 | 34.17 | 26.83 | -0.35 | 335 |
| 20261227/17 | 26 | 39 | 11.29 | 3.27 | 14.55 | 7.89 | -0.76 | 326 |
| 20261227/18 | 25 | 55 | 8.55 | -97.75 | -89.19 | -94.27 | +0.73 | 306 |
| 20261227/19 | 26 | 32 | 3.84 | -19.48 | -15.63 | -18.38 | -1.45 | 313 |
| 20261227/20 | 25 | 9 | 2.17 | 5.09 | 7.26 | 5.91 | -1.62 | 326 |
| 20261227/20 | 24 | 2 | 0.65 | 0.25 | 0.90 | 0.51 | +0.79 | 324 |
| 20261227/21 | 26 | 5 | 2.41 | 6.14 | 8.55 | 7.05 | +1.17 | 296 |
| 20261227/22 | 27 | 10 | 2.85 | -3.81 | -0.97 | -2.94 | -1.22 | 377 |
| 20261227/23 | 25 | 10 | 1.94 | 0.67 | 2.61 | 1.44 | -1.18 | 382 |
| 20261228/00 | 24 | 22 | 2.61 | -5.35 | -2.74 | -4.40 | -0.99 | 304 |
| 20261228/01 | 23 | 6 | 4.77 | 11.77 | 16.54 | 13.87 | +1.15 | 317 |
| 20261228/02 | 23 | 3 | 0.64 | -0.85 | -0.21 | -0.58 | -1.34 | 304 |
| 20261228/08 | 18 | 25 | 5.40 | 3.33 | 8.73 | 5.11 | -1.19 | 325 |
| 20261228/09 | 20 | 10 | 4.08 | -6.84 | -2.76 | -4.91 | -0.02 | 338 |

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
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 44.32 | -28.64 | 15.67 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 12.38 | 11.24 | 23.62 |
| US x Cuba military clash in 2026? | 8.02 | 19.60 | 27.62 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 17.90 | 13.52 | 31.42 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.58 | 32.14 | 36.73 |
| O/U 7.5 Rounds | 26.34 | 17.40 | 43.74 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 32.99 | 18.05 | 51.04 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.14 | 37.60 | 57.74 |