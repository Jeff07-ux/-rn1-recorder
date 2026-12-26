# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 92 (92.5 h of data).
- **Reward:** $89.09 (pessimistic $28.16, optimistic $99.49).
- **Fill PnL** (marked to mid): $-48.12 on 140 fills, $2,782 traded.
- **Net:** $40.97, pessimistic $-19.95. That is about $11 per day (pessimistic $-5).
- **Hours with a positive net:** 69 of 92.

- **Open inventory now:** $285.62 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $38.83, pessimistic $-22.09. Inventory at liquidation $283.48 against $285.62 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +8.19% (pessimistic -3.99%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $21.13 (pessimistic $6.82, optimistic $20.64).
- **Fill PnL** (marked to mid): $-17.53 on 49 fills, $778 traded.
- **Net:** $3.60, pessimistic $-10.71. That is about $4 per day (pessimistic $-11).
- **Hours with a positive net:** 22 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/23 | 5 | 0 | 0.46 | -0.14 | 0.32 | -0.05 | +nan | 228 |
| 20261224/00 | 5 | 0 | 2.63 | -1.43 | 1.20 | -0.24 | +nan | 220 |
| 20261224/01 | 5 | 0 | 0.89 | 0.00 | 0.89 | 0.38 | +nan | 220 |
| 20261224/02 | 5 | 0 | 0.43 | 0.12 | 0.55 | 0.28 | +nan | 221 |
| 20261224/03 | 5 | 0 | 1.45 | -0.12 | 1.33 | 0.48 | +nan | 220 |
| 20261224/04 | 5 | 0 | 0.28 | -0.04 | 0.24 | 0.07 | +nan | 220 |
| 20261224/05 | 5 | 0 | 0.61 | -3.00 | -2.39 | -2.87 | +nan | 217 |
| 20261224/06 | 5 | 0 | 1.66 | -0.43 | 1.23 | 0.16 | +nan | 217 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 4.22 | -21.27 | -17.04 |
| Will Artemis III launch by June 30, 2027? | 0.22 | -6.00 | -5.78 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 3.84 | -9.44 | -5.59 |
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 1.44 | -6.90 | -5.46 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.76 | -3.00 | -2.24 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.02 | -0.08 | -0.06 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.02 | 0.00 | 0.02 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 3.30 | 0.00 | 3.30 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.38 | -1.77 | 3.61 |
| Will Trump veto the chip export bill? | 0.29 | 3.79 | 4.08 |
| Will Take-Two report between 30 million and 33 million GTA VI units sold before  | 4.48 | 0.00 | 4.48 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 5.06 | 0.00 | 5.06 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 4.76 | 0.70 | 5.46 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 8.62 | 0.00 | 8.62 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.69 | 0.54 | 12.23 |