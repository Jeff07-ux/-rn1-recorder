# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 61 (53.0 h of data).
- **Reward:** $129.69 (pessimistic $53.95, optimistic $190.40).
- **Fill PnL** (marked to mid): $-262.92 on 338 fills, $6,335 traded.
- **Net:** $-133.23, pessimistic $-208.98. That is about $-60 per day (pessimistic $-95).
- **Hours with a positive net:** 22 of 61.

- **Open inventory now:** $201.65 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-147.55, pessimistic $-223.30. Inventory at liquidation $187.33 against $201.65 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -26.65% (pessimistic -41.80%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $59.27 (pessimistic $24.71, optimistic $89.92).
- **Fill PnL** (marked to mid): $-80.35 on 132 fills, $2,207 traded.
- **Net:** $-21.09, pessimistic $-55.64. That is about $-24 per day (pessimistic $-64).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/11 | 2 | 2 | 0.36 | 0.84 | 1.19 | 0.98 | -0.00 | 122 |
| 20261221/12 | 3 | 3 | 0.66 | 1.44 | 2.10 | 1.66 | -0.50 | 104 |
| 20261221/13 | 3 | 9 | 2.44 | -17.11 | -14.67 | -16.14 | -2.52 | 216 |
| 20261221/14 | 4 | 8 | 3.13 | 2.01 | 5.14 | 3.22 | -3.17 | 251 |
| 20261221/15 | 4 | 3 | 1.97 | -3.42 | -1.45 | -2.60 | +0.58 | 264 |
| 20261221/15 | 5 | 0 | 1.55 | -2.84 | -1.29 | -2.26 | +nan | 261 |
| 20261221/16 | 5 | 16 | 2.33 | -10.86 | -8.53 | -9.82 | -1.79 | 189 |
| 20261221/17 | 6 | 2 | 4.00 | -15.16 | -11.16 | -13.52 | -20.83 | 218 |
| 20261221/18 | 4 | 2 | 2.71 | 3.66 | 6.37 | 4.75 | +1.65 | 139 |
| 20261221/19 | 5 | 6 | 2.11 | -3.71 | -1.60 | -2.74 | -1.24 | 278 |
| 20261221/20 | 4 | 11 | 2.89 | -3.72 | -0.83 | -2.54 | +0.14 | 152 |
| 20261221/23 | 4 | 3 | 4.04 | -32.59 | -28.55 | -31.02 | +0.12 | 200 |
| 20261222/00 | 3 | 2 | 2.20 | -13.00 | -10.80 | -12.23 | -1.27 | 185 |
| 20261222/01 | 4 | 11 | 2.87 | -3.00 | -0.13 | -1.98 | -0.66 | 219 |
| 20261222/02 | 5 | 10 | 2.11 | -22.88 | -20.77 | -21.96 | -0.27 | 232 |
| 20261222/03 | 4 | 4 | 1.71 | -4.74 | -3.03 | -3.88 | +1.35 | 206 |
| 20261222/04 | 4 | 2 | 0.73 | 4.71 | 5.44 | 4.97 | -4.01 | 284 |
| 20261222/04 | 5 | 3 | 1.00 | 8.15 | 9.16 | 8.56 | -0.25 | 232 |
| 20261222/05 | 4 | 9 | 2.83 | 3.51 | 6.34 | 4.74 | +0.82 | 154 |
| 20261222/06 | 5 | 3 | 2.48 | 4.58 | 7.05 | 5.68 | +0.83 | 147 |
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
| 20261222/23 | 10 | 2 | 3.36 | -2.78 | 0.57 | -1.26 | -1.55 | 124 |
| 20261223/00 | 10 | 1 | 2.48 | 3.57 | 6.05 | 4.69 | +1.65 | 112 |
| 20261223/01 | 10 | 4 | 3.32 | -5.09 | -1.76 | -3.51 | -1.80 | 174 |
| 20261223/02 | 10 | 3 | 2.03 | -3.13 | -1.10 | -2.36 | -2.43 | 189 |
| 20261223/03 | 10 | 0 | 1.10 | 0.81 | 1.91 | 1.24 | +nan | 190 |
| 20261223/04 | 10 | 7 | 2.34 | -5.26 | -2.91 | -4.37 | -2.01 | 229 |
| 20261223/05 | 9 | 1 | 3.66 | -28.31 | -24.65 | -26.80 | -2.10 | 213 |
| 20261223/06 | 9 | 15 | 3.20 | -28.10 | -24.90 | -26.99 | -2.53 | 200 |
| 20261223/07 | 7 | 0 | 1.51 | 1.64 | 3.15 | 2.18 | +nan | 202 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 13.77 | -54.41 | -40.64 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.20 | -40.48 | -33.28 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -28.29 | -23.41 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.55 | -23.54 | -14.99 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.34 | -16.92 | -13.58 |
| Italy Election: PD & M5S Run in Same Coalition? | 2.09 | -14.31 | -12.23 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.33 | -13.00 | -9.67 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 3.52 | 0.00 | 3.52 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 8.98 | -5.20 | 3.78 |
| Will Jake Paul win by decision? | 3.50 | 0.31 | 3.81 |
| O/U 7.5 Rounds | 4.70 | 0.00 | 4.70 |
| Will 4 Jensen Huang affairs be reported by December 31? | 7.96 | -2.54 | 5.42 |
| Will Spider-Man die in Avengers: Doomsday? | 5.63 | 1.84 | 7.47 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.07 | 4.86 | 8.93 |
| Liu Guoliang purged by March 31, 2027? | 3.95 | 6.54 | 10.49 |