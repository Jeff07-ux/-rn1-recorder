# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 66 (57.1 h of data).
- **Reward:** $168.81 (pessimistic $69.73, optimistic $238.39).
- **Fill PnL** (marked to mid): $-247.10 on 287 fills, $5,115 traded.
- **Net:** $-78.28, pessimistic $-177.37. That is about $-33 per day (pessimistic $-75).
- **Hours with a positive net:** 31 of 66.

- **Open inventory now:** $180.21 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-81.82, pessimistic $-180.91. Inventory at liquidation $176.67 against $180.21 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -15.66% (pessimistic -35.47%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $69.59 (pessimistic $28.70, optimistic $94.11).
- **Fill PnL** (marked to mid): $-104.12 on 77 fills, $1,214 traded.
- **Net:** $-34.53, pessimistic $-75.42. That is about $-39 per day (pessimistic $-85).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/07 | 5 | 3 | 2.05 | -5.07 | -3.02 | -4.25 | -2.50 | 115 |
| 20261222/08 | 6 | 10 | 2.96 | -7.48 | -4.52 | -6.43 | -0.23 | 233 |
| 20261222/09 | 5 | 0 | 1.31 | -3.04 | -1.73 | -2.59 | +nan | 230 |
| 20261222/10 | 5 | 1 | 0.36 | -7.13 | -6.76 | -6.99 | -1.00 | 266 |
| 20261222/10 | 5 | 3 | 1.53 | 2.34 | 3.88 | 2.96 | -1.50 | 230 |
| 20261222/11 | 5 | 0 | 1.71 | -2.01 | -0.30 | -1.35 | +nan | 222 |
| 20261222/12 | 5 | 8 | 2.46 | -0.44 | 2.02 | 0.66 | +0.72 | 219 |
| 20261222/13 | 5 | 7 | 3.54 | -27.48 | -23.93 | -25.60 | -2.67 | 237 |
| 20261222/14 | 6 | 7 | 2.42 | 7.69 | 10.11 | 8.61 | -0.30 | 229 |
| 20261222/15 | 7 | 0 | 1.09 | -5.13 | -4.04 | -4.73 | +nan | 224 |
| 20261222/15 | 6 | 4 | 1.03 | -12.18 | -11.14 | -11.80 | -5.72 | 349 |
| 20261222/16 | 6 | 9 | 2.94 | 29.70 | 32.64 | 30.97 | -1.58 | 225 |
| 20261222/17 | 7 | 12 | 3.67 | -5.63 | -1.95 | -4.13 | -0.20 | 132 |
| 20261222/18 | 8 | 4 | 4.29 | -7.36 | -3.06 | -5.63 | -1.50 | 231 |
| 20261222/19 | 7 | 11 | 2.69 | 3.57 | 6.26 | 4.58 | -7.05 | 69 |
| 20261222/20 | 9 | 7 | 2.52 | 0.83 | 3.35 | 1.82 | +0.32 | 113 |
| 20261222/20 | 9 | 4 | 0.05 | -3.01 | -2.96 | -3.00 | -3.34 | 125 |
| 20261222/21 | 9 | 17 | 3.11 | 1.20 | 4.31 | 2.41 | +0.08 | 266 |
| 20261222/22 | 8 | 6 | 3.20 | 4.18 | 7.38 | 5.76 | +0.28 | 125 |
| 20261222/23 | 10 | 2 | 3.29 | -2.78 | 0.51 | -1.28 | -1.55 | 124 |
| 20261223/00 | 10 | 1 | 2.48 | 3.57 | 6.05 | 4.69 | +1.65 | 112 |
| 20261223/01 | 10 | 4 | 3.32 | -5.09 | -1.76 | -3.51 | -1.80 | 174 |
| 20261223/02 | 10 | 3 | 2.03 | -3.13 | -1.10 | -2.36 | -2.43 | 189 |
| 20261223/03 | 10 | 0 | 1.10 | 0.81 | 1.91 | 1.24 | +nan | 190 |
| 20261223/04 | 10 | 7 | 2.34 | -5.26 | -2.91 | -4.37 | -2.01 | 229 |
| 20261223/05 | 9 | 1 | 3.46 | -28.31 | -24.85 | -26.87 | -2.10 | 213 |
| 20261223/06 | 9 | 15 | 3.20 | -28.10 | -24.90 | -26.99 | -2.53 | 200 |
| 20261223/07 | 7 | 0 | 1.51 | 1.64 | 3.15 | 2.18 | +nan | 202 |
| 20261223/08 | 7 | 4 | 2.48 | 3.22 | 5.70 | 4.28 | +0.59 | 253 |
| 20261223/09 | 7 | 0 | 0.58 | 1.35 | 1.94 | 1.61 | +nan | 255 |
| 20261223/09 | 9 | 9 | 2.95 | 6.53 | 9.47 | 7.69 | +0.11 | 160 |
| 20261223/10 | 10 | 2 | 3.13 | -11.83 | -8.70 | -10.43 | -5.00 | 168 |
| 20261223/11 | 8 | 4 | 2.81 | -1.67 | 1.13 | -0.24 | +0.36 | 191 |
| 20261223/12 | 8 | 0 | 2.50 | 11.06 | 13.56 | 11.92 | +nan | 202 |
| 20261223/13 | 9 | 3 | 2.63 | -7.73 | -5.10 | -6.75 | -0.13 | 223 |
| 20261223/14 | 8 | 11 | 2.27 | -18.85 | -16.58 | -17.99 | -0.93 | 296 |
| 20261223/14 | 9 | 5 | 1.31 | -13.64 | -12.34 | -13.08 | -1.35 | 161 |
| 20261223/15 | 8 | 8 | 1.96 | -7.97 | -6.01 | -7.17 | +3.54 | 171 |
| 20261223/16 | 8 | 0 | 1.25 | -4.90 | -3.64 | -4.46 | +nan | 166 |
| 20261223/17 | 10 | 0 | 3.80 | 1.43 | 5.24 | 2.98 | +nan | 168 |
| 20261223/18 | 9 | 0 | 3.81 | -4.47 | -0.65 | -2.89 | +nan | 163 |
| 20261223/19 | 10 | 1 | 6.64 | -4.76 | 1.88 | -1.12 | -7.50 | 172 |
| 20261223/19 | 8 | 0 | 0.36 | -0.43 | -0.07 | -0.23 | +nan | 171 |
| 20261223/20 | 9 | 0 | 3.08 | 1.29 | 4.37 | 2.54 | +nan | 173 |
| 20261223/21 | 11 | 0 | 6.23 | 1.29 | 7.52 | 3.56 | +nan | 174 |
| 20261223/22 | 11 | 2 | 3.38 | 1.28 | 4.67 | 2.64 | -0.47 | 182 |
| 20261223/23 | 11 | 0 | 4.32 | 0.86 | 5.18 | 2.44 | +nan | 183 |
| 20261224/00 | 9 | 5 | 3.59 | 3.85 | 7.44 | 5.33 | -2.26 | 180 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.27 | -26.28 | -18.01 |
| Will Trump veto the chip export bill? | 11.23 | -25.36 | -14.13 |
| Italy Election: PD & M5S Run in Same Coalition? | 2.09 | -14.31 | -12.23 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.63 | -13.00 | -11.37 |
| Trump tries to fire Warsh by December 31, 2027? | 1.02 | -4.00 | -2.98 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 9.96 | -5.20 | 4.76 |
| Will Jake Paul win by decision? | 5.21 | 0.41 | 5.62 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.07 | 4.86 | 8.93 |
| Liu Guoliang purged by March 31, 2027? | 3.95 | 6.54 | 10.49 |
| Will 4 Jensen Huang affairs be reported by December 31? | 10.05 | 1.57 | 11.62 |
| O/U 7.5 Rounds | 15.59 | 0.06 | 15.65 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 19.23 | -3.22 | 16.01 |