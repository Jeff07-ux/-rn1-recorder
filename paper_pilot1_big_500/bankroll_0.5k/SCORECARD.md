# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 73 (63.0 h of data).
- **Reward:** $182.22 (pessimistic $75.80, optimistic $258.44).
- **Fill PnL** (marked to mid): $-258.09 on 309 fills, $5,564 traded.
- **Net:** $-75.86, pessimistic $-182.29. That is about $-29 per day (pessimistic $-69).
- **Hours with a positive net:** 35 of 73.

- **Open inventory now:** $154.66 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-79.14, pessimistic $-185.57. Inventory at liquidation $151.38 against $154.66 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -15.17% (pessimistic -36.46%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $66.49 (pessimistic $28.32, optimistic $89.22).
- **Fill PnL** (marked to mid): $-66.19 on 63 fills, $1,130 traded.
- **Net:** $0.30, pessimistic $-37.87. That is about $0 per day (pessimistic $-43).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261224/01 | 10 | 0 | 1.56 | 0.61 | 2.17 | 1.31 | +nan | 181 |
| 20261224/01 | 11 | 3 | 1.87 | -0.32 | 1.54 | 0.39 | +0.15 | 197 |
| 20261224/02 | 10 | 4 | 2.68 | 1.16 | 3.83 | 2.31 | -2.71 | 306 |
| 20261224/03 | 9 | 0 | 2.70 | -1.93 | 0.77 | -0.37 | +nan | 305 |
| 20261224/04 | 9 | 1 | 0.89 | -2.34 | -1.46 | -2.02 | +1.50 | 240 |
| 20261224/05 | 10 | 5 | 1.54 | -1.60 | -0.07 | -1.01 | -0.47 | 319 |
| 20261224/06 | 9 | 9 | 2.19 | -6.56 | -4.37 | -5.53 | -0.56 | 155 |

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
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 13.50 | -24.54 | -11.04 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 9.96 | -5.20 | 4.76 |
| Will Jake Paul win by decision? | 5.91 | 0.41 | 6.32 |
| Will Paul win by KO/TKO/DQ? | 5.50 | 1.67 | 7.17 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.07 | 4.86 | 8.93 |
| Liu Guoliang purged by March 31, 2027? | 3.95 | 6.54 | 10.49 |
| Will 4 Jensen Huang affairs be reported by December 31? | 11.22 | 0.86 | 12.07 |
| O/U 7.5 Rounds | 15.67 | 0.08 | 15.75 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 22.57 | -1.43 | 21.15 |