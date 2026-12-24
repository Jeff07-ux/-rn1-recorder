# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 61 (61.4 h of data).
- **Reward:** $62.71 (pessimistic $20.02, optimistic $73.88).
- **Fill PnL** (marked to mid): $-29.84 on 84 fills, $1,943 traded.
- **Net:** $32.87, pessimistic $-9.81. That is about $13 per day (pessimistic $-4).
- **Hours with a positive net:** 43 of 61.

- **Open inventory now:** $302.76 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $30.89, pessimistic $-11.79. Inventory at liquidation $300.78 against $302.76 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +6.57% (pessimistic -1.96%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.2 h of data).
- **Reward:** $22.62 (pessimistic $7.92, optimistic $24.79).
- **Fill PnL** (marked to mid): $-5.32 on 2 fills, $93 traded.
- **Net:** $17.31, pessimistic $2.60. That is about $17 per day (pessimistic $3).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/16 | 6 | 8 | 1.14 | -9.66 | -8.52 | -9.16 | -0.44 | 262 |
| 20261222/17 | 7 | 1 | 0.57 | -2.45 | -1.88 | -2.22 | -1.00 | 173 |
| 20261222/18 | 5 | 12 | 2.68 | 6.35 | 9.03 | 7.10 | -0.60 | 168 |
| 20261222/19 | 4 | 4 | 1.24 | -0.33 | 0.90 | 0.10 | +0.46 | 174 |
| 20261222/20 | 4 | 2 | 1.92 | 0.75 | 2.67 | 1.45 | +0.45 | 185 |
| 20261222/21 | 5 | 15 | 1.21 | -6.98 | -5.77 | -6.62 | -1.56 | 165 |
| 20261222/22 | 4 | 4 | 4.74 | 4.03 | 8.77 | 4.67 | +0.56 | 172 |
| 20261222/23 | 5 | 0 | 1.37 | -2.94 | -1.57 | -2.51 | +nan | 167 |
| 20261223/00 | 5 | 6 | 0.81 | 0.29 | 1.09 | 0.62 | +0.14 | 187 |
| 20261223/01 | 5 | 0 | 0.86 | -0.73 | 0.13 | -0.38 | +nan | 182 |
| 20261223/02 | 6 | 0 | 0.37 | -0.18 | 0.19 | -0.02 | +nan | 182 |
| 20261223/03 | 5 | 0 | 0.26 | 0.53 | 0.79 | 0.62 | +nan | 183 |
| 20261223/04 | 5 | 5 | 0.69 | -5.92 | -5.23 | -5.71 | -5.25 | 183 |
| 20261223/05 | 5 | 1 | 1.72 | 1.14 | 2.87 | 1.39 | -0.90 | 94 |
| 20261223/06 | 6 | 4 | 0.87 | 1.36 | 2.23 | 1.59 | -2.02 | 39 |
| 20261223/07 | 5 | 3 | 1.22 | 2.61 | 3.83 | 2.98 | -0.40 | 39 |
| 20261223/08 | 5 | 3 | 1.09 | -2.24 | -1.15 | -1.96 | -0.65 | 136 |
| 20261223/09 | 6 | 0 | 1.20 | -1.58 | -0.37 | -1.09 | +nan | 134 |
| 20261223/10 | 6 | 1 | 0.46 | -1.30 | -0.84 | -1.11 | -1.70 | 226 |
| 20261223/11 | 6 | 0 | 0.80 | 0.77 | 1.56 | 0.96 | +nan | 227 |
| 20261223/12 | 5 | 0 | 0.30 | 1.87 | 2.17 | 2.00 | +nan | 229 |
| 20261223/13 | 5 | 1 | 0.32 | -4.64 | -4.33 | -4.51 | +0.35 | 224 |
| 20261223/14 | 6 | 0 | 0.19 | 4.01 | 4.19 | 4.08 | +nan | 228 |
| 20261223/15 | 6 | 0 | 0.26 | 0.32 | 0.59 | 0.41 | +nan | 229 |
| 20261223/16 | 6 | 0 | 0.24 | 0.25 | 0.49 | 0.34 | +nan | 229 |
| 20261223/17 | 6 | 0 | 0.21 | -0.27 | -0.06 | -0.20 | +nan | 229 |
| 20261223/18 | 7 | 0 | 0.16 | -0.09 | 0.07 | -0.05 | +nan | 229 |
| 20261223/19 | 6 | 0 | 0.50 | -0.13 | 0.38 | 0.07 | +nan | 229 |
| 20261223/20 | 6 | 0 | 0.06 | -0.39 | -0.33 | -0.37 | +nan | 228 |
| 20261223/21 | 6 | 0 | 4.74 | -0.43 | 4.31 | 1.27 | +nan | 228 |
| 20261223/22 | 6 | 0 | 3.12 | 0.35 | 3.47 | 1.58 | +nan | 228 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Artemis III launch by June 30, 2027? | 0.22 | -6.00 | -5.78 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 3.84 | -9.44 | -5.59 |
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 1.44 | -6.90 | -5.46 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.62 | -3.00 | -2.38 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.02 | -0.08 | -0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.02 | 0.00 | 0.02 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 1.50 | 0.00 | 1.50 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.57 | 0.00 | 1.57 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 6.33 | -3.40 | 2.93 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 3.30 | 0.00 | 3.30 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 5.06 | 0.00 | 5.06 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 4.76 | 0.70 | 5.46 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 8.62 | 0.00 | 8.62 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.69 | -0.71 | 10.98 |