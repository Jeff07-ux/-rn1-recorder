# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 100 (100.6 h of data).
- **Reward:** $96.16 (pessimistic $30.44, optimistic $107.87).
- **Fill PnL** (marked to mid): $-37.42 on 178 fills, $3,643 traded.
- **Net:** $58.74, pessimistic $-6.98. That is about $14 per day (pessimistic $-2).
- **Hours with a positive net:** 75 of 100.

- **Open inventory now:** $246.63 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $57.72, pessimistic $-8.00. Inventory at liquidation $245.61 against $246.63 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +11.75% (pessimistic -1.40%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $22.25 (pessimistic $8.47, optimistic $26.27).
- **Fill PnL** (marked to mid): $-11.61 on 75 fills, $1,446 traded.
- **Net:** $10.64, pessimistic $-3.14. That is about $11 per day (pessimistic $-3).
- **Hours with a positive net:** 20 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/10 | 4 | 0 | 0.01 | -2.42 | -2.42 | -2.42 | +nan | 215 |
| 20261224/11 | 4 | 0 | 0.21 | -0.15 | 0.06 | -0.07 | +nan | 214 |
| 20261224/12 | 5 | 0 | 0.35 | 0.27 | 0.62 | 0.34 | +nan | 215 |
| 20261224/13 | 4 | 0 | 0.13 | 0.97 | 1.10 | 1.02 | +nan | 216 |
| 20261224/14 | 5 | 0 | 0.53 | -0.01 | 0.51 | 0.08 | +nan | 216 |
| 20261224/15 | 5 | 0 | 1.74 | -0.19 | 1.55 | 0.42 | +nan | 215 |
| 20261224/16 | 5 | 1 | 1.93 | 2.21 | 4.15 | 2.53 | -0.25 | 311 |
| 20261224/17 | 4 | 0 | 0.19 | 1.56 | 1.74 | 1.64 | +nan | 312 |
| 20261224/18 | 4 | 1 | 0.10 | -1.80 | -1.70 | -1.77 | +0.90 | 303 |
| 20261224/19 | 2 | 0 | 0.00 | -0.18 | -0.18 | -0.18 | +nan | 303 |
| 20261224/20 | 3 | 0 | 0.18 | -0.30 | -0.12 | -0.21 | +nan | 302 |
| 20261224/21 | 3 | 0 | 0.02 | 0.73 | 0.76 | 0.74 | +nan | 302 |
| 20261224/22 | 3 | 4 | 1.47 | 0.64 | 2.12 | 0.86 | +2.64 | 204 |
| 20261224/23 | 3 | 0 | 1.72 | 0.00 | 1.72 | 0.34 | +nan | 204 |
| 20261225/00 | 2 | 0 | 0.62 | -0.13 | 0.49 | 0.07 | +nan | 184 |
| 20261225/01 | 3 | 3 | 1.23 | -1.52 | -0.29 | -1.05 | -9.72 | 216 |
| 20261225/02 | 4 | 0 | 1.92 | 1.15 | 3.06 | 1.25 | +nan | 218 |
| 20261225/03 | 4 | 0 | 1.65 | 0.09 | 1.74 | 0.17 | +nan | 218 |
| 20261225/04 | 4 | 0 | 1.30 | 0.18 | 1.48 | 0.27 | +nan | 218 |
| 20261225/05 | 4 | 0 | 0.24 | 0.11 | 0.35 | 0.17 | +nan | 218 |
| 20261225/06 | 3 | 1 | 0.19 | -0.00 | 0.19 | 0.07 | +0.20 | 208 |
| 20261225/07 | 4 | 0 | 0.28 | -0.17 | 0.11 | -0.05 | +nan | 208 |
| 20261225/08 | 3 | 3 | 0.11 | 0.88 | 0.99 | 0.93 | -1.18 | 255 |
| 20261225/09 | 5 | 8 | 0.28 | 2.53 | 2.81 | 2.61 | +0.88 | 254 |
| 20261225/10 | 4 | 2 | 0.13 | 0.48 | 0.61 | 0.54 | +0.00 | 208 |
| 20261225/11 | 4 | 0 | 0.27 | -0.01 | 0.26 | 0.10 | +nan | 208 |
| 20261225/12 | 4 | 0 | 0.66 | 0.01 | 0.67 | 0.28 | +nan | 208 |
| 20261225/13 | 4 | 0 | 0.41 | 0.09 | 0.49 | 0.23 | +nan | 208 |
| 20261225/14 | 2 | 0 | 0.09 | -0.00 | 0.09 | 0.04 | +nan | 208 |
| 20261225/18 | 5 | 0 | 1.04 | -0.25 | 0.79 | 0.36 | +nan | 208 |
| 20261225/19 | 4 | 0 | 0.58 | 0.15 | 0.74 | 0.30 | +nan | 208 |
| 20261225/20 | 3 | 2 | 0.09 | 0.27 | 0.36 | 0.31 | +0.60 | 278 |
| 20261225/21 | 4 | 0 | 0.58 | 0.51 | 1.09 | 0.68 | +nan | 278 |
| 20261225/22 | 4 | 8 | 0.79 | -18.80 | -18.01 | -18.58 | -0.78 | 207 |
| 20261225/23 | 4 | 2 | 0.16 | 0.92 | 1.07 | 0.95 | +0.85 | 184 |
| 20261226/00 | 4 | 6 | 2.35 | -8.47 | -6.12 | -7.74 | -1.86 | 353 |
| 20261226/01 | 4 | 10 | 1.26 | 2.93 | 4.19 | 3.45 | -2.48 | 219 |
| 20261226/02 | 5 | 0 | 4.76 | -0.58 | 4.18 | 1.62 | +nan | 219 |
| 20261226/03 | 5 | 3 | 1.25 | 0.38 | 1.63 | 1.04 | -0.94 | 196 |
| 20261226/04 | 7 | 4 | 0.76 | 0.07 | 0.83 | 0.31 | -0.25 | 286 |
| 20261226/05 | 7 | 7 | 0.32 | -1.05 | -0.73 | -0.90 | -0.41 | 195 |
| 20261226/06 | 8 | 1 | 2.39 | 2.68 | 5.07 | 3.30 | -0.10 | 191 |
| 20261226/07 | 7 | 1 | 0.53 | 2.40 | 2.93 | 2.60 | -2.20 | 188 |
| 20261226/08 | 7 | 2 | 1.21 | 3.28 | 4.49 | 3.62 | +0.22 | 146 |
| 20261226/09 | 6 | 23 | 0.15 | 5.09 | 5.23 | 5.14 | -1.04 | 147 |
| 20261226/10 | 7 | 1 | 0.97 | 0.16 | 1.13 | 0.53 | +2.00 | 153 |
| 20261226/11 | 7 | 0 | 1.11 | -0.16 | 0.95 | 0.25 | +nan | 153 |
| 20261226/12 | 8 | 3 | 0.40 | -1.70 | -1.30 | -1.56 | -1.29 | 247 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 4.22 | -21.27 | -17.04 |
| Will Artemis III launch by June 30, 2027? | 0.22 | -6.00 | -5.78 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 3.84 | -9.44 | -5.59 |
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 1.44 | -4.56 | -3.12 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.76 | -3.00 | -2.24 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.02 | -0.08 | -0.06 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will Trump veto the chip export bill? | 0.29 | 3.79 | 4.08 |
| Will Take-Two report between 30 million and 33 million GTA VI units sold before  | 4.48 | 0.00 | 4.48 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 5.06 | 0.00 | 5.06 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 4.76 | 0.70 | 5.46 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.38 | 0.49 | 5.87 |
| Will the U.S. invade Cuba in 2026? | 0.27 | 7.42 | 7.69 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 8.62 | 0.00 | 8.62 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.69 | 0.54 | 12.23 |