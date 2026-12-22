# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 48 (42.2 h of data).
- **Reward:** $97.81 (pessimistic $40.68, optimistic $141.05).
- **Fill PnL** (marked to mid): $-199.48 on 271 fills, $5,061 traded.
- **Net:** $-101.67, pessimistic $-158.80. That is about $-58 per day (pessimistic $-90).
- **Hours with a positive net:** 15 of 48.

- **Open inventory now:** $68.77 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-110.32, pessimistic $-167.45. Inventory at liquidation $60.12 against $68.77 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -20.33% (pessimistic -31.76%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $54.04 (pessimistic $22.05, optimistic $77.68).
- **Fill PnL** (marked to mid): $-94.90 on 126 fills, $2,133 traded.
- **Net:** $-40.85, pessimistic $-72.85. That is about $-47 per day (pessimistic $-83).
- **Hours with a positive net:** 9 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 5 | 12 | 4.52 | 8.41 | 12.93 | 10.48 | -0.34 | 102 |
| 20261221/01 | 3 | 21 | 2.49 | -27.84 | -25.35 | -26.68 | +0.44 | 167 |
| 20261221/02 | 3 | 6 | 0.99 | 9.62 | 10.60 | 9.97 | -0.33 | 199 |
| 20261221/03 | 3 | 3 | 0.69 | -3.38 | -2.69 | -3.10 | +0.75 | 322 |
| 20261221/04 | 3 | 7 | 0.35 | -4.71 | -4.37 | -4.56 | -0.88 | 197 |
| 20261221/04 | 4 | 3 | 0.77 | -1.61 | -0.84 | -1.29 | -0.49 | 252 |
| 20261221/05 | 3 | 8 | 2.26 | -4.66 | -2.40 | -3.62 | -1.48 | 217 |
| 20261221/06 | 3 | 2 | 1.32 | -9.33 | -8.01 | -8.80 | -11.00 | 253 |
| 20261221/07 | 4 | 8 | 2.28 | -7.10 | -4.82 | -6.04 | -3.41 | 256 |
| 20261221/08 | 4 | 10 | 2.23 | -6.15 | -3.92 | -5.07 | -4.10 | 339 |
| 20261221/09 | 2 | 3 | 1.04 | -4.30 | -3.26 | -3.86 | -0.50 | 279 |
| 20261221/10 | 3 | 0 | 0.06 | -0.36 | -0.30 | -0.33 | +nan | 279 |
| 20261221/10 | 4 | 0 | 0.60 | -4.29 | -3.69 | -4.07 | +nan | 275 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 13.77 | -54.41 | -40.64 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.20 | -40.48 | -33.28 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.34 | -16.92 | -13.58 |
| Italy Election: PD & M5S Run in Same Coalition? | 2.09 | -14.31 | -12.23 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.33 | -13.00 | -9.67 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.37 | -6.00 | -5.63 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 4.49 | -9.07 | -4.58 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.74 | 0.00 | 1.74 |
| Will Jake Paul win by decision? | 1.93 | 0.10 | 2.03 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 2.15 | 0.00 | 2.15 |
| Liu Guoliang purged by December 31, 2027? | 2.12 | 1.40 | 3.52 |
| Will Spider-Man die in Avengers: Doomsday? | 5.63 | 1.84 | 7.47 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.07 | 4.86 | 8.93 |
| Will 4 Jensen Huang affairs be reported by December 31? | 5.99 | 3.34 | 9.32 |
| Liu Guoliang purged by March 31, 2027? | 3.95 | 6.54 | 10.49 |