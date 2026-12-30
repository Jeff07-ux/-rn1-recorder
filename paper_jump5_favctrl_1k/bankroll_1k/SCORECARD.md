# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 248 (214.2 h of data).
- **Reward:** $1,041.50 (pessimistic $437.71, optimistic $1,444.14).
- **Fill PnL** (marked to mid): $-677.04 on 2,615 fills, $49,392 traded.
- **Net:** $364.45, pessimistic $-239.34. That is about $41 per day (pessimistic $-27).
- **Hours with a positive net:** 149 of 248.

- **Open inventory now:** $471.03 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $339.96, pessimistic $-263.83. Inventory at liquidation $446.54 against $471.03 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +36.45% (pessimistic -23.93%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $66.80 (pessimistic $26.82, optimistic $93.40).
- **Fill PnL** (marked to mid): $-92.23 on 189 fills, $4,459 traded.
- **Net:** $-25.43, pessimistic $-65.40. That is about $-29 per day (pessimistic $-74).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261228/21 | 24 | 9 | 5.66 | -9.34 | -3.68 | -7.10 | -2.32 | 405 |
| 20261228/22 | 21 | 8 | 7.56 | -3.10 | 4.46 | 0.18 | -0.10 | 517 |
| 20261228/23 | 21 | 5 | 5.08 | 0.70 | 5.78 | 2.76 | -3.50 | 529 |
| 20261229/00 | 21 | 7 | 3.16 | 1.01 | 4.17 | 2.17 | +0.53 | 591 |
| 20261229/00 | 21 | 1 | 0.85 | 0.65 | 1.51 | 0.97 | -0.00 | 582 |
| 20261229/01 | 20 | 7 | 3.01 | -12.83 | -9.81 | -11.74 | -2.63 | 520 |
| 20261229/02 | 19 | 16 | 3.66 | 2.50 | 6.17 | 4.06 | +0.05 | 454 |
| 20261229/03 | 21 | 5 | 3.36 | 4.81 | 8.17 | 6.17 | +0.37 | 522 |
| 20261229/04 | 23 | 45 | 21.91 | -1.31 | 20.60 | 7.16 | -0.54 | 519 |
| 20261229/05 | 23 | 5 | 12.46 | -3.78 | 8.68 | 0.96 | +0.49 | 520 |
| 20261229/05 | 24 | 0 | 0.25 | 0.26 | 0.51 | 0.37 | +nan | 521 |
| 20261229/06 | 23 | 5 | 2.98 | -0.98 | 2.00 | -0.26 | +0.05 | 473 |
| 20261229/07 | 23 | 16 | 8.29 | 1.55 | 9.84 | 4.63 | +0.11 | 420 |
| 20261229/08 | 24 | 3 | 5.63 | -4.23 | 1.40 | -1.99 | -0.41 | 334 |
| 20261229/09 | 26 | 5 | 2.00 | -5.28 | -3.27 | -4.58 | +0.08 | 350 |
| 20261229/10 | 27 | 0 | 3.60 | -4.52 | -0.93 | -3.19 | +nan | 345 |
| 20261229/11 | 27 | 2 | 1.06 | -7.30 | -6.23 | -6.91 | -0.25 | 320 |
| 20261229/18 | 18 | 11 | 1.37 | 1.43 | 2.79 | 1.93 | +0.61 | 393 |
| 20261229/19 | 22 | 3 | 2.24 | -4.70 | -2.46 | -3.84 | -0.40 | 324 |
| 20261229/20 | 24 | 9 | 4.12 | 5.67 | 9.79 | 7.23 | -0.53 | 302 |
| 20261229/21 | 24 | 5 | 3.37 | -5.67 | -2.30 | -4.35 | -1.67 | 320 |
| 20261229/22 | 22 | 2 | 1.93 | -0.13 | 1.79 | 0.54 | +1.50 | 323 |
| 20261229/23 | 23 | 5 | 1.30 | -0.43 | 0.87 | 0.06 | -0.29 | 399 |
| 20261229/23 | 23 | 2 | 1.21 | -0.78 | 0.44 | -0.34 | +0.75 | 373 |
| 20261230/00 | 23 | 3 | 3.35 | -15.96 | -12.61 | -14.61 | -2.85 | 368 |
| 20261230/01 | 23 | 17 | 3.43 | -13.91 | -10.48 | -12.61 | -0.81 | 445 |
| 20261230/02 | 23 | 7 | 2.12 | 1.33 | 3.45 | 2.06 | -0.36 | 417 |
| 20261230/03 | 21 | 3 | 3.64 | 2.10 | 5.74 | 3.49 | -0.08 | 347 |
| 20261230/04 | 23 | 13 | 4.98 | 9.51 | 14.49 | 11.45 | -1.29 | 388 |
| 20261230/04 | 23 | 0 | 0.14 | 0.00 | 0.14 | 0.06 | +nan | 388 |
| 20261230/05 | 23 | 6 | 3.37 | -4.40 | -1.04 | -3.20 | -1.67 | 396 |
| 20261230/06 | 24 | 2 | 2.11 | -0.86 | 1.25 | -0.10 | +0.81 | 481 |
| 20261230/07 | 23 | 7 | 1.45 | 13.71 | 15.16 | 14.23 | -1.70 | 383 |
| 20261230/08 | 25 | 11 | 2.99 | -9.40 | -6.41 | -8.31 | -0.41 | 363 |
| 20261230/09 | 24 | 2 | 3.62 | -4.72 | -1.10 | -3.24 | -0.50 | 434 |
| 20261230/10 | 22 | 1 | 0.85 | -4.26 | -3.41 | -3.96 | -0.50 | 399 |
| 20261230/10 | 23 | 0 | 1.26 | 1.96 | 3.22 | 2.39 | +nan | 401 |
| 20261230/11 | 22 | 5 | 2.50 | -19.72 | -17.22 | -18.73 | -1.79 | 398 |
| 20261230/12 | 23 | 23 | 2.99 | -1.81 | 1.19 | -0.74 | +0.25 | 369 |
| 20261230/13 | 22 | 8 | 1.83 | 5.94 | 7.77 | 6.55 | -2.31 | 447 |
| 20261230/14 | 23 | 2 | 2.46 | -0.53 | 1.93 | 0.38 | +0.50 | 418 |
| 20261230/15 | 23 | 8 | 1.25 | 12.02 | 13.27 | 12.48 | -0.27 | 452 |
| 20261230/15 | 23 | 3 | 0.26 | -4.83 | -4.57 | -4.73 | +0.26 | 421 |
| 20261230/16 | 23 | 15 | 5.55 | -30.98 | -25.43 | -28.38 | -1.35 | 431 |
| 20261230/17 | 23 | 27 | 6.09 | -18.70 | -12.61 | -15.85 | -1.88 | 401 |
| 20261230/18 | 20 | 3 | 3.75 | -5.02 | -1.26 | -3.28 | +0.49 | 495 |
| 20261230/19 | 20 | 4 | 3.27 | 6.95 | 10.22 | 8.34 | -1.82 | 532 |
| 20261230/20 | 20 | 19 | 3.54 | -10.65 | -7.11 | -9.11 | -2.07 | 471 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.33 | -32.00 | -28.67 |
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.25 | -28.40 | -24.15 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.27 | -28.28 | -24.01 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.80 | -28.65 | -19.85 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 6.60 | -25.54 | -18.94 |
| Will Magnus Carlsen win the 2026 FIDE World Blitz Open Championship? | 1.88 | -17.07 | -15.18 |
| Will Donald Trump publicly insult Thomas Massie by January 31, 2027? | 1.00 | -16.00 | -15.00 |
| Will there be no next Grok model (4.8+) release by December 31, 2026? | 2.60 | 26.59 | 29.19 |
| US x Cuba military clash in 2026? | 9.58 | 24.42 | 34.00 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 34.93 | -0.31 | 34.62 |
| O/U 7.5 Rounds | 25.72 | 17.75 | 43.47 |
| Will 4 Jensen Huang affairs be reported by December 31? | 24.57 | 19.38 | 43.95 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 21.30 | 25.45 | 46.75 |
| Will Magnus Carlsen win the 2026 FIDE World Rapid Open Championship? | 7.57 | 40.83 | 48.40 |
| Israel x Iran ceasefire continues through January 31, 2027? | 3.43 | 57.71 | 61.14 |