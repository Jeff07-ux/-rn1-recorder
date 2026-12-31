# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 270 (233.5 h of data).
- **Reward:** $1,183.16 (pessimistic $492.49, optimistic $1,643.42).
- **Fill PnL** (marked to mid): $-802.64 on 2,941 fills, $58,066 traded.
- **Net:** $380.52, pessimistic $-310.15. That is about $39 per day (pessimistic $-32).
- **Hours with a positive net:** 159 of 270.

- **Open inventory now:** $423.09 across 26 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $370.28, pessimistic $-320.39. Inventory at liquidation $412.85 against $423.09 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +38.05% (pessimistic -31.02%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 31 markets with about $3,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $124.67 (pessimistic $52.67, optimistic $167.20).
- **Fill PnL** (marked to mid): $-147.14 on 402 fills, $8,330 traded.
- **Net:** $-22.46, pessimistic $-94.47. That is about $-25 per day (pessimistic $-107).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/23 | 22 | 4 | 1.56 | -4.22 | -2.66 | -3.57 | -0.48 | 276 |
| 20261229/23 | 22 | 3 | 1.39 | -2.61 | -1.22 | -2.11 | +0.17 | 365 |
| 20261230/00 | 21 | 2 | 3.09 | -16.36 | -13.27 | -15.03 | -3.50 | 335 |
| 20261230/01 | 21 | 13 | 4.35 | -3.78 | 0.57 | -2.19 | -0.57 | 373 |
| 20261230/02 | 21 | 9 | 3.32 | 1.01 | 4.33 | 2.16 | -0.69 | 416 |
| 20261230/03 | 20 | 9 | 5.24 | 4.86 | 10.11 | 6.89 | -0.41 | 366 |
| 20261230/04 | 22 | 12 | 5.30 | 11.37 | 16.67 | 13.47 | -0.85 | 288 |
| 20261230/04 | 24 | 0 | 0.18 | 0.00 | 0.18 | 0.07 | +nan | 288 |
| 20261230/05 | 24 | 6 | 4.65 | -5.93 | -1.28 | -4.17 | -1.67 | 295 |
| 20261230/06 | 25 | 1 | 3.91 | -3.17 | 0.74 | -1.59 | +1.50 | 283 |
| 20261230/07 | 24 | 6 | 2.75 | 4.17 | 6.92 | 5.21 | -3.04 | 273 |
| 20261230/08 | 26 | 7 | 5.36 | 4.51 | 9.87 | 6.71 | -0.33 | 276 |
| 20261230/09 | 25 | 0 | 4.18 | -3.69 | 0.49 | -1.96 | +nan | 273 |
| 20261230/10 | 23 | 1 | 0.81 | -0.44 | 0.37 | -0.17 | -0.50 | 289 |
| 20261230/10 | 24 | 4 | 1.96 | -1.40 | 0.55 | -0.68 | +0.03 | 288 |
| 20261230/11 | 26 | 6 | 2.99 | -12.59 | -9.61 | -11.46 | -3.91 | 395 |
| 20261230/12 | 26 | 18 | 3.80 | -4.19 | -0.40 | -2.72 | +0.41 | 374 |
| 20261230/13 | 23 | 10 | 2.56 | -8.07 | -5.51 | -7.10 | -1.91 | 437 |
| 20261230/14 | 22 | 5 | 2.93 | 10.10 | 13.02 | 11.30 | -0.34 | 395 |
| 20261230/15 | 24 | 8 | 1.29 | 10.26 | 11.55 | 10.72 | -0.66 | 442 |
| 20261230/15 | 23 | 0 | 0.30 | -4.60 | -4.29 | -4.49 | +nan | 437 |
| 20261230/16 | 22 | 2 | 3.64 | -7.08 | -3.45 | -5.59 | -0.07 | 352 |
| 20261230/17 | 23 | 6 | 3.30 | 4.82 | 8.12 | 6.11 | +0.22 | 363 |
| 20261230/18 | 23 | 6 | 4.69 | 1.41 | 6.11 | 3.49 | +0.04 | 301 |
| 20261230/19 | 23 | 0 | 2.53 | -1.79 | 0.74 | -0.95 | +nan | 299 |
| 20261230/20 | 24 | 10 | 4.03 | -19.59 | -15.55 | -18.07 | -1.71 | 431 |
| 20261230/21 | 22 | 2 | 0.86 | 6.45 | 7.31 | 6.83 | -0.75 | 381 |
| 20261231/00 | 20 | 48 | 2.47 | -56.72 | -54.25 | -55.63 | +0.13 | 402 |
| 20261231/01 | 22 | 9 | 3.74 | -14.58 | -10.84 | -12.99 | -2.07 | 467 |
| 20261231/02 | 22 | 13 | 3.98 | 2.72 | 6.70 | 4.41 | +0.60 | 503 |
| 20261231/03 | 21 | 9 | 4.03 | 4.41 | 8.44 | 6.12 | +0.33 | 470 |
| 20261231/04 | 23 | 9 | 6.92 | 2.53 | 9.45 | 5.27 | +0.14 | 362 |
| 20261231/05 | 22 | 29 | 8.30 | 0.60 | 8.89 | 4.11 | +0.12 | 412 |
| 20261231/05 | 22 | 4 | 10.28 | -2.11 | 8.17 | 2.52 | -0.14 | 443 |
| 20261231/06 | 22 | 48 | 18.04 | 13.30 | 31.34 | 22.23 | -0.77 | 256 |
| 20261231/07 | 22 | 18 | 13.60 | -26.24 | -12.64 | -20.74 | -3.12 | 457 |
| 20261231/08 | 22 | 9 | 3.30 | -0.67 | 2.62 | 0.49 | +0.33 | 467 |
| 20261231/09 | 23 | 33 | 5.32 | 2.44 | 7.77 | 4.49 | +0.56 | 470 |
| 20261231/10 | 22 | 27 | 5.67 | -37.42 | -31.74 | -35.10 | -0.36 | 401 |
| 20261231/11 | 0 | 0 | 0.00 | -0.24 | -0.24 | -0.24 | +nan | 370 |
| 20261231/11 | 27 | 21 | 5.03 | 5.66 | 10.68 | 7.72 | -0.85 | 417 |
| 20261231/12 | 26 | 50 | 4.45 | -7.60 | -3.15 | -5.56 | +0.14 | 233 |
| 20261231/13 | 28 | 14 | 4.63 | -5.77 | -1.14 | -3.80 | -0.31 | 256 |
| 20261231/14 | 29 | 1 | 4.71 | 5.77 | 10.49 | 7.48 | +0.50 | 221 |
| 20261231/15 | 28 | 18 | 3.62 | 9.33 | 12.95 | 10.68 | +0.58 | 404 |
| 20261231/16 | 28 | 7 | 1.37 | -18.69 | -17.32 | -18.16 | +0.15 | 471 |
| 20261231/16 | 29 | 12 | 2.89 | 2.34 | 5.23 | 3.46 | -0.22 | 308 |
| 20261231/17 | 31 | 11 | 4.91 | -11.27 | -6.37 | -9.03 | +0.67 | 423 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 31, 2027? | 0.45 | -48.72 | -48.27 |
| Will Trump veto the chip export bill? | 14.20 | -47.90 | -33.70 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.07 | -47.33 | -31.26 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.58 | -38.05 | -25.47 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.68 | -28.40 | -23.72 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.94 | -23.50 | -21.56 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.05 | -30.27 | -20.21 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.85 | -23.94 | -20.09 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 23.46 | 12.26 | 35.72 |
| Will Spider-Man die in Avengers: Doomsday? | 5.58 | 30.25 | 35.83 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 16.64 | 21.91 | 38.55 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.07 | 9.32 | 42.39 |
| O/U 7.5 Rounds | 28.67 | 17.40 | 46.07 |
| Will 4 Jensen Huang affairs be reported by December 31? | 30.00 | 18.70 | 48.70 |
| Will Jake Paul win by decision? | 7.15 | 44.96 | 52.10 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 53.07 | 69.43 | 122.51 |