# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 119 (102.1 h of data).
- **Reward:** $264.44 (pessimistic $108.21, optimistic $370.84).
- **Fill PnL** (marked to mid): $-344.46 on 443 fills, $8,761 traded.
- **Net:** $-80.01, pessimistic $-236.25. That is about $-19 per day (pessimistic $-56).
- **Hours with a positive net:** 63 of 119.

- **Open inventory now:** $174.43 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-84.76, pessimistic $-241.00. Inventory at liquidation $169.68 against $174.43 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -16.00% (pessimistic -47.25%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $53.86 (pessimistic $21.13, optimistic $72.95).
- **Fill PnL** (marked to mid): $-37.34 on 97 fills, $2,693 traded.
- **Net:** $16.52, pessimistic $-16.21. That is about $19 per day (pessimistic $-19).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261224/23 | 9 | 1 | 2.36 | -9.60 | -7.24 | -8.67 | +0.50 | 237 |
| 20261225/00 | 8 | 3 | 1.62 | 8.57 | 10.18 | 9.16 | -0.50 | 193 |
| 20261225/01 | 8 | 0 | 0.97 | -0.94 | 0.03 | -0.56 | +nan | 192 |
| 20261225/02 | 9 | 1 | 1.46 | 1.24 | 2.69 | 1.79 | +0.50 | 195 |
| 20261225/03 | 8 | 0 | 0.59 | -1.13 | -0.55 | -0.91 | +nan | 194 |
| 20261225/03 | 8 | 0 | 1.36 | -0.65 | 0.70 | -0.12 | +nan | 184 |
| 20261225/04 | 9 | 0 | 2.26 | 0.60 | 2.86 | 1.42 | +nan | 184 |
| 20261225/05 | 8 | 5 | 3.96 | -5.98 | -2.01 | -4.35 | -2.87 | 327 |
| 20261225/06 | 6 | 5 | 4.82 | 2.24 | 7.06 | 4.21 | -1.94 | 270 |
| 20261225/07 | 6 | 4 | 5.42 | 1.53 | 6.95 | 3.98 | -1.95 | 113 |
| 20261225/08 | 6 | 1 | 0.86 | 1.04 | 1.90 | 1.34 | +1.00 | 121 |
| 20261225/08 | 6 | 0 | 0.64 | 0.50 | 1.14 | 0.72 | +nan | 121 |
| 20261225/09 | 6 | 7 | 2.20 | -3.42 | -1.22 | -2.64 | -0.89 | 181 |
| 20261225/10 | 9 | 4 | 1.93 | 13.35 | 15.28 | 14.10 | -3.15 | 168 |
| 20261225/11 | 9 | 1 | 5.33 | 1.39 | 6.72 | 3.40 | -2.00 | 161 |
| 20261225/12 | 7 | 6 | 2.82 | -0.53 | 2.29 | 0.56 | -2.78 | 236 |
| 20261225/13 | 7 | 0 | 1.01 | 0.10 | 1.10 | 0.49 | +nan | 236 |
| 20261225/17 | 7 | 0 | 1.46 | -6.77 | -5.30 | -6.19 | +nan | 229 |
| 20261225/18 | 9 | 0 | 2.08 | -0.71 | 1.37 | 0.03 | +nan | 221 |
| 20261225/19 | 9 | 1 | 1.82 | -1.92 | -0.09 | -1.26 | -0.00 | 219 |
| 20261225/20 | 9 | 1 | 1.66 | 1.02 | 2.68 | 1.56 | +2.00 | 193 |
| 20261225/21 | 10 | 4 | 1.55 | -28.45 | -26.90 | -27.89 | -4.59 | 166 |
| 20261225/22 | 10 | 0 | 1.17 | -4.51 | -3.34 | -4.05 | +nan | 161 |
| 20261225/22 | 10 | 0 | 0.13 | -0.65 | -0.52 | -0.60 | +nan | 161 |
| 20261225/23 | 9 | 6 | 1.37 | 9.03 | 10.40 | 9.51 | +1.15 | 197 |
| 20261226/00 | 11 | 14 | 1.45 | -1.05 | 0.40 | -0.53 | -0.61 | 221 |
| 20261226/01 | 8 | 20 | 2.92 | -3.43 | -0.50 | -2.26 | -0.36 | 109 |
| 20261226/02 | 10 | 12 | 3.70 | -4.21 | -0.51 | -2.64 | -0.48 | 166 |
| 20261226/03 | 9 | 4 | 2.82 | 4.92 | 7.74 | 6.07 | +0.43 | 161 |
| 20261226/04 | 11 | 0 | 0.85 | 0.00 | 0.86 | 0.33 | +nan | 161 |
| 20261226/04 | 11 | 2 | 1.88 | -10.85 | -8.97 | -10.09 | -4.00 | 174 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.55 | -26.28 | -17.73 |
| Will Trump veto the chip export bill? | 11.23 | -25.36 | -14.13 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 9.96 | -5.20 | 4.76 |
| Will Jake Paul win by decision? | 6.00 | 0.41 | 6.41 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.07 | 4.86 | 8.93 |
| Liu Guoliang purged by March 31, 2027? | 3.95 | 6.54 | 10.49 |
| US strike on Cuba by December 31? | 5.65 | 9.10 | 14.75 |
| Will 4 Jensen Huang affairs be reported by December 31? | 16.01 | 2.60 | 18.61 |
| O/U 7.5 Rounds | 18.30 | 3.38 | 21.68 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 49.99 | 1.34 | 51.33 |