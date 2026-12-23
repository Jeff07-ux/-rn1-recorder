# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 22 (22.1 h of data).
- **Reward:** $63.81 (pessimistic $19.69, optimistic $76.39).
- **Fill PnL** (marked to mid): $-25.48 on 109 fills, $2,712 traded.
- **Net:** $38.32, pessimistic $-5.79. That is about $42 per day (pessimistic $-6).
- **Hours with a positive net:** 15 of 22.

- **Open inventory now:** $464.26 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $29.77, pessimistic $-14.34. Inventory at liquidation $455.71 against $464.26 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +1.92% (pessimistic -0.29%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 22 (22.1 h of data).
- **Reward:** $63.81 (pessimistic $19.69, optimistic $76.39).
- **Fill PnL** (marked to mid): $-25.48 on 109 fills, $2,712 traded.
- **Net:** $38.32, pessimistic $-5.79. That is about $42 per day (pessimistic $-6).
- **Hours with a positive net:** 15 of 22.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/03 | 18 | 2 | 2.00 | -2.06 | -0.07 | -1.21 | -4.60 | 90 |
| 20261222/04 | 20 | 5 | 2.05 | -2.87 | -0.83 | -2.16 | -1.45 | 181 |
| 20261222/05 | 19 | 1 | 2.33 | 0.20 | 2.54 | 0.93 | +1.50 | 182 |
| 20261222/06 | 17 | 0 | 5.35 | -1.05 | 4.30 | 0.27 | +nan | 181 |
| 20261222/07 | 21 | 2 | 3.90 | 0.43 | 4.33 | 1.82 | -0.35 | 274 |
| 20261222/08 | 18 | 1 | 4.04 | -0.28 | 3.75 | 1.05 | +0.50 | 274 |
| 20261222/09 | 19 | 2 | 2.03 | -1.65 | 0.38 | -0.93 | +0.50 | 280 |
| 20261222/10 | 18 | 9 | 2.28 | -11.22 | -8.94 | -10.50 | -0.36 | 345 |
| 20261222/11 | 17 | 1 | 2.11 | -0.56 | 1.54 | 0.01 | -0.40 | 374 |
| 20261222/12 | 17 | 0 | 2.63 | -0.16 | 2.47 | 0.46 | +nan | 372 |
| 20261222/13 | 17 | 5 | 1.83 | -5.13 | -3.30 | -4.61 | +0.00 | 640 |
| 20261222/14 | 13 | 4 | 0.82 | 0.81 | 1.63 | 1.13 | +0.45 | 456 |
| 20261222/15 | 14 | 5 | 1.34 | 1.30 | 2.63 | 1.86 | +0.53 | 358 |
| 20261222/16 | 19 | 8 | 3.94 | -7.27 | -3.33 | -5.87 | -0.48 | 632 |
| 20261222/17 | 19 | 1 | 3.67 | -5.56 | -1.88 | -4.26 | -0.00 | 449 |
| 20261222/18 | 21 | 14 | 4.78 | 7.24 | 12.02 | 8.61 | -0.18 | 452 |
| 20261222/19 | 16 | 4 | 2.10 | -0.38 | 1.71 | 0.33 | +0.46 | 444 |
| 20261222/20 | 17 | 2 | 2.92 | 2.65 | 5.56 | 3.64 | +0.45 | 457 |
| 20261222/21 | 17 | 23 | 2.63 | -2.20 | 0.42 | -1.37 | -1.06 | 438 |
| 20261222/22 | 16 | 4 | 5.79 | 3.73 | 9.52 | 4.70 | +0.56 | 445 |
| 20261222/23 | 18 | 0 | 2.47 | -3.54 | -1.06 | -2.80 | +nan | 439 |
| 20261223/00 | 18 | 16 | 2.81 | 2.09 | 4.90 | 3.08 | -0.05 | 464 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 1.04 | -6.75 | -5.71 |
| US x Iran effective ceasefire continues through December 25, 2026? | 1.74 | -5.80 | -4.06 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.57 | -4.50 | -3.93 |
| Will Catherine Pollard be the interim UN Secretary-General? | 0.91 | -4.57 | -3.66 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 4.77 | -6.61 | -1.83 |
| Cloudflare warning details published by December 31, 2026? | 0.15 | -0.78 | -0.63 |
| Will Mexico’s November unemployment rate be between 3.1% and 3.2%? | 0.22 | -0.30 | -0.08 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will the average Ornn H100 rental price in December 2026 be above $2.70? | 1.64 | 0.00 | 1.64 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 1.77 | 0.00 | 1.77 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 0.77 | 1.05 | 1.82 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.20 | 0.00 | 2.20 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 3.64 | 0.46 | 4.10 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 9.88 | -5.51 | 4.37 |
| Will Miloš Pavlović (former dean of FDU) be the next Prime Minister of Serbia? | 0.65 | 5.39 | 6.04 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 5.04 | 4.58 | 9.62 |