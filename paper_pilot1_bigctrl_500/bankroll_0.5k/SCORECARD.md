# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 88 (75.2 h of data).
- **Reward:** $199.98 (pessimistic $83.04, optimistic $283.38).
- **Fill PnL** (marked to mid): $-305.19 on 341 fills, $6,016 traded.
- **Net:** $-105.21, pessimistic $-222.15. That is about $-34 per day (pessimistic $-71).
- **Hours with a positive net:** 44 of 88.

- **Open inventory now:** $213.40 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-111.24, pessimistic $-228.18. Inventory at liquidation $207.37 against $213.40 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -21.04% (pessimistic -44.43%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.2 h of data).
- **Reward:** $38.71 (pessimistic $16.28, optimistic $55.30).
- **Fill PnL** (marked to mid): $-53.38 on 59 fills, $943 traded.
- **Net:** $-14.68, pessimistic $-37.11. That is about $-17 per day (pessimistic $-44).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/02 | 10 | 3 | 2.03 | -3.13 | -1.10 | -2.36 | -2.43 | 189 |
| 20261223/03 | 10 | 0 | 1.10 | 0.81 | 1.91 | 1.24 | +nan | 190 |
| 20261223/04 | 10 | 7 | 2.34 | -5.26 | -2.91 | -4.37 | -2.01 | 229 |
| 20261223/05 | 9 | 1 | 3.66 | -28.31 | -24.65 | -26.80 | -2.10 | 213 |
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
| 20261223/19 | 10 | 1 | 6.73 | -4.76 | 1.97 | -1.11 | -7.50 | 172 |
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
| 20261224/06 | 9 | 9 | 2.05 | -6.56 | -4.51 | -5.45 | -0.56 | 155 |
| 20261224/10 | 11 | 0 | 0.02 | 6.42 | 6.43 | 6.42 | +nan | 161 |
| 20261224/11 | 11 | 1 | 1.46 | 0.67 | 2.13 | 1.18 | +1.00 | 140 |
| 20261224/12 | 11 | 1 | 1.34 | 0.55 | 1.89 | 1.03 | +1.00 | 125 |
| 20261224/13 | 11 | 8 | 1.29 | -12.34 | -11.05 | -11.87 | -4.12 | 226 |
| 20261224/14 | 10 | 2 | 2.00 | 11.68 | 13.69 | 12.55 | -0.50 | 209 |
| 20261224/15 | 10 | 4 | 1.47 | -30.38 | -28.91 | -29.70 | +0.83 | 213 |
| 20261224/16 | 11 | 0 | 0.57 | 4.01 | 4.58 | 4.23 | +nan | 217 |
| 20261224/16 | 11 | 0 | 0.36 | -0.09 | 0.27 | 0.04 | +nan | 217 |
| 20261224/17 | 11 | 4 | 1.67 | 11.21 | 12.87 | 11.89 | -1.50 | 205 |
| 20261224/18 | 10 | 7 | 1.93 | -1.14 | 0.79 | -0.35 | +0.88 | 247 |
| 20261224/19 | 9 | 0 | 1.73 | -4.11 | -2.38 | -3.41 | +nan | 243 |
| 20261224/20 | 10 | 3 | 1.99 | 0.50 | 2.49 | 1.38 | +1.00 | 194 |
| 20261224/21 | 10 | 1 | 0.53 | -2.03 | -1.50 | -1.83 | -0.00 | 244 |
| 20261224/21 | 10 | 0 | 0.21 | -0.94 | -0.74 | -0.85 | +nan | 243 |
| 20261224/22 | 11 | 1 | 0.97 | -31.11 | -30.14 | -30.75 | +0.00 | 213 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.55 | -26.28 | -17.73 |
| Will Trump veto the chip export bill? | 11.23 | -25.36 | -14.13 |
| Italy Election: PD & M5S Run in Same Coalition? | 2.09 | -14.31 | -12.23 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 9.96 | -5.20 | 4.76 |
| Will Jake Paul win by decision? | 6.00 | 0.41 | 6.41 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.07 | 4.86 | 8.93 |
| Liu Guoliang purged by March 31, 2027? | 3.95 | 6.54 | 10.49 |
| O/U 7.5 Rounds | 18.30 | -3.44 | 14.86 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 24.99 | -3.17 | 21.82 |
| Will 4 Jensen Huang affairs be reported by December 31? | 13.37 | 13.97 | 27.34 |